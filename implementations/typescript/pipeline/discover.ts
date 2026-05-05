/**
 * Stage 1: Discover candidate articles.
 *
 * Reads shared/sources.yaml and returns Candidate[]. See discover.py
 * for the same contract on the Python side.
 */

export type Candidate = {
  url: string;
  title: string;
  source: string;        // "rss:<feed_url>" | "brave:<query>" | "llm:<prompt>"
  rawSnippet: string;
  fetchedAt: Date;
  publishedAt?: Date;
};

export async function discover(sourcesConfig: any): Promise<Candidate[]> {
  const candidates: Candidate[] = [];

  // TODO: candidates.push(...await discoverRss(sourcesConfig.rss_feeds ?? []));
  // TODO: candidates.push(...await discoverBrave(sourcesConfig.search_queries ?? []));
  // TODO: if (sourcesConfig.llm_fallback?.enabled) {
  //         candidates.push(...await discoverLlmFallback(sourcesConfig.llm_fallback));
  //       }

  return dedupeByUrl(candidates);
}

async function discoverRss(_feeds: any[]): Promise<Candidate[]> {
  // AI builder: use rss-parser. Apply keyword filter if present per feed.
  // Drop entries older than max_article_age_days.
  throw new Error("AI builder: implement RSS discovery");
}

async function discoverBrave(_queries: any[]): Promise<Candidate[]> {
  // AI builder: hit Brave Search API. Use BRAVE_SEARCH_API_KEY from env.
  // Return [] (with a warn log) if key missing.
  throw new Error("AI builder: implement Brave search");
}

async function discoverLlmFallback(_config: any): Promise<Candidate[]> {
  // AI builder: use the chosen LLM provider's web-search tool. Slow + expensive.
  throw new Error("AI builder: implement LLM fallback discovery");
}

function dedupeByUrl(candidates: Candidate[]): Candidate[] {
  const seen = new Set<string>();
  const out: Candidate[] = [];
  for (const c of candidates) {
    if (seen.has(c.url)) continue;
    seen.add(c.url);
    out.push(c);
  }
  return out;
}
