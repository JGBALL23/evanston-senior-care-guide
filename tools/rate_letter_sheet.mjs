#!/usr/bin/env node
// One-page printable of the guide "Your parent's assisted living raised the
// rate after a reassessment: what Illinois requires"
// (/guides/illinois-assisted-living-rate-increase/).
//
// Why (project PJ17, January rate letters; strategy lab lens "assets",
// 14 Dec 2026): a community must give at least 30 days' written notice of a
// fee change, so the letters for increases from 1 January are already in
// families' hands, and they are read at the kitchen table over the holiday
// visit. A family that pays for assisted living has already chosen this kind
// of care and is near; a yearly increase is when it compares. A sheet that an
// ombudsman volunteer, a care manager or an elder-law office can hand to such
// a family travels where a link does not. Every sentence here that states a
// rule is one the guide already prints (the test checks each one against the
// built guide page); the sheet adds no rule, office, number or advice the
// guide does not have. The guide itself is not changed here: its next change
// waits for PJ17 step 2 (after 5 January 2027, 28 days after its last
// correction), so this sheet is reached by its own link.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by
// Chromium (as tools/holiday_visit_sheet.mjs). No form, no script, no
// tracking pixel. Its link to the guide carries the ref tag REF; the tour
// line is the tour checklist's own sentence, tagged with REF (15 Dec 2026, ACQ-1085).
//
// Usage: node tools/rate_letter_sheet.mjs [--html out.html]
// Writes _dist/downloads/assisted-living-rate-letter-checklist.pdf.
// Test:  python3 tools/test_rate_letter_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "assisted-living-rate-letter-checklist.pdf");
export const REVIEWED = "1 December 2026";
export const REF = "sheet-rate";
const SITE = "https://evanstonseniorcareguide.com";
export const GUIDE_URL = `${SITE}/guides/illinois-assisted-living-rate-increase/?ref=${REF}`;
// 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries
// this sheet's own tag, so a tour request that starts from the printed sheet is
// counted under REF instead of "direct". Same form address otherwise.
export const TOUR_URI = `${SITE}/?ref=${REF}&tour=form#plan-visit`;
// The tour checklist's own line (tools/tour_line_checklist_pdf.py), word for word.
export const TOUR_LINE = "Want a tour of Westminster Place, where the author works? Ask online.";

// The guide's own citations that the sheet relies on.
export const SRC = [
  ["77 Ill. Adm. Code 295.2030, establishment contracts", "https://ftp.ilga.gov/JCAR/AdminCode/077/077002950B20300R.html"],
  ["210 ILCS 9/90, contents of the service delivery contract", "https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K90.html"],
  ["210 ILCS 9/15, assessment and service plan", "https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K15.html"],
];

// Sentences of rule, each word for word as the guide prints it
// (the test checks each one against the built guide page).
export const RULES = [
  "the contract must include the community’s responsibility to give at least 30 days’ written notice before the effective date of any change in a fee or charge",
  "the community does not have to give 30 days’ written notice of an increase to a resident whose service needs change, as documented in the resident’s service plan",
  "every increase, including a general rise in the base rate, needs 30 days’ written notice",
  "Ask the community in writing which part of the new charge comes from the change in the service plan, and when it gave written notice of the rest.",
  "Is the new charge the amount the fee schedule gives for the new level or service?",
  "If you disagree with what it says your parent needs, say so in writing and ask for it to be reviewed.",
  "Start with the community’s own complaint process named in the contract.",
  "the contract must also give notice of the Department on Aging’s Senior Helpline and the Long-Term Care Ombudsman Program for help with complaints",
  "The rule does not say whether a general rise or an unrelated new fee that arrives at the same time as a documented change in needs is also exempt.",
  "Ask for the fee schedule for every care level, how often residents are reassessed, and how much the base rate rose in each of the last few years.",
];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const r = (i) => esc(RULES[i]);
const lines = (n) => `<div class="lines">${"<i></i>".repeat(n)}</div>`;
const field = (label) => `<div class="field"><span>${label}</span><i></i></div>`;

export function html() {
  const sources = SRC.map(([t, u], i) => `<li><sup>${i + 1}</sup> <a href="${u}">${esc(t)}</a></li>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>A Rate Increase Letter From Assisted Living: An Illinois Checklist</title>
<style>
@page { size: Letter; margin: 0.42in 0.55in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 9.6pt; line-height: 1.27; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 17pt; line-height: 1.15; margin: 0 0 3pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 4pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 9.5pt; letter-spacing: .06em; color: #8a5a12; margin: 8pt 0 3pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
p { margin: 0 0 3pt; }
sup { font-size: 6.5pt; color: #6b7780; margin-left: 1pt; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 2pt 16pt; margin: 2pt 0 4pt; }
.field { display: flex; align-items: flex-end; gap: 4pt; height: 17pt; }
.field span { white-space: nowrap; font-weight: 600; }
.field i { flex: 1; border-bottom: 1px solid #cfc8b8; height: 12pt; }
.lines i { display: block; height: 15pt; border-bottom: 1px solid #cfc8b8; }
.tick { display: inline-block; width: 8pt; height: 8pt; border: 1px solid #12324a; margin-right: 4pt; vertical-align: -1pt; }
.foot { margin-top: 9pt; border-top: 2px solid #12324a; padding-top: 6pt; display: flex; gap: 16pt; font-size: 8pt; color: #44525c; }
.foot .l { flex: 1.1; } .foot .r { flex: 1; }
.foot ol { list-style: none; padding: 0; margin: 2pt 0 0; }
.foot li { display: block; margin: 0; }
.site { color: #12324a; font-size: 9pt; font-weight: 600; }
.tour { text-decoration: underline; text-underline-offset: 2px; }
</style></head><body>
<h1>A rate increase letter from your parent&rsquo;s assisted living: an Illinois checklist</h1>
<p class="lead">For families of a resident of an assisted living or shared housing establishment licensed by the Illinois Department of Public Health. From this site&rsquo;s guide on rate increases, last reviewed ${REVIEWED}. Plain-language explanation, not legal advice.</p>

<h2>1. WRITE DOWN WHAT THE LETTER SAYS</h2>
<div class="grid">
${field("Date the letter arrived")}${field("Date the change takes effect")}
${field("Charge now")}${field("New charge")}
${field("Which charge (base rate, care level, a fee)")}${field("Reason the letter gives")}
</div>

<h2>2. CHECK THE NOTICE</h2>
<p><span class="tick"></span>IDPH&rsquo;s rule for these contracts says ${r(0)}.<sup>1</sup></p>
<p><span class="tick"></span>One exception: ${r(1)}.<sup>1</sup> If your parent&rsquo;s service needs have not changed, as documented in the service plan, ${r(2)}. ${r(8)}<sup>1</sup></p>
<p><span class="tick"></span>${r(3)}</p>

<h2>3. CHECK THE PRICE AND THE PAPERS</h2>
<p><span class="tick"></span>Ask for the papers: your parent, or you if you are their representative, can request a copy of the most recent assessment and the updated service plan, and can also ask for any supplemental assessment the community made.<sup>3</sup> The contract with its fee schedule was to be given to your parent or their representative.<sup>1</sup></p>
<p><span class="tick"></span>${r(4)}</p>
<p><span class="tick"></span>${r(5)}</p>

<h2>4. IF IT DOES NOT ADD UP</h2>
<p><span class="tick"></span>${r(6)} IDPH&rsquo;s rule says ${r(7)}.<sup>1</sup></p>
<div class="box" style="margin-top:3pt"><b>Notes: whom you asked, when, and what they said</b>${lines(3)}</div>

<h2>5. IF THE INCREASE MAKES YOU COMPARE</h2>
<p><span class="tick"></span>${r(9)}</p>

<div class="foot">
  <div class="l"><div>Sources (cited by the guide, last reviewed ${REVIEWED}):</div><ol>${sources}</ol></div>
  <div class="r"><a class="site" href="${GUIDE_URL}">evanstonseniorcareguide.com</a><br>
  Free, sourced guides on senior care. The full guide, &ldquo;Your parent&rsquo;s assisted living raised the rate after a reassessment,&rdquo; covers how the care level is set and what the contract has to show.<br><br>
  Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Not a Westminster Place publication. It ranks no community. Educational only, not legal advice.<br>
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
