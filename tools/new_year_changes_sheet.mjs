#!/usr/bin/env node
// One-page printable of the guide "What changes on 1 January 2027 for a
// family caring for an older parent in Illinois?"
// (/guides/new-year-changes-older-parents-illinois/).
//
// Why (ESCG worker ACQ-2032, 30 Dec 2026): a program that trains the people
// who talk with nursing home residents and their families said yes to short
// notes. A page its trainers can attach or hand on travels where a link does
// not. It takes the changes that bear on a resident and the family: Medicare's
// hospital and skilled nursing amounts, Illinois Medicaid's retroactive
// coverage and the allowances for a spouse at home, Supportive Living. Every
// figure and quotation here is one the guide already prints, and each was
// re-read on its official source on CHECKED. The sheet names no community and
// adds no office, number or advice the guide does not have.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by
// Chromium (as tools/holiday_visit_sheet.mjs). No form, no script, no tracking
// pixel. Its link to the guide carries the ref tag REF; it is the sheet's only
// link to the site. The guide does not offer the sheet, so the sheet names
// /for-organizations/, which does (ORGS_LINE).
//
// Usage: node tools/new_year_changes_sheet.mjs [--html out.html]
// Writes _dist/downloads/what-changes-1-january-2027-illinois.pdf.
// Test:  python3 tools/test_new_year_changes_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { goodThrough, ORGS_LINE } from "./sheet_dates.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const FILE = "what-changes-1-january-2027-illinois.pdf";
export const OUT = join(ROOT, "_dist", "downloads", FILE);
export const CHECKED = "30 December 2026";
export const GOOD_THROUGH = goodThrough(CHECKED);
export const REF = "sheet-ny27";
const SITE = "https://evanstonseniorcareguide.com";
export const GUIDE_URL = `${SITE}/guides/new-year-changes-older-parents-illinois/?ref=${REF}`;
// This sheet carries the general footer: no tour line, no community named. Its test holds that.

export const SRC = [
  ["Medicare.gov, Medicare costs", "https://www.medicare.gov/basics/costs/medicare-costs"],
  ["Medicare.gov, Skilled nursing facility (SNF) care", "https://www.medicare.gov/coverage/skilled-nursing-facility-snf-care"],
  ["Illinois HFS, How will Federal changes impact Medicaid?", "https://hfs.illinois.gov/info/fedresctr/faqshowwillfedchimpactmedicaid.html"],
  ["Illinois HFS, Provider Notice, 7 December 2026: Spousal Impoverishment Standards for 2027", "https://hfs.illinois.gov/medicalproviders/notices/notice.prn261207b.html"],
  ["Illinois HFS, Provider Notice, 7 December 2026: Supportive Living room and board", "https://hfs.illinois.gov/medicalproviders/notices/notice.prn261207a.html"],
  ["Illinois HFS, Provider Notice, 14 December 2026: Supportive Living dementia care under 65", "https://hfs.illinois.gov/medicalproviders/notices/notice.prn261214b.html"],
];

// The quotations on the sheet, each exactly as the guide prints it
// (the test checks each one against the built guide page).
export const QUOTES = [
  "$202.90 each month ($209.40 in 2027) (or higher depending on your income)",
  "You must have Part B and keep paying your Part B premium to stay in your plan.",
  "You pay $217 each day ($222 in 2027).",
  "If you’re in a Medicare Advantage Plan, you may be charged copayments during the first 20 days.",
  "Effective January 1, 2027, retroactive coverage will be decreased from 3 months to 2 months for all Illinois Medicaid customers.",
  "The CSRA standard will change from $143,172.00 to $152,016.00.",
  "The CSMNA standard will change from $4,066.50 to $4,218.00",
  "was already determined at application or long term care determination, then the previously determined amount will not be updated.",
  "will increase from $874.00 per resident per month to $909.00 per resident per month",
  "pending approval from The Centers for Medicare & Medicaid Services (CMS)",
];
// The figures on the sheet outside quotation marks; the test checks each one is on the guide page.
export const FIGURES = ["$1,736", "$1,776", "$283", "$292", "$625.50", "$652.00", "44 through 64"];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const q = (s) => `&ldquo;${esc(s)}&rdquo;`;

export function html() {
  const sources = SRC.map(([t, u], i) => `<li><sup>${i + 1}</sup> <a href="${u}">${esc(t)}</a></li>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>What Changes on 1 January 2027 for Residents and Their Families in Illinois</title>
<style>
@page { size: Letter; margin: 0.42in 0.55in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 9.4pt; line-height: 1.27; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 16.5pt; line-height: 1.15; margin: 0 0 3pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 4pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 9.3pt; letter-spacing: .06em; color: #8a5a12; margin: 7pt 0 3pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
p { margin: 0 0 3.5pt; }
sup { font-size: 6.5pt; color: #6b7780; margin-left: 1pt; }
b { font-weight: 600; }
.ask { margin-top: 6pt; padding: 5pt 7pt; background: #f4efe4; border-radius: 3pt; }
.dates { display: block; margin-top: 4pt; font-size: 8pt; color: #44525c; }
.foot { margin-top: 8pt; border-top: 2px solid #12324a; padding-top: 6pt; display: flex; gap: 16pt; font-size: 7.8pt; color: #44525c; }
.foot .l { flex: 1.25; } .foot .r { flex: 1; }
.foot ol { list-style: none; padding: 0; margin: 2pt 0 0; }
.foot li { display: block; margin: 0; }
.site { color: #12324a; font-size: 9pt; font-weight: 600; }
</style></head><body>
<h1>What changes on 1 January 2027 for residents and their families in Illinois</h1>
<p class="lead">From this site&rsquo;s guide of the same name. Every figure was re-read on its official source on ${CHECKED}. Educational only: a caseworker, the plan or the agency decides each case.</p>

<h2>MEDICARE</h2>
<p><b>Part B premium.</b> Medicare.gov: ${q(QUOTES[0])}.<sup>1</sup> A parent in a Medicare Advantage Plan pays it too: ${q(QUOTES[1])}<sup>1</sup></p>
<p><b>Original Medicare deductibles.</b> Part A hospital deductible: $1,736 for each benefit period in 2026, $1,776 in 2027. Part B deductible: $283 in 2026, $292 in 2027.<sup>1</sup></p>
<p><b>Skilled nursing facility, days 21 to 100.</b> Under Original Medicare: ${q(QUOTES[2])}<sup>2</sup> And: ${q(QUOTES[3])}<sup>2</sup> A Medicare Advantage Plan sets its own amounts: check the plan&rsquo;s 2027 documents.</p>

<h2>ILLINOIS MEDICAID</h2>
<p><b>Retroactive coverage.</b> HFS: ${q(QUOTES[4])}<sup>3</sup> HFS&rsquo;s page does not say whether an application submitted before 1 January keeps three months, so a family with recent unpaid care should apply without waiting and ask.</p>
<p><b>A spouse who stays at home</b> while the other lives in a nursing home or Supportive Living and applies for Medicaid. HFS&rsquo;s notice to long-term care facilities: ${q(QUOTES[5])} and ${q(QUOTES[6])}.<sup>4</sup> These are maximums; the amount actually allowed depends on the spouse&rsquo;s own resources or income. If the resource allowance ${q(QUOTES[7])}<sup>4</sup></p>

<h2>SUPPORTIVE LIVING</h2>
<p><b>Room and board.</b> For a single occupancy apartment it ${q(QUOTES[8])};<sup>5</sup> for a double occupancy apartment, from $625.50 to $652.00 per resident per month.<sup>5</sup></p>
<p><b>Dementia care units for younger people.</b> From 1 January 2027, ${q(QUOTES[9])}, Supportive Living dementia care units may accept people aged 44 through 64 with an early-onset dementia diagnosis.<sup>6</sup></p>

<p class="ask">The guide also covers Extra Help with drug costs, Medicare Savings Programs, the home equity limit, a new rule on assisted living referrals to home care agencies, and two Illinois laws that change on 1 January. A family choosing a place can ask the guide for the list of State-licensed places with the prices each one prints: evanstonseniorcareguide.com/help/.</p>

<div class="foot">
  <div class="l"><div>Sources (re-read ${CHECKED}):</div><ol>${sources}</ol></div>
  <div class="r"><a class="site" href="${GUIDE_URL}">evanstonseniorcareguide.com</a><br>
  Free, sourced guides on senior care in Illinois. The full guide, &ldquo;What changes on 1 January 2027,&rdquo; has each change with the guide that explains it.<br><br>
  Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions. It ranks no community. Educational only, not legal or financial advice.
  <span class="dates"><b>Checked on</b> ${CHECKED}. <b>Good through</b> ${GOOD_THROUGH}. ${esc(ORGS_LINE)}</span></div>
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
