/**
 * React Email digest renderer.
 *
 * Renders a digest of new articles. AI builder fills in the layout
 * using @react-email/components (Html, Body, Container, Section,
 * Heading, Text, Link, Hr).
 */

import * as React from "react";
import type { CategorizedArticle } from "../../pipeline/categorize.ts";

export type DigestProps = {
  articles: CategorizedArticle[];
  config: any;
  date: string;
};

export function Digest({ articles, config, date }: DigestProps) {
  // AI builder: replace this with a real React Email layout. Use:
  //   - Html, Head, Preview, Body, Container from @react-email/components
  //   - Iterate articles; cap at config.max_items
  //   - Group by theme if config.template === "digest", flat otherwise
  return (
    <html>
      <body>
        <h1>Track Anything — {date}</h1>
        <p>{articles.length} new items.</p>
        {/* TODO: AI builder — render the article list */}
      </body>
    </html>
  );
}

export async function renderDigest(
  articles: CategorizedArticle[],
  config: any,
): Promise<{ subject: string; html: string }> {
  // AI builder:
  //   import { render } from "@react-email/render";
  //   const html = await render(<Digest ... />);
  //   const subject = config.subject_template.replace("{date}", date)
  //   return { subject, html };
  throw new Error("AI builder: implement digest renderer");
}
