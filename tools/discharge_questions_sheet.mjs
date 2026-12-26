#!/usr/bin/env node
// One-page printable: "Before the discharge day: questions for an Illinois
// family whose parent may go from the hospital to a nursing home or rehab".
//
// Why (ACQ-1075, 15 Dec 2026; owner, 14 Dec 2026: "Investigate the hospital
// discharge opportunity through appropriate professional channels while
// preserving privacy protections, editorial independence, and quality
// standards."): a family at a discharge chooses a place within days. The
// public pages of the hospitals serving Evanston give families no written
// list of what to ask (ops/strategy/L16 on ops/operator-state; re-checked
// 15 Dec 2026), and Medicare's own discharge planning checklist is national:
// it does not cover Illinois's screening before a nursing home admission,
// bed holds or a pending Medicaid application. The site's live guides answer
// each of those, but on six separate pages. This sheet puts the questions on
// one page that a case manager, a hospital social worker or an ombudsman can
// hand to a family, with the guide behind each line.
//
// Every sentence that states a rule is copied word for word from the built
// page of the live guide named beside it (the test checks each one against
// that page); the sheet adds no rule, office, number or advice the guides do
// not have. No guide is changed here.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by
// Chromium (as tools/holiday_visit_sheet.mjs). No form, no script, no
// tracking pixel. Its links to the guides carry the ref tag REF; the tour
// line is the tour checklist's own sentence, tagged with REF (15 Dec 2026, ACQ-1085).
//
// Usage: node tools/discharge_questions_sheet.mjs [--html out.html]
// Writes _dist/downloads/hospital-discharge-questions.pdf.
// Test:  python3 tools/test_discharge_questions_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { goodThrough, oldestDay, LINK_LINE } from "./sheet_dates.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "hospital-discharge-questions.pdf");
export const REF = "sheet-dc";
const SITE = "https://evanstonseniorcareguide.com";
// 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries
// this sheet's own tag, so a tour request that starts from the printed sheet is
// counted under REF instead of "direct". Same form address otherwise.
export const TOUR_URI = `${SITE}/?ref=${REF}&tour=form#plan-visit`;
// The tour checklist's own line (tools/tour_line_checklist_pdf.py), word for word.
export const TOUR_LINE = "Want a tour of Westminster Place, where the author works? Ask online.";

// The live guides the sheet draws on: key, slug, short title, reviewed date
// as the guide prints it.
export const GUIDES = {
  D: ["hospital-discharge-not-safe-to-go-home", "When the hospital says your parent is ready to leave but home is not safe", "26 November 2026"],
  A: ["medicare-fast-appeal-hospital-rehab-discharge", "Appealing a discharge from the hospital or rehab", "29 November 2026"],
  R: ["rehab-hospital-or-nursing-home-rehab-medicare", "Rehab hospital or nursing home rehab under Medicare", "30 November 2026"],
  S: ["illinois-nursing-home-preadmission-screening", "Screening before an Illinois nursing home admission", "4 December 2026"],
  B: ["illinois-nursing-home-bed-hold-hospitalization", "Bed holds when a nursing home resident goes to the hospital", "25 December 2026"],
  M: ["illinois-medicaid-pending-nursing-home", "When Medicaid is still pending at an Illinois nursing home", "16 December 2026"],
};
// 26 Dec 2026 (ESCG worker ACQ-1817): Checked on is the oldest reviewed date of
// the guides behind the lines (each line is checked word for word against its
// built guide by the test); Good through counts from it (tools/sheet_dates.mjs).
export const CHECKED = oldestDay(...Object.values(GUIDES).map((g) => g[2]));
export const GOOD_THROUGH = goodThrough(CHECKED);
export const guideUrl = (k) => `${SITE}/guides/${GUIDES[k][0]}/?ref=${REF}`;

// Sentences, each word for word as the named guide's built page prints it.
export const RULES = [
  ["D", "Say so to the hospital staff before the discharge date, not on the day."],
  ["D", "Ask where you’ll get care after you’re discharged. Do you have options (like home health care)? Tell the staff what you prefer."],
  ["D", "If the next step is a nursing home, Medicare’s nursing home guide says the hospital’s staff should be able to help find one and help with the transfer."],
  ["D", "must inform the patient or the patient’s representative of their freedom to choose among participating Medicare providers and suppliers of the post-discharge services"],
  ["R", "For a skilled nursing facility: was the hospital stay an inpatient stay of at least 3 days in a row, or was part of it observation?"],
  ["R", "Which facilities have a bed now, and are they Medicare-certified?"],
  ["A", "In a hospital the request is due “no later than the day you’re scheduled to be discharged from the hospital”; in a skilled nursing facility, “no later than noon the day before the termination date listed on the notice.”"],
  ["A", "If you don’t get this notice, ask for it."],
  ["A", "You can ask for a fast appeal while you’re still in the hospital if you were admitted to the hospital as an inpatient and the hospital changed your status to ‘outpatient getting observation services.’"],
  ["S", "state statutes require that all persons age 18 or older seeking admission to a nursing facility must be screened"],
  ["S", "Both must be completed before admission."],
  ["S", "Hospital discharge planning staff can also carry out an OBRA Level I screen directly."],
  ["M", "Illinois is meant to decide most long-term care Medicaid applications within 45 days, and when the state runs late, HFS can let the nursing home bill Medicaid before the final decision."],
  ["B", "Federal rules require every nursing home certified for Medicare or Medicaid to give your parent (and you, if you are their representative) written notice of its bed-hold policy, both before and at the time of any hospital transfer."],
  ["B", "Medicare will not pay to hold the bed"],
  // Added after the independent reader's review (15 Dec 2026): the scope each line needs.
  ["S", "Two separate checks are involved: a Determination of Need (DON) assessment of the functional need for nursing-facility-level care, and, at a Medicaid-certified nursing facility, a PASRR Level I screen for serious mental illness or an intellectual/developmental disability."],
  ["A", "The page does not say whether the same appeal is open to someone in a Medicare Advantage or other Medicare health plan, so if your parent is in one, ask the plan how to appeal the change."],
  ["B", "For a resident whose skilled nursing facility stay is covered by Medicare, CMS says “Medicare will not pay to hold the bed”; CMS’s guidance does not address Medicare Advantage plans, so a parent in one should ask the plan."],
  ["R", "under Original Medicare it needs a qualifying inpatient hospital stay of at least 3 days in a row"],
];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const r = (i) => esc(RULES[i][1]);
const g = (i) => `<a class="g" href="${guideUrl(RULES[i][0])}">${RULES[i][0]}</a>`;
const lines = (n) => `<div class="lines">${"<i></i>".repeat(n)}</div>`;

export function html() {
  const keys = Object.keys(GUIDES);
  const guides = keys.map((k) => `<li><b>${k}</b> <a href="${guideUrl(k)}">${esc(GUIDES[k][1])}</a>${GUIDES[k][2] ? `, last reviewed ${GUIDES[k][2]}` : ""}</li>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>Before the Discharge Day: Questions for an Illinois Family</title>
<style>
@page { size: Letter; margin: 0.35in 0.5in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 8.5pt; line-height: 1.22; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 14.5pt; line-height: 1.12; margin: 0 0 3pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 3pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 9pt; letter-spacing: .06em; color: #8a5a12; margin: 5pt 0 2pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
p { margin: 0 0 2.5pt; }
.g { display: inline-block; font-size: 6.8pt; font-weight: 600; color: #12324a; border: 1px solid #9fb0bd; border-radius: 2pt; padding: 0 2pt; margin-left: 3pt; vertical-align: 1pt; }
.lines i { display: block; height: 14pt; border-bottom: 1px solid #cfc8b8; }
.tick { display: inline-block; width: 8pt; height: 8pt; border: 1px solid #12324a; margin-right: 4pt; vertical-align: -1pt; }
.foot { margin-top: 7pt; border-top: 2px solid #12324a; padding-top: 5pt; display: flex; gap: 14pt; font-size: 7.8pt; color: #44525c; }
.foot .l { flex: 1.25; } .foot .r { flex: 1; }
.foot ol { list-style: none; padding: 0; margin: 2pt 0 0; }
.foot li { display: block; margin: 0 0 1pt; }
.site { color: #12324a; font-size: 9pt; font-weight: 600; }
.dates { display: block; margin: 0 0 3pt; } .dates b, .box b { color: #12324a; }
.box { border: 1px solid #d9d2c3; border-radius: 3pt; padding: 3pt 5pt; margin: 0 0 3pt; }
.tour { text-decoration: underline; text-underline-offset: 2px; }
</style></head><body>
<h1>Before the discharge day: questions for an Illinois family whose parent may go to a nursing home or rehab</h1>
<p class="lead">A checklist to use during the hospital stay. Each line is taken from one of this site&rsquo;s free guides; the letter beside it names the guide, listed at the foot of the page. Plain-language explanation, not legal or medical advice.</p>

<h2>1. SPEAK UP EARLY</h2>
<p><span class="tick"></span>${r(0)}${g(0)}</p>
<p><span class="tick"></span>Medicare&rsquo;s discharge planning checklist: &ldquo;${r(1)}&rdquo;${g(1)}</p>

<h2>2. IF THE NEXT STEP IS A NURSING HOME OR REHAB</h2>
<p><span class="tick"></span>${r(2)}${g(2)}</p>
<p><span class="tick"></span>For a move to a skilled nursing facility, an inpatient rehabilitation facility, a long-term care hospital or home health, the hospital &ldquo;${r(3)}&rdquo;.${g(3)}</p>
<p><span class="tick"></span>Skilled nursing facility care: ${r(18)}.${g(18)} ${r(4)}${g(4)} ${r(5)}${g(5)}</p>

<h2>3. IF YOU THINK THE DISCHARGE IS TOO SOON (MEDICARE)</h2>
<p><span class="tick"></span>${r(6)}${g(6)}</p>
<p><span class="tick"></span>The notice tells you how to ask. Medicare.gov: &ldquo;${r(7)}&rdquo;${g(7)}</p>
<p><span class="tick"></span>Inpatient changed to observation? Medicare.gov, on its Original Medicare appeals page: &ldquo;${r(8)}&rdquo;${g(8)} ${r(16)}${g(16)}</p>

<h2>4. ILLINOIS: THE SCREENING BEFORE A NURSING HOME ADMISSION</h2>
<p><span class="tick"></span>An Illinois HFS notice: &ldquo;${r(9)}&rdquo;.${g(9)} ${r(15)} ${r(10)}${g(10)} ${r(11)}${g(11)}</p>

<h2>5. HOW A LONGER STAY IS PAID, AND WHAT IF THEY GO BACK TO HOSPITAL</h2>
<p><span class="tick"></span>${r(12)}${g(12)}</p>
<p><span class="tick"></span>${r(13)}${g(13)} ${r(17)}${g(17)}</p>
<div style="margin-top:3pt"><b>Notes: whom you asked, when, and what they said</b>${lines(2)}</div>

<div class="foot">
  <div class="l"><div>The guides behind each line (each cites its official sources):</div><ol>${guides}</ol></div>
  <div class="r"><a class="site" href="${guideUrl("D")}">evanstonseniorcareguide.com</a><br>
  Free, sourced guides on senior care for families in Evanston and the North Shore.<br>
  <span class="dates"><b>Checked on</b> ${CHECKED}. <b>Good through</b> ${GOOD_THROUGH}. ${esc(LINK_LINE)}</span>
  <div class="box"><b>What this is.</b> Every line is from one of the site&rsquo;s dated guides, each citing its official sources. No sign-up needed and nothing sold on this sheet; the tour line below is the only link to a form, and it is optional.
  Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Not a Westminster Place publication. It ranks no community. Educational only, not legal or medical advice.</div>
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
