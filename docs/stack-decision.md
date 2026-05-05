# Stack decision — Python or TypeScript?

This template ships both a Python and a TypeScript implementation. They produce identical output. The difference is runtime, deploy story, and what's already in your toolbelt.

## Quick decision

**Pick TypeScript if any of these are true:**
- You use Cursor, Vercel, or Next.js
- You want a dashboard (it's Next.js — TS is the natural fit)
- You're more comfortable with `npm` than `pip`
- You want one stack end-to-end

**Pick Python if any of these are true:**
- You already have Python tooling on your machine and a venv habit
- You prefer GitHub Actions over Vercel for cron
- You only want email output (no dashboard)
- You're going to extend the pipeline with data science work later (pandas, scikit-learn, etc.)

**If both could work:** default to TypeScript. Vercel's one-click deploy + Next.js dashboard is the gentler ramp.

## What's the same

- The five-stage pipeline shape (discover → enrich → categorize → dedupe → output)
- The `shared/sources.yaml`, `shared/themes.yaml`, `shared/output.yaml` configs
- The Supabase schema (`articles`, `themes`, `entities`, `article_themes`, `pipeline_runs`)
- The relevance scoring rubric and the structured-output contract
- The `.env.example` keys

## What's different

| | Python | TypeScript |
|---|---|---|
| RSS parsing | `feedparser` | `rss-parser` |
| Web scraping | `firecrawl-py` + `requests` fallback | `@mendable/firecrawl-js` + `fetch` fallback |
| LLM client | `anthropic`, `openai` | `@anthropic-ai/sdk`, `openai` |
| Email render | Jinja2 → HTML | React Email → HTML |
| Email send | Provider SDK | Provider SDK |
| Scheduler | GitHub Actions (workflow file) | Vercel Cron (vercel.json + API route) |
| Dashboard | Not included — defers to TS dashboard | Next.js App Router |

## Mixing implementations

Yes, you can do this. The shared Supabase schema is the contract.

**Example: Python pipeline + email, TypeScript dashboard.**
- Python implementation runs on GitHub Actions, writes to Supabase, sends email
- Next.js dashboard from `implementations/typescript/outputs/dashboard/` deploys to Vercel separately, reads from the same Supabase tables
- Configs in `shared/` are read by both

Why you'd do this: you have Python expertise, you don't want to maintain a TS pipeline, but you still want the polished dashboard.

## When to switch later

Switching from Python to TypeScript (or vice versa) is straightforward because the configs and schema are shared. You re-implement the pipeline logic only — and most of it is glue code anyway.

The expensive thing to redo is your `themes.yaml` rubric. That's portable across both.
