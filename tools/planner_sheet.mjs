#!/usr/bin/env node
// One-page printable "Planning a move to senior living: a one-page planner".
//
// Why (project PJ08, 3 Dec 2026): offices that meet families at the decision
// point outside Evanston (township senior services, care managers, elder law
// and estate attorneys, move managers, clergy) cannot use an Evanston-only
// sheet of phone numbers. This sheet is not tied to one town: it gathers what
// the site's live guides already say about the four decisions families make
// before a move (which setting, what it costs, which kind of contract, what
// to get in writing) and the steps that set the pace of an assisted living
// move. It adds no figure, rule or advice that the linked guide does not
// print; tools/test_planner_pdf.py checks the figures against the built
// guide pages.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by
// Chromium (the same engine that printed the tour checklist and the
// who-to-call sheet). No form, no script, no tracking pixel. Its links to the
// guides carry the ref tag REF so visits from the printed sheet can be
// counted the way the site already counts ?ref= visits; the tour line is the
// tour checklist's own sentence and goes to the homepage's tour-request
// address with the sheet's own tag REF (15 Dec 2026, ACQ-1085).
//
// Usage: node tools/planner_sheet.mjs [--html out.html]
// Writes _dist/downloads/senior-living-planner.pdf.
// Test:  python3 tools/test_planner_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "senior-living-planner.pdf");
export const CHECKED = "4 December 2026";
export const REF = "sheet-plan";
const SITE = "https://evanstonseniorcareguide.com";
const guide = (slug) => `${SITE}/guides/${slug}/?ref=${REF}`;
// 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries
// this sheet's own tag, so a tour request that starts from the printed sheet is
// counted under REF instead of "direct". Same form address otherwise.
export const TOUR_URI = `${SITE}/?ref=${REF}&tour=form#plan-visit`;
// The tour checklist's own line (tools/tour_line_checklist_pdf.py), word for word.
export const TOUR_LINE = "Want a tour of Westminster Place, where the author works? Ask online.";

// [heading, [[lead, text]], [[guide slug, guide title]]]
export const SECTIONS = [
  ["1. Which kind of setting?", [
    ["Independent living", "Housing with services, not care. Our guide found no Illinois state care-license category for it, so ask any community exactly what it is licensed as."],
    ["Assisted living", "Daily help with bathing, dressing and medication, in a resident’s own apartment. Licensed by the Illinois Department of Public Health."],
    ["Memory care", "Usually a secured setting with dementia-trained staff, where the question is safety rather than help."],
    ["Skilled nursing", "Licensed nursing care around the clock. Short-term rehabilitation after a hospital stay is often delivered in a skilled nursing setting, with going home as the goal."],
  ], [["levels-of-senior-care-explained", "Assisted living, memory care, skilled nursing and rehab"],
      ["independent-living-evanston", "Independent living, explained"]]],
  ["2. What does it cost?", [
    ["Assisted living", "Illinois median $6,219 a month for a private one-bedroom unit, private pay (CareScout 2025 Cost of Care Survey). A statewide figure, not an Evanston one, and not a quote. Medicare does not cover it."],
    ["Nursing home", "Illinois median $8,304 a month semi-private, $9,216 private (same survey)."],
    ["No median", "The CareScout 2025 Cost of Care Survey gives no Illinois median for memory care or independent living; ask for the figure in writing."],
    ["If paying privately is not realistic", "Illinois runs a Medicaid program, the Supportive Living Program, for people 65 or older, or 22 to 64 with a physical disability, who would otherwise need nursing home care. For a resident who qualifies for Medicaid it pays the rest of the cost of care after the resident’s own share: most residents pay a state-set room and board charge and also a share of the cost of care calculated from their income (any excess savings count too), and keep $120 a month for personal needs. It is not the same as private-pay assisted living, and not every community participates."],
    ["Four costs that surprise families", "A one-time community fee; care levels billed on top of the base rate; a second-occupant fee; the annual increase (ask what the rate rose by in each of the last three years)."],
  ], [["assisted-living-cost-illinois", "What assisted living actually costs"],
      ["levels-of-senior-care-explained", "Levels of care"],
      ["illinois-supportive-living-program", "Supportive Living, explained"]]],
  ["3. Monthly rent, or an entrance fee?", [
    ["Rental", "A rental community with no entrance fee falls outside Illinois’ Life Care Facilities Act."],
    ["Life care contract", "An entrance fee paired with personal, nursing or medical care for life, or for more than a year. The community needs a permit from the Illinois Department of Public Health, must give you a statement of its finances before you pay, and must let you cancel within 14 days for a full refund. The 14 days begin on the first full calendar day after the last of: signing the contract, paying a first deposit or application fee, or receiving the financial disclosure. No one can be required to move in before the 14 days end."],
    ["Refundable life care contract", "Since 1 January 2025, before you sign a refundable life care contract or pay anything, the community must give you a paper notice showing how long its refunds have taken, which you sign before the contract. The Life Care Facilities Act sets no deadline for paying a refund: the amount and the date are whatever your contract says."],
  ], [["illinois-life-plan-contracts", "Life Plan contracts and entrance fees"]]],
  ["4. Get these answers in writing", [
    ["The price", "The base rate and what it includes; the care level your parent was assessed at and what it adds each month; services charged separately; any move-in or community fee and whether part is refundable; what a second person pays."],
    ["The care and the bill", "When the written care plan is written, and whether its services match the quote; whether each statement will be itemized."],
    ["Later", "How much notice before a rate goes up (Illinois licensed assisted living must give at least 30 days’ written notice of a fee change, except an increase for a resident whose service needs change, as documented in the service plan); who decides a move to a higher care level; what happens if your parent’s needs grow beyond what the community can provide."],
  ], [["assisted-living-quote-checklist-illinois", "Is this assisted living quote complete?"]]],
  ["5. What sets the pace of an assisted living move", [
    ["No set number of days", "Illinois rules set what must happen first: the community must be able to serve your parent; a comprehensive assessment by a physician, a physician assistant or an advanced practice registered nurse, completed no more than 120 days before admission and reflecting your parent’s condition at the time of admission (the resident or their representative is responsible for having it done); a written service plan; a contract."],
  ], [["how-long-to-move-into-assisted-living-illinois", "How long does it take to move into assisted living?"]]],
];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export function html() {
  const sections = SECTIONS.map(([h, rows, guides]) => `
    <section><h2>${esc(h)}</h2>
    ${rows.map(([lead, text]) => `<p><b>${esc(lead)}.</b> ${esc(text)}</p>`).join("")}
    <p class="more">Full guide: ${guides.map(([slug, t]) => `<a href="${guide(slug)}">${esc(t)}</a>`).join(" · ")}</p>
    </section>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>Planning a Move to Senior Living: A One-Page Planner</title>
<style>
@page { size: Letter; margin: 0.45in 0.5in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 8.9pt; line-height: 1.26; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 17pt; line-height: 1.15; margin: 0 0 3pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 4pt; color: #3c4a55; }
.cols { column-count: 2; column-gap: 18pt; }
section { break-inside: avoid; margin: 0 0 5pt; }
h2 { font-weight: 600; font-size: 9pt; letter-spacing: .05em; color: #8a5a12; margin: 4pt 0 2pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
p { margin: 0 0 2.5pt; }
b { font-weight: 600; color: #12324a; }
.more { font-size: 7.9pt; color: #44525c; }
.more a { text-decoration: underline; text-underline-offset: 2px; }
.foot { margin-top: 8pt; border-top: 2px solid #12324a; padding-top: 5pt; font-size: 7.9pt; color: #44525c; display: flex; gap: 16pt; }
.foot .l { flex: 1; } .foot .r { flex: 1; }
.site { color: #12324a; font-size: 9pt; font-weight: 600; }
.tour { text-decoration: underline; text-underline-offset: 2px; }
</style></head><body>
<h1>Planning a move to senior living: a one-page planner</h1>
<p class="lead">The decisions families work through before a move, in the order they usually come up. Every line repeats what the linked guide says, with its sources there; checked against the guides on ${CHECKED}. Figures and rules change.</p>
<div class="cols">${sections}</div>
<div class="foot">
  <div class="l"><a class="site" href="${guide("assisted-living-cost-illinois")}">evanstonseniorcareguide.com</a><br>
  Free, sourced guides on senior care for families in Evanston and Illinois. Each guide names its sources and the date they were checked.</div>
  <div class="r">Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Not a Westminster Place publication. It ranks no community. Educational only, not legal, financial or medical advice.<br>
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
