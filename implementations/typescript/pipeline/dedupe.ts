/**
 * Stage 4: Dedupe and persist.
 *
 * URL canonicalization + state check vs. Supabase. Returns only NEW articles.
 */

import type { CategorizedArticle } from "./categorize.ts";

export async function dedupeAndStore(
  articles: CategorizedArticle[],
): Promise<CategorizedArticle[]> {
  const newArticles: CategorizedArticle[] = [];
  for (const a of articles) {
    const canonical = canonicalizeUrl(a.url);
    if (await alreadySeen(canonical)) continue;
    await persist(a, canonical);
    newArticles.push(a);
  }
  return newArticles;
}

export function canonicalizeUrl(url: string): string {
  const u = new URL(url);
  u.hash = "";
  if (u.hostname.startsWith("www.")) u.hostname = u.hostname.slice(4);
  u.hostname = u.hostname.toLowerCase();
  u.protocol = u.protocol.toLowerCase();

  const dropParams = new Set([
    "utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content",
    "fbclid", "gclid", "ref", "ref_src",
  ]);
  for (const key of [...u.searchParams.keys()]) {
    if (dropParams.has(key)) u.searchParams.delete(key);
  }

  // Strip trailing slash from pathname (but keep root "/")
  if (u.pathname.length > 1 && u.pathname.endsWith("/")) {
    u.pathname = u.pathname.slice(0, -1);
  }

  return u.toString();
}

async function alreadySeen(_canonicalUrl: string): Promise<boolean> {
  // AI builder: query supabase articles table for url_canonical.
  // Cache results within a single run.
  throw new Error("AI builder: implement state check");
}

async function persist(_article: CategorizedArticle, _canonicalUrl: string): Promise<void> {
  // AI builder: insert into articles + junction tables. Create theme/entity
  // rows on first encounter. Handle the relational write transactionally.
  throw new Error("AI builder: implement persistence");
}
