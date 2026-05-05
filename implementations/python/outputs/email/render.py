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
      - Subject template comes from config["subject_template"]
      - Pick the right template based on config["template"] (digest|per-article|summary-only)
      - Inline CSS with premailer.transform before returning
      - Cap items at config["max_items"]
    """
    raise NotImplementedError("AI builder: implement digest renderer")
