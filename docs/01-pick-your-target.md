# 01 — Pick your target

Before you touch the configs, decide what you actually want to track. The pipeline is the same shape no matter what. The quality of the output is decided by how clearly you define the target.

## The three target shapes

Most useful tracking jobs fall into one of three shapes. Pick the one that fits.

### A. A list of named entities

You care about a specific, finite list of things. Examples:
- A list of competitors (5–20 named companies)
- A list of journalists or analysts whose work you read
- A list of portfolio companies (for VCs)

**Strength:** specific, easy to verify coverage.
**Weakness:** misses adjacent signals — if a competitor not on your list ships something interesting, you don't see it.

### B. A topic or theme

You care about a subject area, regardless of who's talking about it. Examples:
- AI agents and agentic workflows
- B2B pricing strategy and packaging
- Supply chain risk in a specific region
- Workplace policy changes (RTO, layoffs, comp transparency)

**Strength:** picks up new entrants and emerging voices.
**Weakness:** noisy. Requires a sharper categorization rubric.

### C. A signal type within a vertical

You care about *events* of a certain shape, in a defined market. Examples:
- Series A funding rounds in fintech
- Exec changes at HR tech companies
- M&A activity in cybersecurity
- Product launches by Series B+ SaaS companies

**Strength:** directly actionable for sales / BD / investing workflows.
**Weakness:** the categorization rubric must be precise. False positives erode trust fast.

## Rules of thumb

- **Start narrow.** Pick the smallest version of your target that still feels useful. You can broaden later. Broad-then-narrow always feels worse than narrow-then-broad.
- **Define "interesting" out loud.** Before writing themes, write a one-paragraph definition of what makes an article worth reading. The themes are just a structured version of that paragraph.
- **Pick a frequency you'll actually consume.** Daily emails get archived unread within a week if you don't have a real consumption habit. Weekly or on-demand dashboards survive longer.
- **Pick a recipient list of one to start.** Just you. Add others after two weeks of clean output.

## Output of this step

Write down, in plain text:

1. **What I'm tracking:** [one sentence]
2. **Who is it for:** [yourself, your team, your CEO]
3. **What I'll do with it:** [act on it daily, weekly review, source content, brief the sales team]
4. **What "interesting" means to me:** [one paragraph]

This goes into your README or your private notes — the AI assistant uses it to help fill out `shared/sources.yaml` and `shared/themes.yaml`.

## Next

[`02-configure-sources.md`](./02-configure-sources.md) — translate your target into a list of feeds and search queries.
