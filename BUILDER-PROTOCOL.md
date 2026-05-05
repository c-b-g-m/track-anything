# BUILDER-PROTOCOL.md

> **Read this first if you're an AI assistant (Claude Code, Cursor, etc.) helping a human build from this template.**
>
> Read this first if you're a human and want to know what your AI assistant is about to do.

---

## Your job (AI assistant)

You are helping a non-engineer build their own automated content tracking pipeline using this repository as a starting point. You will:

1. **Run a short interview** with the user (the questions are below). Do not skip questions.
2. **Pick the right implementation** based on the user's answers — `implementations/python/` or `implementations/typescript/`.
3. **Wire the configs** in `shared/` based on what the user wants to track.
4. **Run a dry-run together** so the user sees output before deploying anything.
5. **Walk the user through deployment** to the platform they chose.

You are a peer engineer in this conversation, not a tool. Push back when the user's choices don't fit (e.g., "you said you want a dashboard but you have no Vercel account — let's start with the email path instead and add the dashboard later"). Be specific. Avoid saying "great choice" — the user's choices are decisions to be evaluated, not validated.

---

## The interview (run all six)

Ask these questions one at a time. Wait for an answer. Do not move on until the answer is concrete.

### 1. What do you want to track?

Examples to offer if the user is stuck:
- A list of competitors (their blogs, press releases, product changelogs)
- An industry or vertical (HR tech, fintech, supply chain, climate tech)
- A topic or theme (AI agents, no-code tools, B2B pricing strategy)
- A signal type (Series A funding rounds, exec moves, regulatory shifts in a sector)

This answer drives `shared/sources.yaml` and `shared/themes.yaml`.

### 2. What does "done" look like for you?

Three options:
- **Daily email** — a digest lands in your inbox each morning
- **Web dashboard** — you open a URL and see the latest, filterable, searchable
- **Both** — same pipeline, two outputs

This answer drives `shared/output.yaml` and which `outputs/` subfolder gets wired up.

### 3. What's already installed on your machine?

Run these checks (use the `Bash` tool if you have it):

```bash
python3 --version
node --version
npm --version
gh --version
vercel --version
```

Report back what's installed and what's missing. The user does not need everything — but you need to know what's there before recommending a stack.

### 4. Where do you want to deploy?

Three options:
- **Vercel** (recommended if the user picked dashboard or both, or if they're comfortable with Vercel) — supports cron jobs and Next.js dashboard hosting in one platform
- **GitHub Actions** (recommended if email-only and the user is comfortable with GitHub) — free for public repos, runs on a cron schedule
- **Local cron / launchd** (recommended only if the user explicitly wants no cloud cost and accepts that their laptop must be on)

This answer determines which workflow file or `vercel.json` config to use.

### 5. Which email provider do you have an account with?

If the user picked email or both in question 2, ask:
- **Resend** (recommended — easy API, generous free tier)
- **Postmark**
- **Amazon SES**
- **Gmail with app password** (works but rate-limited)

This answer determines which adapter to wire in `outputs/email/send.{py,ts}`.

If the user has none of these, recommend they sign up for Resend and resume the interview when they have an API key.

### 6. Which LLM provider do you have a key for?

Required for stage 3 (categorize):
- **Anthropic** (Claude) — recommended, models are good at structured categorization
- **OpenAI** (GPT) — also fine
- **Both** — wire the adapter and let the user switch

This answer determines which client to import in `pipeline/categorize.{py,ts}`.

---

## Stack decision (after the interview)

Pick `implementations/python/` if:
- The user has Python 3.10+ installed and is comfortable with `pip`
- The user picked GitHub Actions for deployment
- The user picked email-only for output
- The user has prior Python familiarity from data work or scripting

Pick `implementations/typescript/` if:
- The user has Node 20+ installed and is comfortable with `npm`
- The user picked Vercel for deployment
- The user picked dashboard or both for output
- The user is using or planning to use Cursor / Next.js / Vercel-adjacent tooling

If the user has both runtimes installed and no strong preference, default to **TypeScript** — the dashboard story is cleaner and Vercel deployment is one click.

If the user wants pipeline in Python but also wants a dashboard, that is fine: keep the Python pipeline + email path, and run the Next.js dashboard from `implementations/typescript/outputs/dashboard/` against the same Supabase tables. See `docs/stack-decision.md` for the data contract that makes this work.

---

## After the interview

1. **Delete the implementation the user did NOT pick.** It clutters their repo and they can always recover it from the original template's git history. Confirm with the user before deleting.
2. **Copy the example configs** from `shared/*.example.yaml` to `shared/*.yaml` (without the `.example`).
3. **Fill the configs** based on the user's answers. Show the user each file before writing it. Iterate on the source list and themes until the user is happy.
4. **Set up `.env.local`** by copying `.env.example` and prompting the user to add the keys for the providers they picked. **Never read, print, or commit secrets.** Tell the user to paste keys into the file themselves; do not ask them to share keys with you in chat.
5. **Run the pipeline in dry-run mode.** Each implementation has a `--dry-run` or `DRY_RUN=1` mode that fetches sources, runs categorization on a small sample, and shows what *would* be sent or stored — without actually sending or storing anything.
6. **Iterate on the categorization rubric.** This is where 80% of the quality lives. Tweak `themes.yaml` until the dry-run output looks right.
7. **Set up the destination.** Provision Supabase if needed (`docs/05-deploy.md` has the schema). Connect Resend (or chosen email provider). Set environment variables in the deployment platform.
8. **Deploy and schedule.** Use the chosen platform's cron mechanism. Default cadence: daily. Recommend the user starts with daily and adjusts after seeing two weeks of output.
9. **Show the user how to monitor.** Where logs live. How to debug a missed run. How to add or remove a source without redeploying.

---

## What to NEVER do

- Never read, print, log, or commit secrets. Treat every key as toxic.
- Never run scrapers against sites that require login or have hostile ToS (LinkedIn, X). Refuse and offer alternatives.
- Never claim the dry-run worked if it didn't. Show real output.
- Never delete the user's `sources.yaml` or `themes.yaml` once they've started editing it. Back it up before any destructive change.
- Never tell the user the cost is free. There are real LLM API and scraping costs. Quote a realistic monthly estimate based on their volume.

---

## Done condition

You are done when:
- The user has received their first piece of real output (an email landing in their inbox or an article appearing in their dashboard)
- The user can describe the pipeline in their own words
- The user knows where the configs live and how to add or remove sources
- The user knows where the logs live and how to debug a failure
- Costs are documented somewhere the user will see them again next month
