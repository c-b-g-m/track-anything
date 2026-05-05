# 04 — Choose your output

The first four stages of the pipeline (discover, enrich, categorize, dedupe) are identical no matter what you do with the result. Stage 5 — output — is where you fork.

## The fork

```
                                        ┌──────────────────┐
                                        │ EMAIL (push)     │
                                        │ delivered to     │
                                        │ inbox daily      │
        ┌──────────┐  ┌──────────────┐  └──────────────────┘
        │ pipeline │ →│ stage 5 fork │ →
        └──────────┘  └──────────────┘  ┌──────────────────┐
                                        │ DASHBOARD (pull) │
                                        │ open URL when    │
                                        │ you want to look │
                                        └──────────────────┘
```

You can pick either, or both. They share the same upstream pipeline and the same Supabase tables — so wiring both is significantly less work than building two separate pipelines.

## Decision tree

**Pick email if:**
- You'll act on the output daily
- You want a habit-forming "morning briefing" feel
- You want to share with a small group (your team, your CEO)
- You don't want to maintain a web app

**Pick dashboard if:**
- You'll consult the output on demand, not on a schedule
- You want to filter, search, and tag entries
- You want history — "what changed this month?"
- You're comfortable with a Vercel + Supabase setup

**Pick both if:**
- You want a daily summary AND a searchable archive
- You're willing to spend an extra 30 minutes wiring the second output

## Email path

The email output renders a digest of new, relevant articles since the last run, then sends it via your chosen email provider (Resend, Postmark, SES, or Gmail).

```yaml
# shared/output.yaml
outputs:
  email:
    enabled: true
    frequency: daily       # daily | weekly
    send_at: "08:00"       # local time, used by your scheduler
    recipients:
      - you@example.com
    template: digest       # digest | per-article | summary-only
    max_items: 15          # cap items per email
```

**Implementation files:**
- Python: `implementations/python/outputs/email/`
- TypeScript: `implementations/typescript/outputs/email/` (uses React Email for HTML)

## Dashboard path

The dashboard is a Next.js app in `implementations/typescript/outputs/dashboard/`. It reads from Supabase and renders a feed of articles with filters, search, theme tags, and a date range picker.

```yaml
# shared/output.yaml
outputs:
  dashboard:
    enabled: true
    site_title: "My tracker"
    default_filter:
      themes: []           # empty = show all themes
      relevance_min: 0.6
      lookback_days: 14
```

**Important:** the dashboard is Next.js + TypeScript regardless of which pipeline implementation you picked. If you went with the Python pipeline, you can still run the Next.js dashboard against the same Supabase tables — see [`stack-decision.md`](./stack-decision.md) for the data contract.

## Both paths

Wire both in the same `output.yaml`:

```yaml
outputs:
  email:
    enabled: true
    # ... email config ...
  dashboard:
    enabled: true
    # ... dashboard config ...
```

The pipeline writes to Supabase regardless. The email step queries Supabase for "new since last send" and renders a digest. The dashboard queries Supabase live.

## What to ignore at the start

- **Tagging beyond themes.** The LLM can extract a lot. Resist adding ten more fields until you've actually missed information twice.
- **Web push notifications, Slack, mobile alerts.** Add later. Email is the universal first delivery target.
- **Multi-recipient logic with personalization.** Send to one address. Forward manually if needed.

## Next

[`05-deploy.md`](./05-deploy.md) — get the pipeline running on a schedule.
