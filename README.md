# Track Anything

> A template for building your own automated content tracking pipeline. Pick a thing you care about, point an AI assistant at this repo, and end up with a daily email or dashboard tracking it for you.

**Status:** v0 scaffolding. The structure, configs, and AI-builder protocol are in place. Implementation files are stubs designed to be completed by an AI assistant working with you. See [`BUILDER-PROTOCOL.md`](./BUILDER-PROTOCOL.md).

---

## What this is

A reusable blueprint for the same five-stage pattern, no matter what you want to track:

```
  ┌─────────────┐   ┌─────────────┐   ┌──────────────┐   ┌──────────┐   ┌────────────────┐
  │ 1. DISCOVER │ → │ 2. ENRICH   │ → │ 3. CATEGORIZE│ → │ 4. DEDUPE│ → │ 5. OUTPUT FORK │
  │ RSS + search│   │ Full-page   │   │ LLM scoring  │   │ URL + DB │   │ Email | Dash   │
  └─────────────┘   └─────────────┘   └──────────────┘   └──────────┘   └────────────────┘
```

**Stage 1 — Discover.** Pull candidate articles from RSS feeds, web search APIs, and an LLM-driven fallback for sources that don't expose feeds.

**Stage 2 — Enrich.** Scrape the full article so you're not categorizing on a 200-character snippet.

**Stage 3 — Categorize.** Use an LLM as a junior analyst — assign themes, extract entities, score relevance.

**Stage 4 — Dedupe.** Boring but load-bearing. Don't email the same article twice.

**Stage 5 — Output.** Pick where the result goes: a daily email digest, a web dashboard, or both.

---

## Who this is for

GTM professionals — demand generation, marketing operations, RevOps, founders, content marketers — who currently track things manually in browser tabs:

- Competitor product launches, pricing changes, ad creative
- Industry signals: funding rounds, exec moves, M&A activity
- Niche topic monitoring for content sourcing or thought leadership
- Buyer-intent signals: hiring announcements, job postings, regulatory shifts

If you're an engineer who builds pipelines for a living, this template will feel basic — that's the point.

---

## How to use this template

**This template is built for AI-assisted building.** You are not expected to read the code top to bottom and write the missing pieces by hand. You are expected to:

1. Clone this repo
2. Open it in [Claude Code](https://www.anthropic.com/claude-code), [Cursor](https://www.cursor.com/), or another AI coding assistant
3. Tell the assistant: *"Read `BUILDER-PROTOCOL.md` and walk me through the build."*
4. Answer the AI's interview questions (what to track, what's installed, where to deploy, which providers)
5. The AI picks the right implementation (`implementations/python/` or `implementations/typescript/`), wires the configs, and runs your first dry-run with you

If you don't have access to an AI coding assistant, see [`docs/05-deploy.md`](./docs/05-deploy.md) for a manual setup walkthrough.

---

## Repository structure

```
track-anything/
├── README.md                    you are here
├── BUILDER-PROTOCOL.md          the AI assistant reads this first
├── LICENSE                      MIT
├── .env.example                 every key the template might use
│
├── docs/                        teaching docs (language-agnostic)
│   ├── 01-pick-your-target.md   what to track + how to scope it
│   ├── 02-configure-sources.md  RSS, search queries, blocklists
│   ├── 03-categorize.md         themes and scoring rubric
│   ├── 04-choose-your-output.md the email-vs-dashboard fork
│   ├── 05-deploy.md             Vercel, GitHub Actions, Supabase, Resend
│   ├── stack-decision.md        when Python makes sense vs TypeScript
│   └── architecture.md          design notes and trade-offs
│
├── shared/                      configs both implementations read
│   ├── sources.example.yaml     copy to sources.yaml and edit
│   ├── themes.example.yaml      copy to themes.yaml and edit
│   └── output.example.yaml      copy to output.yaml and edit
│
├── implementations/
│   ├── python/                  pipeline + email output
│   └── typescript/              pipeline + email + dashboard
│
└── tests/
    └── fixtures/                canned RSS and scrape responses
```

**Note on the dashboard.** The dashboard is a Next.js app and lives only in the TypeScript implementation. If you choose Python for the pipeline + email path, your dashboard still runs from `implementations/typescript/outputs/dashboard/` and reads from the same Supabase tables. See [`docs/stack-decision.md`](./docs/stack-decision.md).

---

## What this template will NOT do for you

- It will not scrape sites that require login (LinkedIn, X, gated newsletters). The template uses public-only sources.
- It will not generate "hot takes" or content for you. This is tracking, not synthesis.
- It will not pick a topic for you. You bring the use case.
- It will not work for free at meaningful scale. Expect a few dollars to a few tens of dollars per month depending on volume — see [`docs/05-deploy.md`](./docs/05-deploy.md) for a cost model.

---

## License

MIT — see [`LICENSE`](./LICENSE). Use it, modify it, ship it. No warranty.

---

## Contributing

This is a template repo, not a product. Issues and PRs that improve the teaching docs, the BUILDER-PROTOCOL flow, or the implementation stubs are welcome. Feature creep is not.
