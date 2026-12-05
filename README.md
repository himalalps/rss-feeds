# RSS Feed Generator <!-- omit in toc -->

Forked from https://github.com/Olshansk/rss-feeds

RSS feeds in newest first order when publication dates are available.

## tl;dr Available RSS Feeds <!-- omit in toc -->

| Blog                                                           | Feed                                                                                                                              |
| -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| [Anthropic Engineering](https://www.anthropic.com/engineering) | [feed_anthropic_engineering.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_anthropic_engineering.xml) |
| [Anthropic Research](https://www.anthropic.com/research)       | [feed_anthropic_research.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_anthropic_research.xml)       |
| [Thinking Machines Lab](https://thinkingmachines.ai/blog/)     | [feed_thinkingmachines.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_thinkingmachines.xml)           |
| [Thinking Machines News](https://thinkingmachines.ai/news/)    | [feed_thinkingmachines_news.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_thinkingmachines_news.xml) |
| [Noumena Research](https://www.noumena.com/research)           | [feed_noumena.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_noumena.xml)                             |
| [Dao-AILab Blog](https://dao-lab.ai/blog/)                     | [feed_dao_ailab.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_dao_ailab.xml)                         |
| [leloykun's Ponder](https://leloykun.github.io/ponder/)        | [feed_leloykun.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_leloykun.xml)                           |
| [Claude Blog](https://claude.com/blog/)                         | [feed_claude_blog.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_claude_blog.xml)                     |
| [Transformer Circuits Thread](https://transformer-circuits.pub/) | [feed_transformer_circuits.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_transformer_circuits.xml) |
| [People Daily](https://plink.anyfeeder.com/people-daily) | [feed_people_daily.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_people_daily.xml) |
| [LMSYS Blog](https://lmsys.org/blog/) | [feed_lmsys.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_lmsys.xml) |
| [Tilde Research](https://tilderesearch.com/research) | [feed_tilde_research.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_tilde_research.xml) |
| [Chunyuan Deng](https://charlesdddd.github.io/blog/archive.html) | [feed_chunyuan_deng.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_chunyuan_deng.xml) |
| [Q Research](https://qlabs.sh/) | [feed_qlabs.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_qlabs.xml) |
| [Open Athena Blog](https://openathena.ai/blog/) | [feed_openathena.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_openathena.xml) |
| [Goodfire Research](https://www.goodfire.com/research) | [feed_goodfire_research.xml](https://raw.githubusercontent.com/himalalps/rss-feeds/main/feeds/feed_goodfire_research.xml) |

## RSS Feed Generator

Q's feed includes the research links listed on its homepage, including external
papers, and excludes secondary social links. Entries retain homepage order and
omit publication dates because the source does not provide them.

Chunyuan Deng's feed uses the archive's default English titles and summaries.
The source dates contain only a month and year; RSS publication dates use the
first day of that month at midnight UTC as an approximation.

Open Athena's blog ships no feed of its own. Every listing card ends with a
`November 9, 2026 · Larry Dial` meta line, so publication dates use midnight UTC
on the listed day and the trailing name becomes the entry author. Cards carry
zero or more project tags; the first tag becomes the entry category.

Goodfire's research index moved from `goodfire.ai` to `goodfire.com`, which is
why an earlier `goodfire.ai` generator was removed; this feed reads the `.com`
listing. The listing is rendered client-side from a `gf-posts` JSON payload
embedded in the page, so the generator reads that payload and keeps only the
`research` entries. An entry's summary becomes the description, its first tag
becomes the category, and its `href` is the entry link, which points at an
external paper or post for some entries. The site serves `text/html` without a
charset, so the generator decodes the response as UTF-8 explicitly instead of
relying on `requests` guessing ISO-8859-1.

A generator that fails no longer fails the workflow. `run_all_feeds.py` logs
the failing script, adds a GitHub Actions warning annotation and still exits 0,
so the feeds that did generate are committed instead of being blocked by one
broken source.

The goal of this project is to generate rss (feed.xml) files from web pages (\*.html) that contain blogs or updates but do not provide a subscribe button or a default RSS feed.

Here is the expected flow and instructions:

1. You will be given an HTML file that needs to be parsed and understood.

2. You will provide a python script that writes a `feed_{}.xml` file that is RSS feed compatible.

3. The `{}` in `feed_{}.xml` will refer to the name of a particular RSS feed.

4. GitHub actions will take care of triggering this periodically, so you don't have to worry about it

5. If you are not given an HTML file that you can parse into an rss feed, either ask for it or explain what the issue with the provided file is.

6. Use existing feeds and parsers as a reference.

7. Update the table in the README.md file with the new feed once you are done


## Usage

```bash
pip install uv
uv venv
uv sync
```
