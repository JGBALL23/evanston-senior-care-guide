#!/usr/bin/env node
// One-page printable "About my parent: the page to bring to every assisted
// living tour", offered on the guide "How long does it take to move a parent
// into assisted living in Illinois?"
// (/guides/how-long-to-move-into-assisted-living-illinois/).
//
// Why (strategy lab, lens open-field, 13 Dec 2026): a transfer from college
// admissions' common application. A family touring two or three communities
// is asked the same things at each one before anyone can say whether the
// community can serve the parent: daily help, treatments, medicines, who
// does the assessment. The sheet lets the family write it once, bring a copy
// to every tour (Westminster Place's included) and note each community's
// answer to the same four questions side by side. It travels with the family
// to the tours they are already booking, where a link does not.
//
// What it says: only what the guide prints. Every rule on it (the 120 days,
// the tuberculosis documentation, who may do the assessment, the treatments
// a community must be asked about, the service plan's medication wording,
// the contract and fee schedules before the move date) is a phrase the test
// finds on the built guide page; the sheet adds no rule, figure or advice the
// guide does not have. Its sources are the guide's own citations.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by
// Chromium (as tools/holiday_visit_sheet.mjs). No form, no script, no
// tracking pixel; what a family writes on it stays on paper. Its link to the
// guide carries the ref tag REF; the tour line is the tour checklist's own
// sentence, tagged with REF (15 Dec 2026, ACQ-1085).
//
// Usage: node tools/move_in_profile_sheet.mjs [--html out.html]
// Writes _dist/downloads/about-my-parent-tour-sheet.pdf.
// Test:  python3 tools/test_move_in_profile_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "about-my-parent-tour-sheet.pdf");
export const CHECKED = "13 December 2026";
export const REF = "sheet-prof";
const SITE = "https://evanstonseniorcareguide.com";
export const GUIDE_SLUG = "how-long-to-move-into-assisted-living-illinois";
export const GUIDE_URL = `${SITE}/guides/${GUIDE_SLUG}/?ref=${REF}`;
// 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries
// this sheet's own tag, so a tour request that starts from the printed sheet is
// counted under REF instead of "direct". Same form address otherwise.
export const TOUR_URI = `${SITE}/?ref=${REF}&tour=form#plan-visit`;
// The tour checklist's own line (tools/tour_line_checklist_pdf.py), word for word.
export const TOUR_LINE = "Want a tour of Westminster Place, where the author works? Ask online.";

// The guide's own citations behind the rules on the sheet.
export const SRC = [
  ["Assisted Living and Shared Housing Act, 210 ILCS 9/15 (assessment and service plan)", "https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K15.html"],
  ["Assisted Living and Shared Housing Act, 210 ILCS 9/75 (residency requirements)", "https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K75.html"],
  ["77 Ill. Adm. Code 295.4000 (physician's assessment)", "https://ftp.ilga.gov/JCAR/AdminCode/077/077002950D40000R.html"],
  ["77 Ill. Adm. Code 295.4010 (service plan)", "https://ftp.ilga.gov/JCAR/AdminCode/077/077002950D40100R.html"],
  ["77 Ill. Adm. Code 295.2030 (contract)", "https://ftp.ilga.gov/JCAR/AdminCode/077/077002950B20300R.html"],
];

// Phrases the sheet takes from the guide, each exactly as the guide prints
// it (the test checks each one against the built guide page).
export const PHRASES = [
  "no more than 120 days before admission",
  "documentation of the presence or absence of tuberculosis infection",
  "responsibility of the resident or their representative",
  "a physician, a physician assistant or an advanced practice registered nurse",
  "provide or secure",
  "medication reminders, supervision of medication they take themselves, or medication administration",
  "routine insulin injections",
  "gastrostomy feedings",
  "sterile wound care",
  "Ask the community for the form it wants completed",
  "still names only a physician",
  "ask who outside the community will give it",
  "(not routine maintenance of a urinary catheter) that your parent does not do themselves",
  "assisted living and shared housing establishments licensed under",
  "Ask for them before the move date, not on it",
  "can ask for a copy of the most recent assessment",
];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const lines = (n) => `<div class="lines">${"<i></i>".repeat(n)}</div>`;
const tick = (s) => `<span class="t"><span class="tick"></span>${s}</span>`;

const ASK = [
  "Can you provide or secure every service and treatment ticked above?",
  "Which clinicians do you accept for the assessment, and on which form?",
  "May we have the contract and every fee schedule in writing now?",
  "If we go ahead, when would your evaluation and the service plan meeting be?",
];

export function html(src = SRC) {
  const sources = src.map(([t, u], i) => `<li><sup>${i + 1}</sup> ${u ? `<a href="${u}">${esc(t)}</a>` : esc(t)}</li>`).join("");
  const rows = ASK.map((a) => `<tr><td class="q">${esc(a)}</td><td></td><td></td><td></td></tr>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>About My Parent: The Page to Bring to Every Assisted Living Tour</title>
<style>
@page { size: Letter; margin: 0.3in 0.5in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 8.7pt; line-height: 1.18; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 15.5pt; line-height: 1.15; margin: 0 0 3pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 3pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 9.3pt; letter-spacing: .06em; color: #8a5a12; margin: 5pt 0 2pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
p { margin: 0 0 3pt; }
sup { font-size: 6.5pt; color: #6b7780; margin-left: 1pt; }
.box { margin: 2pt 0 3pt; }
.box b { font-weight: 600; }
.lines i { display: block; height: 12pt; border-bottom: 1px solid #cfc8b8; }
.ticks { display: flex; flex-wrap: wrap; gap: 3pt 12pt; margin: 2pt 0 3pt; }
.tick { display: inline-block; width: 8pt; height: 8pt; border: 1px solid #12324a; margin-right: 4pt; vertical-align: -1pt; }
.two { display: flex; gap: 14pt; } .two > div { flex: 1; }
table { width: 100%; border-collapse: collapse; margin-top: 2pt; }
th, td { border: 1px solid #cfc8b8; padding: 3pt 4pt; vertical-align: top; text-align: left; font-size: 8.6pt; }
th { font-weight: 600; color: #12324a; background: #f4f0e6; }
td.q { width: 40%; } tr { height: 19pt; }
.foot { margin-top: 5pt; border-top: 2px solid #12324a; padding-top: 5pt; display: flex; gap: 16pt; font-size: 7.8pt; color: #44525c; }
.foot .l { flex: 1.1; } .foot .r { flex: 1; }
.foot ol { list-style: none; padding: 0; margin: 2pt 0 0; }
.foot li { display: block; margin: 0; }
.site { color: #12324a; font-size: 9pt; font-weight: 600; }
.tour { text-decoration: underline; text-underline-offset: 2px; }
</style></head><body>
<h1>About my parent: the page to bring to every assisted living tour</h1>
<p class="lead">Each community you tour will need much the same facts before it can say whether it can serve your parent. Write them once, take a copy to every tour, and note each community&rsquo;s answers in the table. The Illinois rules here apply to assisted living and shared housing establishments licensed under the Assisted Living and Shared Housing Act (Supportive Living and nursing homes follow other rules) and come from this site&rsquo;s guide on the steps before a move into assisted living; checked ${CHECKED}. This sheet stays with you: nothing on it is sent anywhere.</p>

<h2>1. DAILY HELP YOUR PARENT NEEDS NOW</h2>
<div class="ticks">${["Bathing", "Dressing", "Eating", "Using the toilet", "Getting out of bed or a chair", "Walking", "Help at night", "Getting out in an emergency"].map(tick).join("")}</div>
<div class="box"><b>Memory, mood or behaviour changes a community should know about</b>${lines(1)}</div>

<h2>2. TREATMENTS AND MEDICINES</h2>
<p>The guide&rsquo;s advice: tell each community about every treatment your parent needs and ask whether it can provide or secure each one, before you book the assessment.<sup>2</sup> Tick what applies, and note who gives it now.</p>
<div class="ticks">${["Routine insulin injections", "Gastrostomy feedings", "Intravenous therapy or feedings", "Sterile wound care", "Catheter insertion, sterile irrigation or replacement", "Skilled nursing visits"].map(tick).join("")}</div>
<p>For intravenous therapy or feedings, gastrostomy feedings, sterile wound care, or catheter insertion, sterile irrigation or replacement (not routine maintenance of a urinary catheter) that your parent does not do themselves, ask who outside the community will give it, unless your parent is moving in under a life care contract at a campus with both assisted living and a skilled nursing facility.<sup>2</sup></p>
<p>Medicines: the service plan says whether your parent needs medication reminders, supervision of medication they take themselves, or medication administration.<sup>4</sup> ${["Reminders", "Supervision", "Administration"].map(tick).join(" ")}</p>
<div class="box"><b>Medicines and who gives them now (or attach a list)</b>${lines(1)}</div>

<div class="two"><div>
<h2>3. THE ASSESSMENT</h2>
<p>Under the Act, before admission a comprehensive assessment is completed by a physician, a physician assistant or an advanced practice registered nurse.<sup>1</sup> IDPH&rsquo;s rule, last amended in 2004, still names only a physician. It says the assessment is completed no more than 120 days before admission, must reflect your parent&rsquo;s condition at the time of admission, and includes documentation of the presence or absence of tuberculosis infection.<sup>3</sup> Getting it done is the responsibility of the resident or their representative.<sup>3</sup> Ask the community which clinicians it accepts, and ask the community for the form it wants completed.</p>
<div class="box"><b>Clinician and appointment date</b>${lines(1)}</div>
</div><div>
<h2>4. WHO DECIDES WITH YOUR PARENT</h2>
<p>Your parent and their representative, if there is one, agree the service plan and can ask for a copy of the most recent assessment and of the plan.<sup>1</sup></p>
<div class="box"><b>Representative, if any, and who else takes part</b>${lines(1)}</div>
</div></div>

<h2>5. ASK EVERY COMMUNITY THE SAME FOUR QUESTIONS</h2>
<table><tr><th>Question</th><th>Community 1</th><th>Community 2</th><th>Community 3</th></tr>${rows}</table>
<p>Contract and fee schedules: ask for them before the move date, not on it.<sup>5</sup></p>

<div class="foot">
  <div class="l"><div>Sources (the guide&rsquo;s citations, checked ${CHECKED}):</div><ol>${sources}</ol></div>
  <div class="r"><a class="site" href="${GUIDE_URL}">evanstonseniorcareguide.com</a><br>
  The full guide explains each step, the service plan and the contract.<br>
  Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Independently developed by an employee of Westminster Place in Evanston; not a Westminster Place publication. It ranks no community: use it on every tour, Westminster Place included. Educational only, not legal or medical advice.<br>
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
