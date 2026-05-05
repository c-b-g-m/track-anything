"""Stage 2: Enrich candidates with full article text.

Two paths:
    1. Firecrawl (if FIRECRAWL_API_KEY set) — returns clean Markdown
    2. HTML fetch + readability fallback

Failed enrichments are dropped with a log warning. Don't propagate exceptions
that would abort the whole batch.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from .discover import Candidate


@dataclass
class EnrichedArticle:
    url: str
    title: str
    source: str
    raw_snippet: str
    fetched_at: datetime
    full_text: str
    enriched_at: datetime
    published_at: Optional[datetime] = None


def enrich(candidates: list[Candidate]) -> list[EnrichedArticle]:
    """Fetch full text for each candidate. Drop failures."""
    out: list[EnrichedArticle] = []
    for c in candidates:
        full_text = _enrich_one(c.url)
        if not full_text:
            # TODO: log dropped URL
            continue
        out.append(EnrichedArticle(
            url=c.url,
            title=c.title,
            source=c.source,
            raw_snippet=c.raw_snippet,
            fetched_at=c.fetched_at,
            full_text=full_text,
            enriched_at=datetime.utcnow(),
            published_at=c.published_at,
        ))
    return out


def _enrich_one(url: str) -> str:
    """Try Firecrawl first, fall back to HTML+readability.

    AI builder: implement both paths. Firecrawl returns Markdown directly.
    HTML fallback should use requests + readability-lxml to extract main content.
    """
    raise NotImplementedError("AI builder: implement enrichment")
