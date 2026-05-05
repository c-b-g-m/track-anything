"""Send the email digest via the configured provider.

Provider is auto-detected from env vars present:
    RESEND_API_KEY        -> Resend
    POSTMARK_SERVER_TOKEN -> Postmark
    SES_ACCESS_KEY_ID     -> Amazon SES

Usage:
    python -m outputs.email.send --test    # send a synthetic test email
"""

from __future__ import annotations
import os
import sys
import argparse

from .render import render_digest


def send_digest(articles: list, email_config: dict) -> None:
    """Render and send the digest. No-op if there are no new articles."""
    if not articles:
        return

    subject, html_body = render_digest(articles, email_config)

    sender = os.environ["EMAIL_FROM"]
    recipients = email_config["recipients"]

    if os.getenv("RESEND_API_KEY"):
        _send_via_resend(sender, recipients, subject, html_body)
    elif os.getenv("POSTMARK_SERVER_TOKEN"):
        _send_via_postmark(sender, recipients, subject, html_body)
    elif os.getenv("SES_ACCESS_KEY_ID"):
        _send_via_ses(sender, recipients, subject, html_body)
    else:
        raise RuntimeError(
            "No email provider configured. Set one of: "
            "RESEND_API_KEY, POSTMARK_SERVER_TOKEN, SES_ACCESS_KEY_ID"
        )


def _send_via_resend(sender, recipients, subject, html_body):
    raise NotImplementedError("AI builder: implement Resend send")


def _send_via_postmark(sender, recipients, subject, html_body):
    raise NotImplementedError("AI builder: implement Postmark send")


def _send_via_ses(sender, recipients, subject, html_body):
    raise NotImplementedError("AI builder: implement SES send")


def _test() -> None:
    """Send a synthetic test email so the user can verify provider wiring."""
    raise NotImplementedError("AI builder: implement test send")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", action="store_true", help="send a synthetic test email")
    args = parser.parse_args()
    if args.test:
        _test()
    else:
        print("Use this module via pipeline.run, or --test to send a test email.", file=sys.stderr)
        sys.exit(1)
