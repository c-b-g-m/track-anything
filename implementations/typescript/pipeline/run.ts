/**
 * Pipeline orchestrator.
 *
 * Usage:
 *   DRY_RUN=1 npm run pipeline    fetch + categorize, no writes/sends
 *   npm run pipeline               full run
 */

import { readFileSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { config as loadDotenv } from "dotenv";
import { parse as parseYaml } from "yaml";

import { discover } from "./discover.ts";
import { enrich } from "./enrich.ts";
import { categorize } from "./categorize.ts";
import { dedupeAndStore } from "./dedupe.ts";

const here = dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = resolve(here, "..", "..", "..");
const SHARED_DIR = resolve(REPO_ROOT, "shared");

loadDotenv({ path: resolve(REPO_ROOT, ".env.local") });

async function main(): Promise<number> {
  const dryRun = process.env.DRY_RUN === "1";
  if (dryRun) console.log("DRY_RUN mode — no writes or sends will occur");

  const sourcesConfig = loadYaml("sources.yaml");
  const themesConfig = loadYaml("themes.yaml");
  const outputConfig = loadYaml("output.yaml");

  console.log("Stage 1: discover");
  let candidates = await discover(sourcesConfig);
  console.log(`  ${candidates.length} candidates`);

  // Hard cap before downstream stages — protects against a misconfigured
  // source flooding the pipeline with thousands of items and triggering
  // an unbounded number of Firecrawl + LLM calls.
  const maxArticles = Number(process.env.MAX_ARTICLES_PER_RUN ?? "25");
  if (candidates.length > maxArticles) {
    console.log(`  capping at MAX_ARTICLES_PER_RUN=${maxArticles}`);
    candidates = candidates.slice(0, maxArticles);
  }

  console.log("Stage 2: enrich");
  const enriched = await enrich(candidates);
  console.log(`  ${enriched.length} enriched`);

  console.log("Stage 3: categorize");
  const categorized = await categorize(enriched, themesConfig);
  console.log(`  ${categorized.length} categorized`);

  if (dryRun) {
    console.log("Stage 4 + 5 skipped (dry run). Sample output:");
    for (const a of categorized.slice(0, 5)) {
      console.log(`  [${a.relevanceScore.toFixed(2)}] ${a.title} — themes=${a.themes.join(",")}`);
    }
    return 0;
  }

  console.log("Stage 4: dedupe + store");
  const newArticles = await dedupeAndStore(categorized);
  console.log(`  ${newArticles.length} new articles persisted`);

  console.log("Stage 5: output");
  if (outputConfig?.outputs?.email?.enabled) {
    const { sendDigest } = await import("../outputs/email/send.ts");
    await sendDigest(newArticles, outputConfig.outputs.email);
  }
  // Dashboard reads from Supabase live; no explicit step here.

  console.log("Done.");
  return 0;
}

function loadYaml(filename: string): any {
  const path = resolve(SHARED_DIR, filename);
  try {
    const text = readFileSync(path, "utf8");
    return parseYaml(text);
  } catch (e: any) {
    if (e?.code === "ENOENT") {
      throw new Error(
        `Missing config: ${path}. Did you copy ${filename.replace(".yaml", ".example.yaml")} to ${filename}?`,
      );
    }
    throw e;
  }
}

main().then(
  (code) => process.exit(code),
  (err) => {
    console.error(err);
    process.exit(1);
  },
);
