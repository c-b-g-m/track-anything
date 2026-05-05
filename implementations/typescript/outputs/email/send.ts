/**
 * Send the email digest via the configured provider.
 *
 * Provider auto-detected from env:
 *   RESEND_API_KEY        -> Resend
 *   POSTMARK_SERVER_TOKEN -> Postmark
 *   SES_ACCESS_KEY_ID     -> Amazon SES
 *
 * Usage:
 *   npm run send:test     send a synthetic test email
 */

import type { CategorizedArticle } from "../../pipeline/categorize.ts";
import { renderDigest } from "./render.tsx";

export async function sendDigest(
  articles: CategorizedArticle[],
  emailConfig: any,
): Promise<void> {
  if (articles.length === 0) return;

  const { subject, html } = await renderDigest(articles, emailConfig);
  const sender = process.env.EMAIL_FROM!;
  const recipients: string[] = emailConfig.recipients;

  if (process.env.RESEND_API_KEY) {
    await sendViaResend(sender, recipients, subject, html);
  } else if (process.env.POSTMARK_SERVER_TOKEN) {
    await sendViaPostmark(sender, recipients, subject, html);
  } else if (process.env.SES_ACCESS_KEY_ID) {
    await sendViaSes(sender, recipients, subject, html);
  } else {
    throw new Error(
      "No email provider configured. Set one of: " +
        "RESEND_API_KEY, POSTMARK_SERVER_TOKEN, SES_ACCESS_KEY_ID",
    );
  }
}

async function sendViaResend(
  _sender: string, _recipients: string[], _subject: string, _html: string,
): Promise<void> {
  // AI builder: import { Resend } from "resend"; new Resend(process.env.RESEND_API_KEY!);
  throw new Error("AI builder: implement Resend send");
}

async function sendViaPostmark(
  _sender: string, _recipients: string[], _subject: string, _html: string,
): Promise<void> {
  throw new Error("AI builder: implement Postmark send");
}

async function sendViaSes(
  _sender: string, _recipients: string[], _subject: string, _html: string,
): Promise<void> {
  throw new Error("AI builder: implement SES send");
}

async function testSend(): Promise<void> {
  // AI builder: synthesize a tiny CategorizedArticle[] sample, render, and send.
  throw new Error("AI builder: implement test send");
}

if (process.argv.includes("--test")) {
  testSend().catch((err) => {
    console.error(err);
    process.exit(1);
  });
}
