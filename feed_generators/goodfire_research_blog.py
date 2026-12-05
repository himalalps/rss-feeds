"""Generate a feed for the Goodfire research index."""

import json
import sys
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from utils import (
    generate_rss_feed,
    parse_date,
    save_rss_feed,
    setup_logging,
    validate_article,
)

logger = setup_logging(__name__)

RESEARCH_URL = "https://www.goodfire.com/research"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
)
# The index is rendered client-side from a JSON payload embedded in the page,
# so the server-rendered HTML no longer contains any post cards.
POSTS_SCRIPT_ID = "gf-posts"
RESEARCH_KIND = "research"


def fetch_research_html():
    """Fetch the index, decoding as UTF-8.

    The site serves `text/html` without a charset, so `response.text` would
    fall back to ISO-8859-1 and mangle every non-ASCII character.
    """
    try:
        response = requests.get(
            RESEARCH_URL, headers={"User-Agent": USER_AGENT}, timeout=30
        )
        response.raise_for_status()
        return response.content.decode("utf-8")
    except requests.RequestException as error:
        logger.error(f"Error fetching content from {RESEARCH_URL}: {error}")
        raise


def collapse_whitespace(value):
    """Return a string with runs of whitespace collapsed to single spaces."""
    if value is None:
        return ""
    return " ".join(str(value).split())


def extract_posts(html_content):
    """Return the decoded `gf-posts` payload embedded in the index page."""
    soup = BeautifulSoup(html_content, "html.parser")
    script = soup.find("script", {"type": "application/json", "id": POSTS_SCRIPT_ID})
    if script is None:
        raise ValueError(f"Could not find the #{POSTS_SCRIPT_ID} payload in the page")

    try:
        posts = json.loads(script.get_text())
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Could not decode the #{POSTS_SCRIPT_ID} payload: {error}"
        ) from error

    if not isinstance(posts, list):
        raise ValueError(
            f"Unexpected #{POSTS_SCRIPT_ID} payload type: {type(posts).__name__}"
        )
    return posts


def parse_post(post):
    """Build an article dict from a single payload entry."""
    href = post.get("href")
    if not href:
        return None
    link = urljoin(RESEARCH_URL, href)

    title = collapse_whitespace(post.get("title"))
    author = collapse_whitespace(post.get("authors"))
    summary = collapse_whitespace(post.get("summary"))

    raw_tags = post.get("tags")
    if not isinstance(raw_tags, list):
        raw_tags = []
    tags = [collapse_whitespace(tag) for tag in raw_tags]
    tags = [tag for tag in tags if tag]

    date = parse_date(post.get("date"))
    if date is None:
        logger.warning(f"Could not parse the publication date of {link}")

    # Entries carry a real summary; fall back to the tag/byline line when one
    # is missing.
    description = summary or " — ".join(
        part for part in [", ".join(tags), author] if part
    )

    article = {
        "title": title,
        "link": link,
        "description": description or title,
        "date": date,
    }

    if author:
        article["author"] = author
    if tags:
        article["category"] = tags[0]

    return article


def parse_research_html(html_content):
    """Extract every research post from the embedded index payload."""
    articles = []
    seen_links = set()

    for post in extract_posts(html_content):
        if not isinstance(post, dict) or post.get("kind") != RESEARCH_KIND:
            continue

        try:
            article = parse_post(post)
        except (AttributeError, TypeError, ValueError) as error:
            logger.warning(f"Could not parse research item: {error}")
            continue

        if article is None or article["link"] in seen_links:
            continue

        if not validate_article(article):
            logger.warning(f"Skipping invalid research item: {article['link']}")
            continue

        articles.append(article)
        seen_links.add(article["link"])

    logger.info(f"Successfully parsed {len(articles)} Goodfire research posts")
    return articles


def main(feed_name="goodfire_research"):
    """Generate the RSS feed for Goodfire research."""
    try:
        html_content = fetch_research_html()
        articles = parse_research_html(html_content)
        if not articles:
            logger.warning("No research posts found on the Goodfire research page")
            return False

        feed = generate_rss_feed(
            articles,
            {
                "title": "Goodfire Research",
                "description": "Latest interpretability research from Goodfire",
                "link": RESEARCH_URL,
                "language": "en",
                "author": {"name": "Goodfire"},
                "subtitle": "Interpretability research from Goodfire",
                "sort_reverse": False,
                "date_field": "date",
            },
        )
        save_rss_feed(feed, {"feed_name": feed_name, "pretty": True})
        logger.info(f"Successfully generated RSS feed with {len(articles)} articles")
        return True
    except Exception as error:
        logger.error(f"Failed to generate RSS feed: {error}")
        return False


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
