"""Stage 3: Categorize each enriched article via the configured LLM.

Single LLM call per article. Uses structured output (Anthropic tool use
or OpenAI JSON mode) to ensure responses match the schema.

Reads the rubric from shared/themes.yaml. Drops articles whose
relevance_score is below the configured threshold (but still records
them — useful for tuning).
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional

from .enrich import EnrichedArticle


@dataclass
class CategorizedArticle:
    url: str
    title: str
    source: str
    full_text: str
    summary: str
    themes: list[str]
    entities: list[str]
    relevance_score: float
    rejection_reason: Optional[str] = None


def categorize(
    articles: list[EnrichedArticle],
    themes_config: dict,
) -> list[CategorizedArticle]:
    """Categorize each article. Returns all articles, including rejected ones,
    so the dedupe stage can persist them and the user can tune the rubric.
    Email/dashboard outputs filter by rejection_reason themselves.
    """
    out: list[CategorizedArticle] = []
    for a in articles:
        result = _categorize_one(a, themes_config)
        if result:
            out.append(result)
    return out


def _categorize_one(
    article: EnrichedArticle,
    themes_config: dict,
) -> Optional[CategorizedArticle]:
    """One LLM call. Builds the prompt from themes_config, requests
    structured output, parses, and returns a CategorizedArticle.

    AI builder:
      - Use the LLM provider chosen during BUILDER-PROTOCOL interview
      - Structured output mode is non-negotiable (no free-text JSON parsing)
      - Apply the relevance threshold; below it, set rejection_reason and
        return the article anyway (don't drop — let stage 4 persist it)
      - Watch_list entities should always be tagged even if relevance_score
        falls below threshold
    """
    raise NotImplementedError("AI builder: implement categorization")


def _build_prompt(themes_config: dict) -> str:
    """Build the system prompt from themes config.

    AI builder: include theme descriptions, examples, the relevance rubric,
    and the entity-extraction config. Be specific. The prompt quality
    determines output quality.
    """
    raise NotImplementedError("AI builder: implement prompt builder")
