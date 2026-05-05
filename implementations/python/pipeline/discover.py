"""Stage 1: Discover candidate articles.

Reads shared/sources.yaml and returns a list of Candidate dicts:
    {url, title, source, raw_snippet, fetched_at}

Three discovery layers, in order:
    1. RSS feeds (feedparser)
    2. Brave Search API (requires BRAVE_SEARCH_API_KEY)
    3. LLM web-search fallback (only if explicitly enabled in config)

Within-batch dedup by URL happens here. Hard dedup vs. historical state
happens in stage 4 (dedupe.py).
"""

from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Candidate:
    url: str
    title: str
    source: str            # "rss:<feed_url>", "brave:<query>", or "llm:<prompt>"
    raw_snippet: str
    fetched_at: datetime
    published_at: Optional[datetime] = None


def discover(sources_config: dict) -> list[Candidate]:
    """Run all enabled discovery layers and return a deduplicated candidate list.

    AI builder: implement the three layers below. Each helper should:
      - log what it's doing
      - return [] on failure (don't raise — let the run continue)
      - tag the source field so later stages can attribute origin
    """
    candidates: list[Candidate] = []

    # TODO: candidates.extend(_discover_rss(sources_config.get("rss_feeds", [])))
    # TODO: candidates.extend(_discover_brave(sources_config.get("search_queries", [])))
    # TODO: if sources_config.get("llm_fallback", {}).get("enabled"):
    #           candidates.extend(_discover_llm_fallback(...))

    return _dedupe_by_url(candidates)


def _discover_rss(feeds: list[dict]) -> list[Candidate]:
    """Use feedparser to pull entries from each feed.

    For each feed entry, apply keyword filter if present.
    Drop entries older than sources_config.limits.max_article_age_days.
    """
    raise NotImplementedError("AI builder: implement RSS discovery")


def _discover_brave(queries: list[dict]) -> list[Candidate]:
    """Hit Brave Search API for each query.

    Use BRAVE_SEARCH_API_KEY from env. Return empty list if key missing
    (with a log warning).
    """
    raise NotImplementedError("AI builder: implement Brave search")


def _discover_llm_fallback(config: dict) -> list[Candidate]:
    """Use the configured LLM provider's web search tool.

    Only call this if the cheaper layers came up dry — it's slow and expensive.
    """
    raise NotImplementedError("AI builder: implement LLM fallback discovery")


def _dedupe_by_url(candidates: list[Candidate]) -> list[Candidate]:
    """In-batch dedup. Keep the first occurrence of each URL."""
    seen: set[str] = set()
    out: list[Candidate] = []
    for c in candidates:
        if c.url in seen:
            continue
        seen.add(c.url)
        out.append(c)
    return out
