# Dashboard (Next.js)

The dashboard is a separate Next.js App Router application that reads from your Supabase tables and renders a feed of categorized articles with filters, search, and theme tags.

**Status:** v0 scaffolding. The Next.js app itself is not generated yet — your AI assistant should scaffold it during the BUILDER-PROTOCOL flow if you opted into the dashboard output.

## Recommended scaffold (run during BUILDER-PROTOCOL)

```bash
cd implementations/typescript/outputs/dashboard
npx create-next-app@latest . --typescript --tailwind --app --no-src-dir --import-alias "@/*"
npm install @supabase/supabase-js
```

After scaffolding, the AI builder should:

1. Add a `lib/supabase.ts` client using `SUPABASE_URL` and `SUPABASE_ANON_KEY`
2. Build an `app/page.tsx` that lists articles from the `articles` table (descending by `categorized_at`), with filters for themes and a relevance slider
3. Add an `app/article/[id]/page.tsx` detail view
4. Wire `output.yaml` config (default filter, lookback days, site title)
5. (Optional) Add Supabase Auth if `output.yaml`'s `dashboard.require_auth: true`

## Schema

Identical to the Python implementation: see [`schema.sql`](./schema.sql).

## Deployment

Recommended: a separate Vercel project pointing at this directory.

1. From Vercel, import the repo
2. Set root directory to `implementations/typescript/outputs/dashboard`
3. Add `SUPABASE_URL` and `SUPABASE_ANON_KEY` env vars
4. Deploy

Optional: add a custom domain.

## Why this isn't pre-built

The dashboard is the most opinionated piece of the template. Pre-building it would lock in choices about styling, auth, layout, and component library that your AI builder can make better with context from you. The README above is enough for an AI assistant to scaffold the right thing during the interview.
