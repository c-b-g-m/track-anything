/**
 * Stage 3: Categorize each enriched article via the configured LLM.
 *
 * Single LLM call per article. Uses structured output (Anthropic tool use
 * or OpenAI JSON mode). Reads rubric from shared/themes.yaml.
 */

import type { EnrichedArticle } from "./enrich.ts";

export type CategorizedArticle = {
  url: string;
  title: string;
  source: string;
  fullText: string;
  summary: string;
  themes: string[];
  entities: string[];
  relevanceScore: number;
  rejectionReason: string | null;
};

export async function categorize(
  articles: EnrichedArticle[],
  themesConfig: any,
): Promise<CategorizedArticle[]> {
  const out: CategorizedArticle[] = [];
  for (const a of articles) {
    const result = await categorizeOne(a, themesConfig);
    if (result) out.push(result);
  }
  return out;
}

async function categorizeOne(
  _article: EnrichedArticle,
  _themesConfig: any,
): Promise<CategorizedArticle | null> {
  // AI builder:
  //   - Use the LLM provider chosen during BUILDER-PROTOCOL interview
  //   - Structured output (Anthropic tool use OR OpenAI JSON mode) — non-negotiable
  //   - Apply relevance threshold; below it, set rejectionReason but still return
  //     the article (so stage 4 can persist it for tuning)
  //   - watch_list entities should always be tagged
  throw new Error("AI builder: implement categorization");
}
