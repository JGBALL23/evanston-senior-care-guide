#!/usr/bin/env node
// One-page printable of the guide "Can an Illinois assisted living make your
// parent move out, and how much notice must it give?"
// (/guides/illinois-assisted-living-involuntary-move-out/).
//
// Why (strategy lab, 14 Dec 2026; project PJ08, something referrers can hand
// out): a family holding a move-out notice has ten days to ask for a hearing
// and, appeal or not, will soon look for another place. A read of 14 Dec 2026
// found no Illinois one-page family handout on assisted living move-out
// notices: the City of Evanston's ombudsman page, Illinois Legal Aid Online
// (nursing homes only) and the national fact sheets cover other settings;
// only IDPH's own form and the rules state the 30-day notice, the 10-day
// hearing request and the right to stay together. An ombudsman volunteer, a
// care manager or an elder-law office can hand this sheet to such a family.
// Every sentence of rule here is one the guide already prints, word for word
// (the test checks each against the built guide page), and every telephone
// number is one the guide prints. The sheet adds no rule, office, number or
// advice the guide does not have. The guide itself is not changed here.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by
// Chromium (as tools/rate_letter_sheet.mjs). No form, no script, no tracking
// pixel. Its link to the guide carries the ref tag REF; the tour line is the
// tour checklist's own sentence, untagged, as on the other sheets.
//
// Usage: node tools/move_out_notice_sheet.mjs [--html out.html]
// Writes _dist/downloads/assisted-living-move-out-notice-checklist.pdf.
// Test:  python3 tools/test_move_out_notice_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "assisted-living-move-out-notice-checklist.pdf");
export const REVIEWED = "13 December 2026";
export const REF = "sheet-moveout";
const SITE = "https://evanstonseniorcareguide.com";
export const GUIDE_URL = `${SITE}/guides/illinois-assisted-living-involuntary-move-out/?ref=${REF}`;
export const TOUR_URI = `${SITE}/?tour=form#plan-visit`;
// The tour checklist's own line (tools/tour_line_checklist_pdf.py), word for word.
export const TOUR_LINE = "Want a tour of Westminster Place, where the author works? Ask online.";

// The guide's own citations that the sheet relies on.
export const SRC = [
  ["IDPH, Involuntary Termination of Residency form with Hearing Request", "https://dph.illinois.gov/content/dam/soi/en/web/idph/files/forms/itrformwithhearingrequestrevised20200221.pdf"],
  ["210 ILCS 9/80, involuntary termination of residency", "https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K80.html"],
  ["Illinois Department on Aging, Long-Term Care Ombudsman Program", "https://ilaging.illinois.gov/programs/ltcombudsman.html"],
  ["City of Evanston, Ombudsman Unit", "https://www.cityofevanston.org/departments/health_human_services/ombudsman_unit/index.php"],
];

// Sentences of rule, each word for word as the guide prints it
// (the test checks each one against the built guide page).
export const RULES = [
  "A 30-day prior written notice must be provided to the resident, resident’s representative, or both, and to the long-term care ombudsman.",
  "In an emergency, the 30-day period of the written notice can be waived; the Act defines an emergency as imminent danger of death or serious physical harm to a resident.",
  "for not paying contracted charges, after the resident and their representative have had at least 30 days’ written notice of the delinquency and at least 15 days to cure it",
  "Please submit completed forms within 10 DAYS after receiving the Involuntary Termination of Residency form from the facility.",
  "The form gives no separate deadline for an appeal by phone, so ask for the hearing within those 10 days either way.",
  "The resident has the right to continue to reside in the establishment until a decision is rendered.",
  "During that time the establishment may not end or reduce a service, without the consent of the resident or their representative, to make it harder or impossible for the resident to stay.",
  "ask the establishment to point to the specific reason it wrote on your parent's notice",
  "The establishment must try to resolve the problem with the resident or their representative and record that it tried, except in an emergency.",
  "If an establishment withdraws a notice of involuntary termination, the resident has the right to keep living there.",
  "It must also offer help with the move, including information on other places to live, and the resident chooses among the available places except when an emergency makes that impossible.",
];
// Telephone numbers, each as the guide prints it.
export const PHONES = ["217-782-2448", "1-800-252-8966", "847-448-8696"];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const r = (i) => esc(RULES[i]);
const lines = (n) => `<div class="lines">${"<i></i>".repeat(n)}</div>`;
const field = (label) => `<div class="field"><span>${label}</span><i></i></div>`;

export function html() {
  const sources = SRC.map(([t, u], i) => `<li><sup>${i + 1}</sup> <a href="${u}">${esc(t)}</a></li>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>A Move-Out Notice From Assisted Living: An Illinois Checklist</title>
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
<h1>A move-out notice from your parent&rsquo;s assisted living: an Illinois checklist</h1>
<p class="lead">For families of a resident of an assisted living or shared housing establishment licensed by the Illinois Department of Public Health (IDPH). From this site&rsquo;s guide on move-out notices, last reviewed ${REVIEWED}. Plain-language explanation, not legal advice.</p>

<h2>1. WRITE DOWN WHAT THE NOTICE SAYS</h2>
<div class="grid">
${field("Date the termination form arrived")}${field("Move-out date it gives")}
${field("Reason it gives")}${field("10 days after it arrived")}
</div>

<h2>2. CHECK THE NOTICE</h2>
<p><span class="tick"></span>IDPH&rsquo;s form: &ldquo;${r(0)}&rdquo;<sup>1</sup> ${r(1)}<sup>2</sup></p>
<p><span class="tick"></span>Unpaid charges are one of several reasons the Act allows (the guide lists the others), and only ${r(2)}.<sup>2</sup> Also ${r(7)}.</p>

<h2>3. ASK FOR A HEARING WITHIN 10 DAYS</h2>
<p><span class="tick"></span>Call IDPH&rsquo;s Division of Assisted Living at 217-782-2448 or send IDPH the signed Appeal Hearing Request form: &ldquo;${r(3)}&rdquo;<sup>1</sup> ${r(4)}</p>
<p><span class="tick"></span>&ldquo;${r(5)}&rdquo;<sup>1</sup> ${r(6)}<sup>2</sup></p>

<h2>4. GET HELP, AND KEEP NOTES</h2>
<p><span class="tick"></span>Long-Term Care Ombudsman Program: the Department on Aging&rsquo;s Senior HelpLine, 1-800-252-8966 (711 TRS).<sup>3</sup> In Evanston, the City&rsquo;s Ombudsman Hotline, 847-448-8696;<sup>4</sup> its page does not say whether it covers assisted living, so ask when you call. The Senior HelpLine reaches the State&rsquo;s program either way.</p>
<div class="box" style="margin-top:3pt"><b>Notes: whom you called, when, and what they said</b>${lines(3)}</div>

<h2>5. BEFORE ANY MOVE</h2>
<p><span class="tick"></span>${r(8)} ${r(10)}<sup>2</sup></p>
<p><span class="tick"></span>${r(9)}<sup>2</sup></p>

<div class="foot">
  <div class="l"><div>Sources (cited by the guide, last reviewed ${REVIEWED}):</div><ol>${sources}</ol></div>
  <div class="r"><a class="site" href="${GUIDE_URL}">evanstonseniorcareguide.com</a><br>
  Free, sourced guides on senior care. The full guide, &ldquo;Can an Illinois assisted living make your parent move out?&rdquo;, covers the reasons the Act allows, hospital stays and the 2026 changes.<br><br>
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
