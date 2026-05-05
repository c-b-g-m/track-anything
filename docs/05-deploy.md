# 05 — Deploy

This is the manual setup walkthrough. If you're working with an AI assistant via [`BUILDER-PROTOCOL.md`](../BUILDER-PROTOCOL.md), it does most of this for you.

## Prerequisites

- A GitHub account
- A Supabase account (free tier is fine to start)
- An Anthropic OR OpenAI API key
- An email provider account (Resend recommended) — only if your output config includes email
- Optionally: a Vercel account (recommended for dashboard or both paths)
- Optionally: a Brave Search API key
- Optionally: a Firecrawl API key

## Step 1 — Provision Supabase

1. Create a new project at [supabase.com](https://supabase.com)
2. Wait for the project to provision (~2 min)
3. From the project dashboard, copy:
   - Project URL → `SUPABASE_URL` in your env
   - `service_role` key → `SUPABASE_SERVICE_ROLE_KEY`
   - `anon` key → `SUPABASE_ANON_KEY` (only needed if you're running the dashboard)
4. Open the SQL editor and run the schema from `implementations/python/outputs/dashboard/schema.sql` (or `implementations/typescript/outputs/dashboard/schema.sql` — they are identical)

The schema creates four tables: `articles`, `themes`, `entities`, and a junction `article_themes`. Plus a `pipeline_runs` table for observability. Row Level Security policies are included; review them before pointing a public client at the dashboard.

## Step 2 — Set environment variables locally

```bash
cp .env.example .env.local
# edit .env.local — add only the keys for the providers you picked
```

Test locally:

```bash
# Python
DRY_RUN=1 python -m pipeline.run

# TypeScript
DRY_RUN=1 npm run pipeline
```

You should see articles being fetched, categorized, and printed to stdout. If anything breaks here, fix it before deploying.

## Step 3 — Pick your scheduler

### Option A — GitHub Actions (free, recommended for email-only)

The workflow file lives at `implementations/python/.github/workflows/pipeline.yml` (or `implementations/typescript/.github/workflows/pipeline.yml`).

1. Push your repo to GitHub
2. In your repo's Settings → Secrets and variables → Actions, add the same env vars from your `.env.local`
3. The workflow runs daily on cron (default: 13:00 UTC). Edit the cron line to taste.
4. Trigger a manual run from the Actions tab to confirm it works

**Cost:** free for public repos. Private repos get 2,000 free Action minutes/month, which is more than enough for a daily run.

### Option B — Vercel Cron (recommended for dashboard or both paths)

The TypeScript implementation includes a `vercel.json` with a cron config and an API route at `app/api/cron/route.ts`.

1. Push your repo to GitHub
2. Import the project into Vercel — point at `implementations/typescript/`
3. Add env vars in Vercel project settings
4. Vercel runs the cron job automatically. Default: daily at 13:00 UTC.
5. Trigger a manual run by hitting the cron endpoint with the `CRON_SECRET` header

**Cost:** free for hobby projects (with usage limits). Paid plan starts at $20/user/month.

### Option C — Local cron / launchd (only if you want zero cloud cost)

You run the pipeline on your own machine. Acceptable for solo use, fragile if your laptop sleeps or travels.

```bash
# crontab -e
0 13 * * * cd /path/to/track-anything && DRY_RUN=0 python -m pipeline.run >> ~/track-anything.log 2>&1
```

## Step 4 — Wire the email provider (if applicable)

For Resend (recommended):
1. Create an account at [resend.com](https://resend.com)
2. Verify a sending domain (or use the sandbox `onboarding@resend.dev` for testing only)
3. Add `RESEND_API_KEY` and `EMAIL_FROM` to your env
4. Add at least one recipient to `EMAIL_TO`

Run a test send manually:
```bash
# Python
python -m outputs.email.send --test

# TypeScript
npm run send:test
```

## Step 5 — Deploy the dashboard (if applicable)

The dashboard is in `implementations/typescript/outputs/dashboard/`. Deploy it as a separate Vercel project (or the same project with two routes — your call).

1. From Vercel, import the same repo, pointing the root at `implementations/typescript/outputs/dashboard/`
2. Add `SUPABASE_URL` and `SUPABASE_ANON_KEY` to env vars
3. Deploy

Default URL will be `<project>.vercel.app`. Add a custom domain in Vercel if desired.

## Step 6 — Monitor

After deploying, the first thing to check is **whether the cron actually fires.** GitHub Actions and Vercel both have a logs UI. Check it the morning after your first scheduled run.

Pipeline runs are also logged to the `pipeline_runs` Supabase table — query it from the SQL editor:

```sql
select started_at, ended_at, articles_found, articles_kept, articles_dropped, error
from pipeline_runs
order by started_at desc
limit 10;
```

## Cost model

A realistic monthly estimate for a small tracker (one user, ~25 articles/day, daily email):

| Item | Provider | Monthly cost |
|---|---|---|
| LLM categorization | Anthropic (claude-sonnet-4-6) | $5–$15 |
| LLM categorization | OpenAI (gpt-4o-mini) | $1–$5 |
| Web search | Brave Search free tier | $0 |
| Scraping | Firecrawl (light use) | $0–$20 |
| Storage | Supabase free tier | $0 |
| Hosting | Vercel hobby OR GitHub Actions | $0 |
| Email send | Resend free tier (3k/month) | $0 |
| **Total** | | **$1–$40/month** |

At higher volumes (250+ articles/day), expect the LLM line to scale roughly linearly.

## Common gotchas

- **First cron run silent.** Check whether your scheduler's cron is in UTC vs local. The default in the workflow files is UTC.
- **Email goes to spam.** Resend's sandbox sender doesn't authenticate from your domain. Set up a real sending domain before relying on inbox delivery.
- **Categorization output too noisy.** Almost always a `themes.yaml` problem, not a model problem. See `03-categorize.md`.
- **Same article keeps appearing.** Check the dedupe state. If you're using JSON state, make sure it persists between runs (GitHub Actions wipes the working directory each run — use Supabase state instead).
