import logging
import os
import subprocess
import sys

# Set up logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def run_all_feeds():
    """Run all Python scripts in the feed_generators directory.

    A generator that fails is logged and annotated as a warning, but it does
    not fail the run: one broken source must not block every other feed from
    being generated and committed.

    Returns:
        int: Exit code (always 0; failures are reported instead of returned)
    """
    feed_generators_dir = os.path.dirname(os.path.abspath(__file__))
    skip_scripts = []
    failed_scripts = []
    successful_scripts = []

    for filename in os.listdir(feed_generators_dir):
        if filename.endswith("blog.py") and filename != os.path.basename(__file__):
            if filename in skip_scripts:
                logger.info(f"Skipping script: {filename}")
                continue

            script_path = os.path.join(feed_generators_dir, filename)
            logger.info(f"Running script: {script_path}")
            result = subprocess.run(
                ["python", script_path], capture_output=True, text=True
            )
            if result.returncode == 0:
                logger.info(f"Successfully ran script: {script_path}")
                successful_scripts.append(filename)
            else:
                logger.error(f"Error running script: {script_path}\n{result.stderr}")
                failed_scripts.append(filename)

    # Summary
    logger.info(f"\n{'='*60}")
    logger.info(f"Feed Generation Summary:")
    logger.info(f"  Successful: {len(successful_scripts)}")
    logger.info(f"  Failed: {len(failed_scripts)}")

    if successful_scripts:
        logger.info(f"\nSuccessful feeds:")
        for script in successful_scripts:
            logger.info(f"  ✓ {script}")

    if failed_scripts:
        logger.error(f"\nFailed feeds:")
        for script in failed_scripts:
            logger.error(f"  ✗ {script}")
        logger.warning(
            f"\n{len(failed_scripts)} feed(s) failed to generate; "
            "continuing so the remaining feeds are still committed"
        )
        # Annotate the run without failing the job.
        print(
            f"::warning::{len(failed_scripts)} feed(s) failed to generate: "
            f"{', '.join(failed_scripts)}"
        )

    logger.info(f"{'='*60}\n")
    return 0


if __name__ == "__main__":
    exit_code = run_all_feeds()
    sys.exit(exit_code)
