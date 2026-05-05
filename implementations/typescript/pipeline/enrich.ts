/**
 * Stage 2: Enrich candidates with full article text.
 *
 * Two paths: Firecrawl (preferred) → fetch + readability fallback.
 * Failed enrichments are dropped with a log warning.
 */

import type { Candidate } from "./discover.ts";

export type EnrichedArticle = Candidate & {
  fullText: string;
  enrichedAt: Date;
};

export async function enrich(candidates: Candidate[]): Promise<EnrichedArticle[]> {
  const out: EnrichedArticle[] = [];
  for (const c of candidates) {
    const fullText = await enrichOne(c.url);
    if (!fullText) {
      // TODO: log dropped URL
      continue;
    }
    out.push({ ...c, fullText, enrichedAt: new Date() });
  }
  return out;
}

async function enrichOne(_url: string): Promise<string | null> {
  // AI builder:
  //   1. Try Firecrawl (@mendable/firecrawl-js) if FIRECRAWL_API_KEY set
  //   2. Fall back to fetch + a readability extractor
  //   Return null on failure (do not throw).
  throw new Error("AI builder: implement enrichment");
}
