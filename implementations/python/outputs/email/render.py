"""Render the email digest as HTML.

Uses Jinja2 templates. CSS is inlined via premailer for max
email-client compatibility.
"""

from __future__ import annotations
from typing import Iterable

# from jinja2 import Environment, FileSystemLoader, select_autoescape
# from premailer import transform


def render_digest(articles: Iterable, config: dict) -> tuple[str, str]:
    """Return (subject, html_body) for the digest email.

    AI builder:
      - Configure Jinja2 with autoescape ENABLED — non-negotiable. The
        article summary, title, and entity names come from an LLM
        operating on scraped, untrusted content. Without escaping, a
        page-controlled string like <script>...</script> in `summary`
        becomes stored XSS in the digest:

            env = Environment(
                loader=FileSystemLoader("templates"),
                autoescape=select_autoescape(["html", "xml"]),
            )

      - Subject template comes from config["subject_template"]
      - Pick the right template based on config["template"] (digest|per-article|summary-only)
      - Inline CSS with premailer.transform before returning
      - Cap items at config["max_items"]
      - Validate article.url scheme is http(s) before emitting <a href>
        (canonicalization in stage 4 already drops other schemes, but
        defense in depth)
    """
    raise NotImplementedError("AI builder: implement digest renderer")
