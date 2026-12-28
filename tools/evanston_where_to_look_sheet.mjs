#!/usr/bin/env node
// One-page printable of the page /senior-living-evanston/ ("Senior living in
// Evanston, Illinois: where to look, by kind of care"), for a referrer to hand
// a family that is choosing a place.
//
// Why (task ACQ-1812, 26 Dec 2026): a senior center desk or a library hands a
// family paper; a link in an email
// is read once. The page sorts senior living in Evanston by kind of care, with
// the public list and the count on it for each; this sheet carries the same.
//
// What it says: every sentence below is printed on the built page word for
// word (the test checks each one), and every count is computed from
// data/evanston-communities.json the way tools/build_hub.py computes it, with
// the same read dates. It names no community, whether or not the page lists
// them: the generator refuses to write a sheet that carries a community's name.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by Chromium
// (as tools/move_out_notice_sheet.mjs). No form, no script, no tracking pixel.
// Its link to the page carries the ref tag REF. No tour line: the sheet names
// no community, so it carries the default disclosure line alone
// (ops/operator/disclosure-policy.md, section 1, on the loop branch).
//
// Usage: node tools/evanston_where_to_look_sheet.mjs [--html out.html]
// Writes _dist/downloads/senior-living-evanston-where-to-look.pdf.
// Test:  python3 tools/test_evanston_where_to_look_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { goodThrough, oldestDay, LINK_LINE } from "./sheet_dates.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "senior-living-evanston-where-to-look.pdf");
export const REF = "sheet-evanston";
const SITE = "https://evanstonseniorcareguide.com";
export const PAGE_URL = `${SITE}/senior-living-evanston/?ref=${REF}`;
export const DATA = JSON.parse(readFileSync(join(ROOT, "data", "evanston-communities.json"), "utf8"));
export const HELD = DATA.names_published !== true;
const count = (k) => DATA.communities.filter((c) => k in c.kinds).length;
export const N = { assisted: count("assisted"), memory: count("memory"), nursing: count("nursing") };
// Memory care on each of the State's two records.
const LTC = DATA.communities.filter((c) => c.kinds.memory && c.kinds.memory.record === "long term care").length;
const R = DATA.read;
// 26 Dec 2026 (ESCG worker ACQ-1826): Checked on is the older of the two read
// dates the counts rest on (the State's list and Medicare's list); Good through
// counts from it (tools/sheet_dates.mjs). The page the sheet links offers it.
export const CHECKED = oldestDay(R.idph, R.cms);
export const GOOD_THROUGH = goodThrough(CHECKED);
export const DISCLOSURE = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.";

// Sentences as the page prints them in both of its states (tools/build_hub.py).
export const SENTENCES = [
  "Illinois licenses assisted living.",
  `The State’s list shows ${N.assisted} licensed establishments with an Evanston address (read ${R.idph}).`,
  "Look each one up there before a visit: the record shows its license and its status.",
  "On the State’s assisted living record, memory care shows as an Alzheimer’s Special Care Program.",
  `The record lists one at ${N.memory - LTC} Evanston establishments (read ${R.idph}). The State’s long term care records list a program at ${LTC} Evanston nursing home.`,
  "A nursing home can also have a dementia unit: ask each place which license its memory care is under.",
  "Housing with services, not care.",
  "It has no state care license that this guide could find, so there is no public list to check.",
  "What a community says about itself, and what its contract says, is what there is.",
  `Medicare’s list shows ${N.nursing} nursing homes with an Evanston address (read ${R.cms}).`,
  "Each has Medicare’s own overall rating, from one to five stars; it changes, so read each record on Care Compare before you decide.",
  "Ask each place three things before you go: whether it is taking new residents at the level of care you need, how long the wait is, and what the full monthly price includes.",
  "Then take the same questions to every visit.",
  "This page does not judge, score or recommend any place.",
];
// Where each public list is, as the page links it.
export const LISTS = {
  idph: ["The State’s facility lookup (Illinois Department of Public Health)", DATA.sources.idph.url],
  care_compare: ["Medicare Care Compare (search Evanston, IL, and choose nursing homes)", DATA.sources.care_compare.url],
};

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const s = (i) => esc(SENTENCES[i]);
const list = (k) => `<p class="where"><b>Where:</b> ${esc(LISTS[k][0])}<br><span class="url">${esc(LISTS[k][1].replace(/^https:\/\//, ""))}</span></p>`;

// The page's own heading (its <h1>), which differs between its two states.
export const PAGE_HEADING = HELD ? "Senior living in Evanston, Illinois: where to look, by kind of care"
  : "Senior living in Evanston, Illinois: the communities, by kind of care";

export function html() {
  const doc = sheet();
  const named = DATA.communities.map((c) => c.name).filter((n) => doc.includes(n));
  if (named.length) throw new Error("the sheet names a community: " + named.join(", "));
  return doc;
}

function sheet() {
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>Senior Living in Evanston: Where to Look, by Kind of Care</title>
<style>
@page { size: Letter; margin: 0.5in 0.6in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 10.2pt; line-height: 1.32; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 19pt; line-height: 1.15; margin: 0 0 4pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 8pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 10pt; letter-spacing: .06em; color: #8a5a12; margin: 10pt 0 3pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
h2 .n { color: #12324a; letter-spacing: 0; font-weight: 600; margin-left: 6pt; }
p { margin: 0 0 3pt; }
.where { margin-top: 3pt; color: #2b3a44; }
.url { color: #12324a; font-weight: 600; }
.tick { display: inline-block; width: 8pt; height: 8pt; border: 1px solid #12324a; margin-right: 5pt; vertical-align: -1pt; }
.box { border: 1px solid #d9d2c3; border-radius: 3pt; padding: 3pt 5pt; margin: 4pt 0 0; } .box b { color: #12324a; }
.foot { margin-top: 14pt; border-top: 2px solid #12324a; padding-top: 7pt; font-size: 8.6pt; color: #44525c; }
.site { color: #12324a; font-size: 10pt; font-weight: 600; }
</style></head><body>
<h1>Senior living in Evanston: where to look, by kind of care</h1>
<p class="lead">Four kinds of senior living, and for each one the public list to check. From this guide&rsquo;s page &ldquo;${esc(PAGE_HEADING)}&rdquo;. ${s(13)}</p>

<h2>ASSISTED LIVING <span class="n">${N.assisted} on the State&rsquo;s list</span></h2>
<p>${s(0)} ${s(1)} ${s(2)}</p>
${list("idph")}

<h2>MEMORY CARE <span class="n">${N.memory} state-listed programs</span></h2>
<p>${s(3)} ${s(4)} ${s(5)}</p>
${list("idph")}

<h2>INDEPENDENT LIVING AND 55+ APARTMENTS</h2>
<p>${s(6)} ${s(7)} ${s(8)}</p>

<h2>NURSING HOMES AND SHORT-TERM REHAB <span class="n">${N.nursing} on Medicare&rsquo;s list</span></h2>
<p>${s(9)} ${s(10)}</p>
${list("care_compare")}

<h2>BEFORE YOU VISIT</h2>
<p><span class="tick"></span>${s(11)} ${s(12)}</p>

<div class="foot">
  <a class="site" href="${PAGE_URL}">evanstonseniorcareguide.com/senior-living-evanston</a><br>
  The page links this guide&rsquo;s own pages for each kind of care, what each costs in Illinois and the programs that may help pay, and a one-page tour checklist. Licenses, ratings and availability change; verify each place directly.
  <div class="box"><b>Checked on</b> ${CHECKED}. <b>Good through</b> ${GOOD_THROUGH}. ${esc(LINK_LINE)}<br>
  <b>What this is.</b> Every count is from the public list named with it, read on the date it gives. No sign-up needed.
  ${esc(DISCLOSURE)} Educational only, not medical, legal or financial advice.</div>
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
