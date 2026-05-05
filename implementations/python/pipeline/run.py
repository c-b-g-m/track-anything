"""Pipeline orchestrator.

Usage:
    DRY_RUN=1 python -m pipeline.run     # fetch + categorize, no writes/sends
    python -m pipeline.run                # full run

Reads:
    - shared/sources.yaml
    - shared/themes.yaml
    - shared/output.yaml
    - .env.local (or env vars)
"""

from __future__ import annotations
import os
import sys
import logging
from pathlib import Path

import yaml
from dotenv import load_dotenv

from .discover import discover
from .enrich import enrich
from .categorize import categorize
from .dedupe import dedupe_and_store


REPO_ROOT = Path(__file__).resolve().parents[3]
SHARED_DIR = REPO_ROOT / "shared"


def main() -> int:
    load_dotenv(REPO_ROOT / ".env.local")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    log = logging.getLogger("pipeline")

    dry_run = os.getenv("DRY_RUN", "0") == "1"
    if dry_run:
        log.info("DRY_RUN mode — no writes or sends will occur")

    sources_config = _load_yaml("sources.yaml")
    themes_config = _load_yaml("themes.yaml")
    output_config = _load_yaml("output.yaml")

    log.info("Stage 1: discover")
    candidates = discover(sources_config)
    log.info("  %d candidates", len(candidates))

    # Hard cap before downstream stages — protects against a misconfigured
    # source flooding the pipeline with thousands of items and triggering
    # an unbounded number of Firecrawl + LLM calls.
    max_articles = int(os.getenv("MAX_ARTICLES_PER_RUN", "25"))
    if len(candidates) > max_articles:
        log.info("  capping at MAX_ARTICLES_PER_RUN=%d", max_articles)
        candidates = candidates[:max_articles]

    log.info("Stage 2: enrich")
    enriched = enrich(candidates)
    log.info("  %d enriched", len(enriched))

    log.info("Stage 3: categorize")
    categorized = categorize(enriched, themes_config)
    log.info("  %d categorized", len(categorized))

    if dry_run:
        log.info("Stage 4 + 5 skipped (dry run). Sample output:")
        for a in categorized[:5]:
            log.info("  [%.2f] %s — themes=%s", a.relevance_score, a.title, a.themes)
        return 0

    log.info("Stage 4: dedupe + store")
    new_articles = dedupe_and_store(categorized)
    log.info("  %d new articles persisted", len(new_articles))

    log.info("Stage 5: output")
    if output_config.get("outputs", {}).get("email", {}).get("enabled"):
        from outputs.email.send import send_digest
        send_digest(new_articles, output_config["outputs"]["email"])
    # The dashboard reads from Supabase live; no explicit step here.

    log.info("Done.")
    return 0


def _load_yaml(filename: str) -> dict:
    path = SHARED_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Missing config: {path}. "
            f"Did you copy {filename.replace('.yaml', '.example.yaml')} to {filename}?"
        )
    with open(path) as f:
        return yaml.safe_load(f) or {}


if __name__ == "__main__":
    sys.exit(main())
