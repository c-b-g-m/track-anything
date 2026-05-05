/**
 * Stage 4: Dedupe and persist.
 *
 * URL canonicalization + state check vs. Supabase. Returns only NEW articles.
 */

import type { CategorizedArticle } from "./categorize.ts";

const ALLOWED_PROTOCOLS = new Set(["http:", "https:"]);

export async function dedupeAndStore(
  articles: CategorizedArticle[],
): Promise<CategorizedArticle[]> {
  const newArticles: CategorizedArticle[] = [];
  for (const a of articles) {
    const canonical = canonicalizeUrl(a.url);
    if (canonical === null) {
      console.warn(`dropping article with non-http(s) URL: ${a.url}`);
      continue;
    }
    if (await alreadySeen(canonical)) continue;
    await persist(a, canonical);
    newArticles.push(a);
  }
  return newArticles;
}

/**
 * Returns null if the URL uses a non-http(s) protocol (e.g., javascript:,
 * data:, file:). A malicious feed item with such a URL must not reach
 * persistence or the digest renderer, where it could surface as an
 * <a href> in an email or dashboard.
 */
export function canonicalizeUrl(url: string): string | null {
  let u: URL;
  try {
    u = new URL(url);
  } catch {
    return null;
  }
  if (!ALLOWED_PROTOCOLS.has(u.protocol.toLowerCase())) return null;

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
