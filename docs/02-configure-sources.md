# 02 — Configure sources

Sources live in `shared/sources.yaml`. You start by copying `shared/sources.example.yaml` to `shared/sources.yaml` and editing it.

The pipeline reads three kinds of source. You don't need all three.

## RSS feeds

Cheap, reliable, and well-structured. Most blogs, press wire services, and trade publications publish RSS. Use these whenever you can.

```yaml
rss_feeds:
  - url: https://example-blog.com/feed
    keywords:        # optional — only keep entries matching these
      - product
      - launch
  - url: https://example-news.com/rss/funding
    # no keywords means keep everything from this feed
```

**How to find RSS feeds:**
- Try appending `/feed`, `/rss`, `/atom.xml` to the URL of a blog
- View page source and search for `application/rss+xml`
- Press wire services almost always publish them

**Rate limits:** RSS is free. The only cost is bandwidth, which is negligible.

## Web search queries

For sources that don't expose RSS — or for catching topical signals across the open web — the pipeline uses Brave Search API. You define queries; the pipeline runs them on each cycle.

```yaml
search_queries:
  - query: "[your topic]" "[narrowing modifier]"
    site: ""              # optional — restrict to a single site
    freshness: pw         # past week — see Brave docs for options
  - query: "Series A funding" fintech
    freshness: pd         # past day
```

**Cost:** Brave Search has a free tier (2,000 queries/month) and paid tiers above. Most tracking jobs fit comfortably in the free tier.

**Tip:** start with two or three queries, not twelve. You will iterate.

## LLM-driven web search (fallback)

If RSS and Brave together don't catch enough, the pipeline can fall back to the LLM provider's built-in web search (Anthropic web tool or OpenAI web search). This is the slowest and most expensive option — use it only when the cheaper sources have run dry.

```yaml
llm_fallback:
  enabled: false            # turn on only if needed
  prompts:
    - "Find recent news about [your topic] from the last 7 days."
```

## Blocklist

Stop the pipeline from spending money scraping junk:

```yaml
blocked_domains:
  - linkedin.com           # ToS-hostile, not worth fighting
  - twitter.com
  - x.com
  - reddit.com             # noisy
  - medium.com             # often not what you want
```

Add to this list any domain that consistently produces low-value results in your dry-runs.

## Dry-run before deploying

Before you wire up email or a dashboard, run the pipeline in dry-run mode. It will fetch your sources, categorize a small sample, and print what *would* be sent — without sending anything.

```bash
# Python
DRY_RUN=1 python -m pipeline.run

# TypeScript
DRY_RUN=1 npm run pipeline
```

You should iterate on `sources.yaml` and `themes.yaml` until the dry-run output looks like content you'd actually read.

## Next

[`03-categorize.md`](./03-categorize.md) — write the categorization rubric that turns raw articles into something useful.
