# Architecture

The pipeline is five stages, run sequentially per cycle. Each stage has one job. The contract between stages is a list of article objects with progressively more fields populated.

```
                                                          stage 5
                                                          fork
                                                            │
  ┌──────────┐  ┌─────────┐  ┌────────────┐  ┌────────┐  ┌─┴────┐
  │ discover │ →│ enrich  │ →│ categorize │ →│ dedupe │ →│ email│
  └──────────┘  └─────────┘  └────────────┘  └────────┘  └──────┘
                                                          ┌──────┐
                                                          │ dash │
                                                          └──────┘
```

## Stage 1 — Discover

**Input:** `shared/sources.yaml`
**Output:** list of `{url, title, source, raw_snippet, fetched_at}` candidates
**Modules:** `pipeline/discover.{py,ts}`

Three discovery layers, in order:
1. **RSS feeds.** Fastest and free. Returns title + summary + link.
2. **Brave Search API.** For sources without RSS or for topical signals.
3. **LLM web search fallback.** Only if the first two come up dry. Slowest and most expensive.

The output is a deduplicated-by-URL list of candidates. (Hard dedupe happens in stage 4 against historical state; this is just within-batch dedupe.)

## Stage 2 — Enrich

**Input:** discovery candidates
**Output:** same list with `{full_text, fetched_html_at}` populated
**Modules:** `pipeline/enrich.{py,ts}`

Two paths:
1. **Firecrawl** (if `FIRECRAWL_API_KEY` is set). Returns clean Markdown of the article.
2. **HTML fetch fallback.** `requests` (Python) or `fetch` (TS), with `readability` / `@mozilla/readability` to extract main content.

Failed enrichments are dropped from the pipeline (logged, not silently swallowed).

## Stage 3 — Categorize

**Input:** enriched articles
**Output:** same list with `{themes, entities, summary, relevance_score, rejection_reason}` populated
**Modules:** `pipeline/categorize.{py,ts}`

Single LLM call per article. Uses structured output (Anthropic tool use or OpenAI JSON mode) to ensure the response matches the schema.

The prompt is built from `shared/themes.yaml`. Articles below the relevance threshold get `rejection_reason` set and are excluded from outputs (but still recorded in the DB for tuning).

## Stage 4 — Dedupe

**Input:** categorized articles
**Output:** same list, minus articles already seen
**Modules:** `pipeline/dedupe.{py,ts}`

Two-step:
1. **URL normalization.** Strip `www.`, strip query params (except articulated allowlist like `?id=`), strip fragments, lowercase domain.
2. **State check.** Compare normalized URL against either:
   - Supabase `articles.url_canonical` column (preferred — survives across runners)
   - Local `state/processed_urls.json` file (works for local dev only — GitHub Actions wipes it)

New articles get inserted into Supabase here. Outputs in stage 5 query Supabase, not the in-memory list.

## Stage 5 — Output

**Input:** new articles in Supabase since last run (queried by output module, not passed in-memory)
**Output:** email sent and/or dashboard updated
**Modules:** `outputs/email/`, `outputs/dashboard/`

Either or both can be enabled in `shared/output.yaml`. They are independent — the email module doesn't know about the dashboard, and vice versa.

## Why this shape

- **Stages are independent and dumb.** Each one does one thing. You can swap any stage's implementation without touching the others.
- **Contract is the data, not the function signature.** The Supabase schema is the durable contract. Any language, any runtime can read or write it.
- **State is external.** The pipeline is stateless between runs. All persistence lives in Supabase (or, for solo dev, a JSON file).
- **Outputs query the DB.** This is what makes "wire both outputs" cheap — they're just two consumers of the same table.

## Failure handling

- Stage 1 (discover): failed feeds logged + skipped, pipeline continues
- Stage 2 (enrich): failed enrichments dropped from the batch
- Stage 3 (categorize): retried once per article on transient errors, then dropped
- Stage 4 (dedupe): a DB write failure aborts the run (data integrity matters)
- Stage 5 (email): a send failure logs and aborts; the dedupe state has already been written, so the next run won't re-process

Each run logs to `pipeline_runs` table:
```
started_at | ended_at | articles_found | articles_kept | articles_dropped | error
```

This is your debug-the-cron-job-from-last-Tuesday view.

## What this architecture is NOT good at

- **Real-time alerts.** It's batch-oriented. The fastest cadence is hourly without rebuilding parts.
- **Heavy scrape volumes.** Firecrawl rate limits and LLM token costs both scale linearly. Beyond a few hundred articles per day, you'd want a queue + worker model instead of a single sequential script.
- **Sites that require login.** No auth handling. By design.
- **Multi-tenant SaaS.** This is a single-tenant tool. One repo, one user (or one team), one tracker.
