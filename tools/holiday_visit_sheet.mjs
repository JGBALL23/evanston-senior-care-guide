#!/usr/bin/env node
// One-page printable of the guide "You noticed changes in your parent during
// a holiday visit. What should you do next?"
// (/guides/noticed-changes-in-parent-holiday-visit/).
//
// Why (project PJ15, step 3, 12 Dec 2026): grown children visit between
// 20 December and early January and see changes all at once. A sheet they
// can print, fill in during the visit and take to the doctor, and that an
// office or a congregation can hand to the families it sees in January,
// travels where a link does not. Every sentence and number here is one the
// guide already prints; each quotation was re-read on its source page on
// CHECKED. The sheet adds no office, number or advice the guide does not have.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by
// Chromium (as tools/who_to_call_sheet.mjs). No form, no script, no tracking
// pixel. Its link to the guide carries the ref tag REF; the tour line is the
// tour checklist's own sentence, tagged with REF (15 Dec 2026, ACQ-1085).
//
// Usage: node tools/holiday_visit_sheet.mjs [--html out.html]
// Writes _dist/downloads/holiday-visit-first-steps.pdf.
// Test:  python3 tools/test_holiday_visit_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "holiday-visit-first-steps.pdf");
export const CHECKED = "12 December 2026";
export const REF = "sheet-hol";
const SITE = "https://evanstonseniorcareguide.com";
export const GUIDE_URL = `${SITE}/guides/noticed-changes-in-parent-holiday-visit/?ref=${REF}`;
// 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries
// this sheet's own tag, so a tour request that starts from the printed sheet is
// counted under REF instead of "direct". Same form address otherwise.
export const TOUR_URI = `${SITE}/?ref=${REF}&tour=form#plan-visit`;
// The tour checklist's own line (tools/tour_line_checklist_pdf.py), word for word.
export const TOUR_LINE = "Want a tour of Westminster Place, where the author works? Ask online.";

export const SRC = [
  ["Medicare.gov, Yearly “Wellness” visits", "https://www.medicare.gov/coverage/yearly-wellness-visits"],
  ["Medicare.gov, Cognitive assessment & care plan services", "https://www.medicare.gov/coverage/cognitive-assessment-care-plan-services"],
  ["Illinois Department on Aging, Senior HelpLine", "https://ilaging.illinois.gov/resources/helpline-main.html"],
  ["Illinois Department on Aging, Adult Protective Services", "https://ilaging.illinois.gov/programs/adult-protective-services-aps-.html"],
];

// The quotations on the sheet, each exactly as the guide prints it
// (the test checks each one against the built guide page).
export const QUOTES = [
  "Perform a cognitive assessment to look for signs of dementia, including Alzheimer’s disease.",
  "If you have specific concerns about your health, you should schedule a separate appointment to discuss those",
  "When you have an assessment, you can bring someone with you (like a spouse, friend, or caregiver) to help listen to information and answer questions.",
  "evaluate your needs and answer your questions",
  "To get information about services in another state, please visit the Eldercare Locator for helpful resources and contacts.",
];
// The numbers on the sheet; the test checks each one is on the guide page.
export const NUMBERS = ["1-800-252-8966", "1-866-800-1409", "711"];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const q = (s) => `&ldquo;${esc(s)}&rdquo;`;
const lines = (n) => `<div class="lines">${"<i></i>".repeat(n)}</div>`;

export function html() {
  const sources = SRC.map(([t, u], i) => `<li><sup>${i + 1}</sup> <a href="${u}">${esc(t)}</a></li>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>Noticed Changes in a Parent Over the Holidays? First Steps</title>
<style>
@page { size: Letter; margin: 0.42in 0.55in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 9.6pt; line-height: 1.26; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 17pt; line-height: 1.15; margin: 0 0 3pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 4pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 9.5pt; letter-spacing: .06em; color: #8a5a12; margin: 7pt 0 3pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
p { margin: 0 0 3pt; }
sup { font-size: 6.5pt; color: #6b7780; margin-left: 1pt; }
.box { margin: 2pt 0 4pt; }
.box b { font-weight: 600; }
.lines i { display: block; height: 15pt; border-bottom: 1px solid #cfc8b8; }
.num { font-size: 12.5pt; font-weight: 600; color: #12324a; white-space: nowrap; }
.tick { display: inline-block; width: 8pt; height: 8pt; border: 1px solid #12324a; margin-right: 4pt; vertical-align: -1pt; }
.foot { margin-top: 8pt; border-top: 2px solid #12324a; padding-top: 6pt; display: flex; gap: 16pt; font-size: 8pt; color: #44525c; }
.foot .l { flex: 1.1; } .foot .r { flex: 1; }
.foot ol { list-style: none; padding: 0; margin: 2pt 0 0; }
.foot li { display: block; margin: 0; }
.site { color: #12324a; font-size: 9pt; font-weight: 600; }
.tour { text-decoration: underline; text-underline-offset: 2px; }
</style></head><body>
<h1>Noticed changes in your parent over the holidays? First steps</h1>
<p class="lead">A first week for Illinois families, from this site&rsquo;s guide of the same name. Not a diagnosis: only a clinician can say what is behind a change. Quotations re-read on their sources on ${CHECKED}.</p>

<h2>1. WRITE DOWN WHAT YOU SAW, AND WHEN</h2>
<div class="box"><b>The things your parent found hard</b>${lines(3)}</div>
<div class="box"><b>What was different from your last visit</b>${lines(3)}</div>
<div class="box"><b>Anything that worried you about safety</b>${lines(3)}</div>
<p>Keep it factual and short. It gives the doctor something concrete to work from, and lets brothers and sisters who were not there see the same picture.</p>

<h2>2. BOOK THE DOCTOR</h2>
<p><span class="tick"></span>Medicare Part B covers a yearly &ldquo;Wellness&rdquo; visit once every 12 months if your parent is eligible (a first Wellness visit can&rsquo;t take place within 12 months of Part B enrollment or the &ldquo;Welcome to Medicare&rdquo; preventive visit); in it the provider will ${q(QUOTES[0])}<sup>1</sup></p>
<p><span class="tick"></span>What you noticed is a specific concern. Medicare.gov: ${q(QUOTES[1])}.<sup>1</sup> Ask for a separate appointment to discuss it.</p>
<p><span class="tick"></span>Go with your parent and bring these notes: ${q(QUOTES[2])}<sup>2</sup></p>
<p>Costs are on the Medicare.gov pages; a parent in a Medicare Advantage plan should ask the plan.</p>

<h2>3. MAKE ONE CALL: ILLINOIS SENIOR HELPLINE</h2>
<p><span class="num">1-800-252-8966</span> &nbsp;Monday to Friday, 8:30 a.m. to 5:00 p.m.; 711 for Illinois Relay. Staff can ${q(QUOTES[3])} and connect you with local care coordination services.<sup>3</sup></p>
<p>Have ready: your parent&rsquo;s name, age and address; the services they already receive; daytime telephone numbers.<sup>3</sup></p>
<p>The HelpLine and these programs are for people who live in Illinois. For a parent in another state, the HelpLine page says: ${q(QUOTES[4])}<sup>3</sup></p>

<h2>4. IF YOU ARE WORRIED ABOUT SAFETY</h2>
<p><span class="num">1-866-800-1409</span> &nbsp;Adult Protective Services Hotline, statewide, 24 hours: abuse, neglect, exploitation or self-neglect of an adult 60 or older living in the community in Illinois; 711 for Illinois Relay.<sup>4</sup> For a parent in a nursing home, the guide to reporting elder abuse on this site covers the other hotline.</p>

<div class="foot">
  <div class="l"><div>Sources (quotations re-read ${CHECKED}):</div><ol>${sources}</ol></div>
  <div class="r"><a class="site" href="${GUIDE_URL}">evanstonseniorcareguide.com</a><br>
  Free, sourced guides on senior care. The full guide, &ldquo;You noticed changes in your parent during a holiday visit,&rdquo; covers costs, staying at home and what comes next.<br><br>
  Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Not a Westminster Place publication. It ranks no community. Educational only, not legal or medical advice.<br>
  <a class="tour" href="${TOUR_URI}">${esc(TOUR_LINE)}</a></div>
</div>
</body></html>`;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const doc = html();
  const i = process.argv.indexOf("--html");
  if (i > 0) writeFileSync(process.argv[i + 1], doc);
  mkdirSync(dirname(OUT), { recursive: true });
  const { chromium } = createRequire(import.meta.url)("playwright");
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent(doc, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  const ok = await page.evaluate(() => ["600 12px Fraunces", "400 12px Inter", "600 12px Inter"].every((f) => document.fonts.check(f)));
  const loaded = await page.evaluate(() => [...document.fonts].filter((f) => f.status === "loaded").length);
  if (!ok || loaded < 3) { await browser.close(); console.error("web fonts did not load; not writing the PDF"); process.exit(1); }
  await page.pdf({ path: OUT, format: "Letter", printBackground: true, preferCSSPageSize: true, tagged: true });
  await browser.close();
  console.log("wrote " + OUT);
}
