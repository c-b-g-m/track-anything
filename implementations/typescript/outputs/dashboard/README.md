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

1. Add a server-only `lib/supabase-server.ts` client that uses `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY`. Mark the file with `import "server-only";` so a build error is raised if it's ever imported into a client component.
2. Add `app/api/articles/route.ts` (and any sibling routes — `app/api/articles/[id]/route.ts`, `app/api/themes/route.ts`) that read from Supabase using that server-only client and return JSON. These routes are the only path through which the dashboard reads from the database.
3. Build `app/page.tsx` and `app/article/[id]/page.tsx` as Server Components that `fetch()` from the API routes (or call the server-only client directly). Apply theme filters, a relevance slider, and a date lookback in the route handlers.
4. Wire `output.yaml` config (default filter, lookback days, site title)
5. (Optional) Add Supabase Auth if `output.yaml`'s `dashboard.require_auth: true`. When auth is on, the API routes can additionally check the requester's session before returning data.

### Why service-side, not anon-key client-side

The schema enables RLS on every table with no policies, so an anon-key
client would return empty rows out of the box. The two ways to fix
that are:

- **Service-side proxy (this template's choice).** All reads go
  through API routes that use `SUPABASE_SERVICE_ROLE_KEY`, which stays
  on the server. RLS stays locked down. The dashboard surface stays
  small and easy to audit.
- **Anon-key client-side.** Would require adding `for select to anon
  using (true)` policies to every table. Lower friction, but the
  failure mode if a builder later mis-handles the service-role key
  (e.g., adds it to `NEXT_PUBLIC_*`) is total data exposure.

If you have a strong reason to switch to anon-key client-side, also
add explicit RLS policies to `schema.sql` and remove the API routes.
Don't ship a hybrid where some reads use service_role on the client.

## Schema

Identical to the Python implementation: see [`schema.sql`](./schema.sql).

## Deployment

Recommended: a separate Vercel project pointing at this directory.

1. From Vercel, import the repo
2. Set root directory to `implementations/typescript/outputs/dashboard`
3. Add env vars: `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY`. **Do not** prefix the service-role key with `NEXT_PUBLIC_` — it must never be inlined into the client bundle.
4. Deploy

Optional: add a custom domain.

## Why this isn't pre-built

The dashboard is the most opinionated piece of the template. Pre-building it would lock in choices about styling, auth, layout, and component library that your AI builder can make better with context from you. The README above is enough for an AI assistant to scaffold the right thing during the interview.
