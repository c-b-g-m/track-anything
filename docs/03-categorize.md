# 03 — Categorize

This is where the LLM earns its keep. Categorization turns a pile of raw articles into something filterable, scannable, and trustworthy. Spend more time here than anywhere else.

Categorization config lives in `shared/themes.yaml`.

## What categorization actually produces

For every article that survives discovery, the LLM returns a structured object:

```json
{
  "url": "https://example.com/post",
  "title": "Some article title",
  "summary": "One- or two-sentence plain summary.",
  "themes": ["product-launch", "ai-tooling"],
  "entities": ["AcmeCo", "Acme Product"],
  "relevance_score": 0.85,
  "rejection_reason": null
}
```

The `themes`, `entities`, and `relevance_score` are what make the output useful. The rest is plumbing.

## Designing your themes

A theme is a category that an article belongs to (or doesn't). Good themes are:

- **Mutually distinct** — an article should usually fall into 1–3 themes, not 7
- **Stable over time** — themes you wrote three months ago should still mean what they meant then
- **Worth filtering by** — every theme should be one you'd want to filter on in a dashboard

Bad themes:
- **"Important"** — too vague, becomes noise
- **"AI"** — too broad, everything matches
- **"Q3 2026 product strategy notes"** — too narrow, won't survive next quarter

## The themes config

```yaml
themes:
  - id: product-launch
    description: >
      A vendor announces or releases a new product, major version,
      or significant feature. Includes betas and limited releases.
    examples:
      - "Acme launches AcmeAgent 2.0 with multi-agent orchestration"
      - "Beta announcement for the new pricing tier"

  - id: funding
    description: >
      A company raises capital — Series A through later rounds, or
      strategic investments. Excludes IPOs (use 'ipo' theme instead).
    examples:
      - "Acme closes $40M Series B led by Foo Capital"

  - id: exec-move
    description: >
      A senior executive joins, leaves, or changes role at a tracked
      company. Include CRO, VP Sales, CMO, CEO, CFO, COO, founders.
    examples:
      - "Jane Doe joins Acme as Chief Revenue Officer"
```

Each theme needs a description specific enough that the LLM can apply it consistently. Examples are not optional — they materially improve precision.

## Relevance scoring

The LLM also scores how relevant the article is to your overall target (the thing you wrote down in step 01). Articles below a threshold are dropped silently or marked rejected.

```yaml
relevance:
  threshold: 0.6           # 0.0 to 1.0; below this, the article is dropped
  rubric: >
    Score 1.0 if the article is directly about [your topic] and would be
    worth a busy professional's 2 minutes. Score 0.0 if the article merely
    mentions the topic in passing or is fundamentally about something else.
```

**Tuning:** start at 0.6. After the first week of output, raise to 0.7 if you're getting too much noise; lower to 0.5 if you're missing things.

## Entity extraction

If you're tracking named entities (companies, products, people), tell the LLM what to extract:

```yaml
entities:
  extract:
    - companies          # any company name mentioned
    - products           # named products from any company
    - people             # named individuals (extract carefully — accuracy matters)
  watch_list:
    - Acme Corp          # always tag if mentioned
    - Foo Industries
```

The watch_list is the lightest-weight way to make sure articles about specific named entities never slip past you, even if relevance scoring would otherwise reject them.

## How to know your rubric is working

Run the pipeline in dry-run mode against ~50 candidate articles. For each:

1. Read the article (or at least skim it)
2. Read the LLM's themes, entities, and relevance score
3. Decide whether you agree

If you disagree with more than 1 in 5, the rubric needs work. Most often the fix is sharper theme descriptions or better examples.

## Cost note

Categorization is the largest LLM cost in the pipeline. Each article processed costs one Claude/GPT call (typically a few cents at most for `claude-sonnet-4-6` or `gpt-4o-mini`). At 25 articles per day, monthly cost is small — usually under $20. At 250 articles per day, plan for $50–$200/month depending on model choice.

## Next

[`04-choose-your-output.md`](./04-choose-your-output.md) — pick where the categorized output goes.
