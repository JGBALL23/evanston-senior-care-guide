#!/usr/bin/env node
// One-page printable: "How to check a nursing home or assisted living
// yourself, from public records", for a discharge planner, a helpline or a
// service coordinator to hand a family that asks "Which place is good?", a
// question such a professional is asked daily and may not answer.
//
// Why (task ACQ-1818, 26 Dec 2026; the owner, 26 Dec: "Make the resource
// genuinely valuable enough that distributing it makes their own jobs
// easier."). The sheet says nothing new: every sentence below is printed word
// for word on a live, reviewed guide (the test checks each one), mostly
// /guides/check-illinois-inspection-records/ (reviewed 3 December 2026) and
// one line of /guides/nursing-homes-evanston/ (13 December 2026). It names no
// community and recommends none, so it carries the default disclosure line
// alone (ops/operator/disclosure-policy.md, section 1, on the loop branch).
//
// What it is: a US Letter, one-page PDF built from the HTML below by Chromium
// (as tools/move_out_notice_sheet.mjs). No form, no script, no tracking
// pixel. Its link to the guide carries the ref tag REF.
//
// Usage: node tools/check_a_place_sheet.mjs [--html out.html]
// Writes _dist/downloads/check-a-place-yourself.pdf.
// A personalized copy, only on an organisation's written request (task
// ACQ-1831, tools/personalized_sheet.mjs):
//   node tools/check_a_place_sheet.mjs --for REQUEST.json --out PATH.pdf
// PATH may not be inside _dist/; the copy is not published on the site.
// Test:  python3 tools/test_check_a_place_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync, readFileSync } from "node:fs";
import { requestFrom, block, CSS as PS_CSS, checkOut } from "./personalized_sheet.mjs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "check-a-place-yourself.pdf");
export const REF = "sheet-check";
const SITE = "https://evanstonseniorcareguide.com";
export const GUIDE = "check-illinois-inspection-records";
export const GUIDE_URL = `${SITE}/guides/${GUIDE}/?ref=${REF}`;
// The oldest reviewed date of the guides its sentences are printed on
// (check-illinois-inspection-records 2026-12-03, nursing-homes-evanston
// 2026-12-13); the test reads both from build-guides.py.
export const CHECKED_ISO = "2026-12-03";
export const DISCLOSURE = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.";

// [sentence, the guide it is printed on]
const I = "check-illinois-inspection-records", N = "nursing-homes-evanston";
export const SENTENCES = [
  ["Illinois licenses nursing homes and assisted living under different laws.", I],
  ["Their records are kept in different places.", I],
  ["One campus can hold more than one license.", I],
  ["So first ask what each part of a community is licensed as.", I],
  ["The answer tells you where to look.", I],
  ["Medicare Care Compare covers nursing homes certified by Medicare or Medicaid.", I],
  ["Besides inspection results, it publishes reported staffing levels, including registered nurse hours per resident per day, and staff turnover.", I],
  ["Then open the latest of the Illinois Department of Public Health’s quarterly reports of nursing home violators.", I],
  ["The Department’s Nursing Home Hotline, 800-252-4343, runs 24 hours a day.", N],
  ["The Illinois Department of Public Health licenses it, and the law calls for an unannounced state visit to each establishment every year.", I],
  ["Check that the community appears on the department’s online list of licensed establishments, linked from its assisted living page.", I],
  ["A supportive living community, Illinois’s Medicaid alternative to nursing home care, is not licensed under that law and will not be on that list; the Illinois Department of Healthcare and Family Services runs the Supportive Living Program.", I],
  ["Then ask to see its most recent state survey results and any statement of correction still in effect.", I],
  ["Illinois rules require it to make these available for review.", I],
  ["The rule is written for residents, so a community may not have to show a family before move-in.", I],
  ["Ask anyway, and ask how each finding was corrected.", I],
  ["Ask which license it operates under, and check that record as above.", I],
  ["Then ask for the written dementia-care disclosure.", I],
  ["Illinois requires a facility with an Alzheimer’s special care unit to set out certain facts in writing for a potential resident or their representative.", I],
  ["This site found no Illinois care license for it, so it has no state inspection record of this kind.", I],
  ["If the campus also has assisted living or nursing care your parent might need later, check those records now.", I],
  ["A finding from four years ago under different management is weaker evidence than one from last quarter.", I],
  ["Correction is normal.", I],
  ["Repetition is the problem.", I],
  ["A nursing home missing from one quarter’s report of violators had no state action listed that quarter.", I],
  ["That is not the same as a clean record.", I],
  ["Print the record and ask the community about a specific finding on your visit.", I],
  ["How they answer tells you as much as the finding did.", I],
];
// Where each public record is, as the guide links it.
export const LISTS = {
  care_compare: ["Medicare Care Compare", "https://www.medicare.gov/care-compare/"],
  quarterly: ["Illinois Department of Public Health, Quarterly Reports of Nursing Home Violators", "https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/violator-quarterly-reports.html"],
  assisted: ["Illinois Department of Public Health, Assisted Living (with its list of licensed establishments)", "https://dph.illinois.gov/topics-services/health-care-regulation/assisted-living.html"],
};

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const s = (...ix) => ix.map((i) => esc(SENTENCES[i][0])).join(" ");
const list = (k) => `<p class="where"><b>Where:</b> ${esc(LISTS[k][0])}<br><span class="url">${esc(LISTS[k][1].replace(/^https:\/\//, ""))}</span></p>`;

// html() is the published sheet, unchanged. html(p), with p from
// requestFrom(), is a personalized copy: the From block under the title and
// p.tag on the link in place of REF. Nothing else differs.
export function html(p = null) {
  const url = p ? `${SITE}/guides/${GUIDE}/?ref=${p.tag}` : GUIDE_URL;
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>How to Check a Nursing Home or Assisted Living Yourself, from Public Records</title>
<style>
@page { size: Letter; margin: 0.45in 0.55in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 9.3pt; line-height: 1.26; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 16.5pt; line-height: 1.15; margin: 0 0 4pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 6pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 9.6pt; letter-spacing: .06em; color: #8a5a12; margin: 7pt 0 2pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
p { margin: 0 0 3pt; }
.where { margin-top: 2pt; color: #2b3a44; }
.url { color: #12324a; font-weight: 600; }
.tick { display: inline-block; width: 8pt; height: 8pt; border: 1px solid #12324a; margin-right: 5pt; vertical-align: -1pt; }
.foot { margin-top: 12pt; border-top: 2px solid #12324a; padding-top: 6pt; font-size: 8.4pt; color: #44525c; }
.site { color: #12324a; font-size: 9.8pt; font-weight: 600; }
${p ? PS_CSS : ""}</style></head><body>
<h1>How to check a nursing home or assisted living yourself, from public records</h1>
${p ? block(p) : ""}<p class="lead">For a family choosing a place in Illinois. From this guide&rsquo;s page &ldquo;How to check an Illinois care community's inspection record&rdquo;. It names no place and recommends none.</p>

<h2>FIRST: WHAT IS EACH PART LICENSED AS?</h2>
<p>${s(0, 1, 2, 3, 4)}</p>

<h2>A NURSING HOME</h2>
<p>${s(5, 6)}</p>
${list("care_compare")}
<p>${s(7)}</p>
${list("quarterly")}
<p>${s(8)}</p>

<h2>ASSISTED LIVING</h2>
<p>${s(9, 10, 11)}</p>
${list("assisted")}
<p>${s(12, 13, 14, 15)}</p>

<h2>MEMORY CARE</h2>
<p>${s(16, 17, 18)}</p>

<h2>INDEPENDENT LIVING</h2>
<p>${s(19, 20)}</p>

<h2>READING A RECORD</h2>
<p><span class="tick"></span>${s(21)}</p>
<p><span class="tick"></span>${s(22, 23)}</p>
<p><span class="tick"></span>${s(24, 25)}</p>
<p><span class="tick"></span>${s(26, 27)}</p>

<div class="foot">
  <a class="site" href="${url}">evanstonseniorcareguide.com/guides/${GUIDE}</a><br>
  The page explains the star ratings, the warning symbols, Illinois&rsquo;s violation types and the sources behind every line. Free, no sign-up. Records and rules change; check each place directly.<br><br>
  ${esc(DISCLOSURE)} Educational only, not medical, legal or financial advice.
</div>
</body></html>`;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const fi = process.argv.indexOf("--for");
  let p = null, out = OUT;
  if (fi > 0) {
    const oi = process.argv.indexOf("--out");
    if (oi < 0) { console.error("--for needs --out PATH (outside _dist/)"); process.exit(2); }
    try {
      p = requestFrom(JSON.parse(readFileSync(process.argv[fi + 1], "utf8")),
        { baseRef: REF, checkedIso: CHECKED_ISO, today: new Date().toISOString().slice(0, 10) });
      out = checkOut(process.argv[oi + 1], ROOT);
    } catch (e) { console.error(e.message); process.exit(2); }
  }
  const doc = html(p);
  const i = process.argv.indexOf("--html");
  if (i > 0) writeFileSync(process.argv[i + 1], doc);
  mkdirSync(dirname(out), { recursive: true });
  const { chromium } = createRequire(import.meta.url)("playwright");
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent(doc, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  const ok = await page.evaluate(() => ["600 12px Fraunces", "400 12px Inter", "600 12px Inter"].every((f) => document.fonts.check(f)));
  const loaded = await page.evaluate(() => [...document.fonts].filter((f) => f.status === "loaded").length);
  if (!ok || loaded < 3) { await browser.close(); console.error("web fonts did not load; not writing the PDF"); process.exit(1); }
  await page.pdf({ path: out, format: "Letter", printBackground: true, preferCSSPageSize: true, tagged: true });
  await browser.close();
  console.log("wrote " + out);
}
