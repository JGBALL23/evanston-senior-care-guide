#!/usr/bin/env node
// One-page printable: "Questions to ask on a memory care visit", with the
// Illinois rule behind each question, for a family touring memory care.
//
// Why (task ACQ-1841, 26 Dec 2026; the owner, 26 Dec: "Revisit previously
// underestimated channels, particularly Facebook tour checklists and memory
// care searches."). By the tag record the tour checklist is the post hook
// that brings the most visits per post and the only one with a tour-path
// step; memory care searches show the site 150 times a month with no click.
// The general checklist has no memory care questions, so the memory care
// guide and its post had nothing to keep.
//
// The sheet says nothing new: every sentence below is printed word for word
// on the live, reviewed guide /guides/memory-care-evanston/ (reviewed
// 22 December 2026); the test checks each one. It names no community and
// recommends none, so it carries the default disclosure line alone
// (ops/operator/disclosure-policy.md, section 1, on the loop branch).
//
// What it is: a US Letter, one-page PDF built from the HTML below by Chromium
// (as tools/check_a_place_sheet.mjs). No form, no script, no tracking
// pixel. Its link to the guide carries the ref tag REF.
//
// 26 Dec 2026: the cost and HelpLine lines carry the guide's sentences on
// Medicaid, Supportive Living and the 60-and-older scope, per the independent
// reader (ops/reviews/memory-care-visit-questions.md on the loop branch).
//
// Usage: node tools/memory_care_visit_sheet.mjs [--html out.html]
// Writes _dist/downloads/memory-care-visit-questions.pdf.
// Test:  python3 tools/test_memory_care_visit_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "memory-care-visit-questions.pdf");
export const REF = "sheet-memory";
const SITE = "https://evanstonseniorcareguide.com";
export const GUIDE = "memory-care-evanston";
export const GUIDE_URL = `${SITE}/guides/${GUIDE}/?ref=${REF}`;
export const DISCLOSURE = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.";

// Every entry is printed word for word on /guides/memory-care-evanston/.
export const SENTENCES = [
  /* 0 */ "Check the state’s record first, then visit with questions the record cannot answer.",
  /* 1 */ "IDPH’s Division of Assisted Living is “responsible for all state licensure and survey processes for Assisted Living and Shared Housing establishments.”",
  /* 2 */ "The lookup itself is always the current record, so open it before you rely on a date or a field, and read the survey reports on the record.",
  /* 3 */ "Care Compare is for nursing homes.",
  /* 4 */ "Is the memory care area part of an IDPH assisted living license, and under what name is the establishment listed in the lookup?",
  /* 5 */ "May we see the information about your dementia program that you disclosed to the state?",
  /* 6 */ "Illinois has an Alzheimer’s Disease and Related Dementias Special Care Disclosure Act that “requires licensed residential care settings that provide specialized care to individuals with dementia to disclose information about their program to the state agency responsible for licensing of that setting”.",
  /* 7 */ "How many hours of dementia training have the staff who would care for my parent completed, and when was their last annual training?",
  /* 8 */ "Who is your Alzheimer’s services supervisor?",
  /* 9 */ "Staff serving people with dementia in an assisted living facility that provides Alzheimer’s or dementia services must take “six hours of initial dementia training and three hours of annual dementia training thereafter”, and Alzheimer’s services supervisors in assisted living facilities must take “12 hours of annual dementia training”.",
  /* 10 */ "What does the establishment contract say my parent will pay, and what changes the price?",
  /* 11 */ "In a licensed Illinois assisted living establishment, IDPH’s plan says residents of memory care areas, like those in assisted living, are private pay through an establishment contract.",
  /* 12 */ "Prices are not on the state’s record, so ask each setting for its prices in writing.",
  /* 13 */ "Medicare’s nursing home checklist has a section on caring for residents with dementia.",
  /* 14 */ "It is written for nursing homes, and several of its questions are worth asking anywhere",
  /* 15 */ "“Have staff received additional training on dementia care?”",
  /* 16 */ "“What are the staff-to-resident ratios for dementia care?”",
  /* 17 */ "“Will I have easy access to a safe outdoor area, including if I’m in a locked unit?”",
  /* 18 */ "“Does the nursing home offer activities at night when residents may be awake?”",
  /* 19 */ "Whether there are specific policies and procedures for the care of residents with dementia, and whether they use non-medication approaches as a first attempt to respond to behavioral symptoms.",
  /* 20 */ "Medicare.gov is plain: “Medicare doesn’t pay for long-term care”, and you pay all costs for non-covered services, including most long-term care.",
  /* 21 */ "1-800-252-8966 (711 for Illinois Relay), Monday to Friday, 8:30 a.m. to 5:00 p.m.",
  /* 22 */ "The same plan describes skilled nursing facilities as “Medicare, Medicaid, and private pay.”, but for long-term care Medicare.gov says Medicare doesn’t pay, “including care in a nursing home or in the community”, and that you may be eligible for long-term care through Medicaid if you meet your state’s eligibility requirements.",
  /* 23 */ "The Supportive Living Program is a Medicaid HCBS waiver, so it is the other setting where public money can come in; IDPH’s plan adds that “The resident is responsible for paying the cost of room and board to the SLP provider.”",
  /* 24 */ "The Department on Aging describes it as a vital connection point, linking people aged 60 and older and their caregivers to local resources and support services in their communities.",
  /* 25 */ "IDPH’s plan says the same training is required of staff serving people with dementia in a skilled nursing facility that provides Alzheimer’s or dementia services, and the same 12 hours of Alzheimer’s services supervisors in skilled nursing facilities.",
];
// Where each public record is, as the guide links it.
export const LISTS = {
  lookup: ["Illinois Department of Public Health, Facility Lookup (licensed assisted living)", "https://llcs.dph.illinois.gov/s/facility-lookup"],
  care_compare: ["Medicare Care Compare, nursing homes", "https://www.medicare.gov/care-compare/?providerType=NursingHome"],
};

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const s = (...ix) => ix.map((i) => esc(SENTENCES[i])).join(" ");
const list = (k) => `<p class="where"><b>Where:</b> ${esc(LISTS[k][0])}: <span class="url">${esc(LISTS[k][1].replace(/^https:\/\//, ""))}</span></p>`;
const m = (qi) => `<p class="ask ask--m"><span class="tick"></span>${s(qi)}</p>`;
const q = (qi, ...rules) => `<div class="q"><p class="ask"><span class="tick"></span>${s(qi)}</p>${rules.length ? `<p class="rule"><b>The rule:</b> ${s(...rules)}</p>` : ""}<p class="notes">Answer:</p></div>`;

export function html() {
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>Questions to Ask on a Memory Care Visit in Illinois</title>
<style>
@page { size: Letter; margin: 0.38in 0.55in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 8.3pt; line-height: 1.19; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 15.5pt; line-height: 1.12; margin: 0 0 2pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 5pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 9.3pt; letter-spacing: .06em; color: #8a5a12; margin: 6pt 0 2pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
p { margin: 0 0 2.5pt; }
.where { color: #2b3a44; }
.url { color: #12324a; font-weight: 600; }
.q { margin: 0 0 3pt; }
.ask { font-weight: 600; color: #12324a; }
.ask--m { font-weight: 400; color: #1d2a33; }
.rule { color: #3c4a55; padding-left: 13pt; }
.notes { padding-left: 13pt; color: #7a858c; border-bottom: 1px solid #c9ced2; padding-bottom: 4pt; margin-bottom: 1.5pt; }
.tick { display: inline-block; width: 8pt; height: 8pt; border: 1px solid #12324a; margin-right: 5pt; vertical-align: -1pt; }
.foot { margin-top: 6pt; border-top: 2px solid #12324a; padding-top: 5pt; font-size: 8.2pt; color: #44525c; }
.site { color: #12324a; font-size: 9.6pt; font-weight: 600; }
</style></head><body>
<h1>Questions to ask on a memory care visit</h1>
<p class="lead">For a family visiting memory care in Illinois. From this guide&rsquo;s page &ldquo;Memory care facilities in Evanston, IL: how to check, compare and pay&rdquo;. It names no place and recommends none.</p>

<h2>BEFORE THE VISIT</h2>
<p>${s(0, 2)}</p>
${list("lookup")}
<p>${s(3)}</p>
${list("care_compare")}

<h2>ON THE VISIT: THE ILLINOIS RULES BEHIND EACH QUESTION</h2>
${q(4, 1)}
${q(5, 6)}
${q(7, 9, 25)}
${q(8)}
${q(10, 11, 12)}

<h2>FROM MEDICARE&rsquo;S CHECKLIST</h2>
<p>${s(13)} ${s(14)}:</p>
${m(15)}
${m(16)}
${m(17)}
${m(18)}
${m(19)}

<h2>COST, AND A FIRST CALL</h2>
<p>${s(20, 22, 23)}</p>
<p><b>Illinois Senior HelpLine</b>, ${s(21, 24)}</p>

<div class="foot">
  <a class="site" href="${GUIDE_URL}">evanstonseniorcareguide.com/guides/${GUIDE}</a><br>
  The page explains how Illinois licenses memory care, who pays, whom to call, and the sources behind every line. Free, no sign-up. Rules change; check each place directly.<br><br>
  ${esc(DISCLOSURE)} Educational only, not medical, legal or financial advice.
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
