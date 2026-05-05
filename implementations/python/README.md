# Python implementation

Pipeline + email output, written in Python 3.10+.

**Status:** v0 scaffolding. Module files are stubs with clear interfaces and TODOs. They are designed to be completed by an AI assistant working from `BUILDER-PROTOCOL.md` at the repo root.

## When to pick this implementation

See [`../../docs/stack-decision.md`](../../docs/stack-decision.md). Short version: pick Python if you have Python tooling on your machine, you want GitHub Actions for cron, and you only need email output (the dashboard is in the TypeScript implementation).

## Layout

```
implementations/python/
├── README.md                       you are here
├── requirements.txt                runtime dependencies
├── pipeline/
│   ├── __init__.py
│   ├── discover.py                 stage 1
│   ├── enrich.py                   stage 2
│   ├── categorize.py               stage 3
│   ├── dedupe.py                   stage 4
│   └── run.py                      orchestrator entrypoint
├── outputs/
│   ├── email/
│   │   ├── render.py               build the HTML digest
│   │   └── send.py                 provider adapter (Resend/Postmark/SES/Gmail)
│   └── dashboard/
│       ├── README.md               pointer to TS dashboard
│       └── schema.sql              Supabase schema (identical to TS)
└── .github/workflows/
    └── pipeline.yml                daily cron via GitHub Actions
```

## Setup

```bash
cd implementations/python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# from the repo root
cp .env.example .env.local
# edit .env.local with your keys
```

## Run

```bash
# dry-run (fetches and categorizes a small sample, prints output, sends nothing)
DRY_RUN=1 python -m pipeline.run

# real run (writes to Supabase, sends email if enabled)
python -m pipeline.run

# test the email send only
python -m outputs.email.send --test
```

## Configs

Reads from the repo's top-level `shared/` directory:
- `shared/sources.yaml`
- `shared/themes.yaml`
- `shared/output.yaml`

Reads env from `.env.local` at repo root.
