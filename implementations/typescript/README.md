# TypeScript implementation

Pipeline + email + dashboard, written in TypeScript on Node 20+.

**Status:** v0 scaffolding. Module files are stubs with clear interfaces and TODOs. They are designed to be completed by an AI assistant working from `BUILDER-PROTOCOL.md` at the repo root.

## When to pick this implementation

See [`../../docs/stack-decision.md`](../../docs/stack-decision.md). Short version: pick TypeScript if you use Cursor / Vercel / Next.js, want a dashboard, or want one stack end-to-end.

## Layout

```
implementations/typescript/
├── README.md                       you are here
├── package.json
├── tsconfig.json
├── vercel.json                     Vercel Cron config
├── pipeline/
│   ├── discover.ts                 stage 1
│   ├── enrich.ts                   stage 2
│   ├── categorize.ts               stage 3
│   ├── dedupe.ts                   stage 4
│   └── run.ts                      orchestrator entrypoint
└── outputs/
    ├── email/
    │   ├── render.tsx              React Email template
    │   └── send.ts                 provider adapter (Resend/Postmark/SES)
    └── dashboard/
        ├── README.md               Next.js dashboard
        └── schema.sql              Supabase schema (identical to Python)
```

## Setup

```bash
cd implementations/typescript
npm install

# from the repo root
cp .env.example .env.local
# edit .env.local with your keys
```

## Run

```bash
# dry-run (fetches and categorizes a small sample, prints output, sends nothing)
DRY_RUN=1 npm run pipeline

# real run (writes to Supabase, sends email if enabled)
npm run pipeline

# test the email send only
npm run send:test
```

## Configs

Reads from the repo's top-level `shared/` directory:
- `shared/sources.yaml`
- `shared/themes.yaml`
- `shared/output.yaml`

Reads env from `.env.local` at repo root.
