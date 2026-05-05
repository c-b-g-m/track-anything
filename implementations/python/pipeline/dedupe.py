"""Stage 4: Dedupe and persist.

Two-step:
    1. URL canonicalization (strip www., fragments, tracking params)
    2. State check against Supabase articles table (or local JSON in dev)

New articles get inserted into Supabase. Returns the list of NEW articles
(those not already seen). Stage 5 outputs query Supabase, not this list.
"""

from __future__ import annotations
import logging
from typing import Optional
from urllib.parse import urlparse, urlunparse, parse_qsl, urlencode

from .categorize import CategorizedArticle

log = logging.getLogger(__name__)


def dedupe_and_store(articles: list[CategorizedArticle]) -> list[CategorizedArticle]:
    """Persist new articles to Supabase. Return only the ones that were new."""
    new_articles: list[CategorizedArticle] = []
    for a in articles:
        canonical = _canonicalize_url(a.url)
        if canonical is None:
            log.warning("dropping article with non-http(s) URL: %r", a.url)
            continue
        if _already_seen(canonical):
            continue
        _persist(a, canonical)
        new_articles.append(a)
    return new_articles


_ALLOWED_SCHEMES = {"http", "https"}


def _canonicalize_url(url: str) -> Optional[str]:
    """Strip www., lowercase scheme+host, drop fragment, drop tracking params.

    Returns None if the URL uses a non-http(s) scheme (e.g., javascript:,
    data:, file:). A malicious feed item with such a URL must not reach
    persistence or the digest renderer, where it could surface as an
    <a href> in an email or dashboard.
    """
    parsed = urlparse(url)
    if parsed.scheme.lower() not in _ALLOWED_SCHEMES:
        return None
    netloc = parsed.netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    # Drop common tracking params; keep semantic ones (id, p, post)
    drop_params = {"utm_source", "utm_medium", "utm_campaign", "utm_term",
                   "utm_content", "fbclid", "gclid", "ref", "ref_src"}
    kept = [(k, v) for k, v in parse_qsl(parsed.query) if k not in drop_params]
    query = urlencode(kept)
    return urlunparse((
        parsed.scheme.lower(),
        netloc,
        parsed.path.rstrip("/"),
        parsed.params,
        query,
        "",  # drop fragment
    ))


def _already_seen(canonical_url: str) -> bool:
    """Query Supabase articles table for existing url_canonical.

    AI builder: use the supabase client. Cache results within a single run
    to avoid N round trips.
    """
    raise NotImplementedError("AI builder: implement state check")


def _persist(article: CategorizedArticle, canonical_url: str) -> None:
    """Insert into articles table + junction tables for themes and entities.

    AI builder: handle the relational write transactionally. If theme/entity
    rows don't exist yet, create them.
    """
    raise NotImplementedError("AI builder: implement persistence")
