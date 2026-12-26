#!/usr/bin/env node
// One-page printable of the guide "Who to call in Evanston when an older
// parent needs help" (/guides/evanston-who-to-call/).
//
// Why (project PJ08, 30 Nov 2026): the offices that meet families at the
// decision point (senior services, social workers, discharge planners,
// congregations) can hand a family a printed sheet of local numbers more
// easily than they can add a link. Every number here is one the guide
// already prints, re-read on each office's own page on CHECKED; the
// sheet adds no office, number or advice the guide does not have.
//
// What it is: a US Letter, one-page PDF, built from the HTML below by
// Chromium (the same engine that printed the tour checklist). No form,
// no script, no tracking pixel. Its link to the guide carries the
// ref tag REF so visits from the printed sheet can be counted the way
// the site already counts ?ref= visits; the tour line is the checklist's
// own sentence and goes to the homepage's own tour-request address with
// the sheet's own tag REF (15 Dec 2026, ACQ-1085).
//
// Usage: node tools/who_to_call_sheet.mjs [--html out.html]
// Writes _dist/downloads/evanston-who-to-call.pdf.
// Test:  python3 tools/test_who_to_call_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { goodThrough, LINK_LINE } from "./sheet_dates.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "evanston-who-to-call.pdf");
export const CHECKED = "8 December 2026";
// 15 Dec 2026 (ACQ-1128, reader check C): the caregiver row was read on the
// state list on its own date.
// 25 Dec 2026 (ESCG worker ACQ-1667): the caregiver row and the state's list re-read.
export const CHECKED_CRC = "25 Dec";
// 26 Dec 2026 (ESCG worker ACQ-1817): the sheet says when a desk should fetch
// a new copy (tools/sheet_dates.mjs); the oldest check date counts.
export const GOOD_THROUGH = goodThrough(CHECKED);
export const REF = "sheet-wtc";
const SITE = "https://evanstonseniorcareguide.com";
export const GUIDE_URL = `${SITE}/guides/evanston-who-to-call/?ref=${REF}`;
// 15 Dec 2026 (ACQ-1085, agreed by the supervising session): the tour line carries
// this sheet's own tag, so a tour request that starts from the printed sheet is
// counted under REF instead of "direct". Same form address otherwise.
export const TOUR_URI = `${SITE}/?ref=${REF}&tour=form#plan-visit`;
// The tour checklist's own line (tools/tour_line_checklist_pdf.py), word for word.
export const TOUR_LINE = "Want a tour of Westminster Place, where the author works? Ask online.";

const SRC = {
  svc: ["City of Evanston, Senior Services",
        "https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_services/index.php"],
  ss: ["City of Evanston, Senior Resources list",
       "https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_resources.php"],
  levy: ["City of Evanston, Levy Senior Center",
         "https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/index.php"],
  help: ["Illinois Department on Aging, Senior HelpLine",
         "https://ilaging.illinois.gov/resources/helpline-main.html"],
  aps: ["Illinois Department on Aging, Adult Protective Services",
        "https://ilaging.illinois.gov/programs/adult-protective-services-aps-.html"],
  rep: ["Illinois Department on Aging, Report Abuse",
        "https://ilaging.illinois.gov/protectionadvocacy/abuse-reporting.html"],
  ccp: ["Illinois Department on Aging, Community Care Program",
        "https://ilaging.illinois.gov/programs/ccp.html"],
  omb: ["City of Evanston, Long-Term Care Ombudsman",
        "https://www.cityofevanston.org/departments/health_human_services/ombudsman_unit/index.php"],
  crc: ["Illinois Department on Aging, Family and Caregiver Resource Centers",
        "https://ilaging.illinois.gov/programs/caregiver/crc.html"],
  crc2: ["Illinois Department on Aging, Resource Centers list (suburban Cook)",
         "https://ilaging.illinois.gov/programs/caregiver/crc2.html"],
  nssc: ["North Shore Senior Center, Caregiver Support",
         "https://www.nssc.org/programs/caregiver-support/"],
  pc: ["Progress Center for Independent Living, home page",
       "https://progresscil.org/"],
  pcfaq: ["Progress Center for Independent Living, FAQ",
          "https://progresscil.org/faq/"],
  ea: ["City of Evanston, Emergency Assistance",
       "https://www.cityofevanston.org/departments/health_human_services/human_services/emergency_assistance.php"],
};

// [situation, [[office, number, tel, note, source key]]]
export const ROWS = [
  ["Not sure where to start", [
    ["City of Evanston Senior Services", "847-866-2919", "+18478662919",
     "Knows the local options for older adults; does not provide care itself. aging@cityofevanston.org", ["svc", "ss"]],
    ["Illinois Senior HelpLine", "1-800-252-8966", "+18002528966",
     "Mon–Fri 8:30 a.m.–5:00 p.m. (711 for Illinois Relay). Helps locate services, evaluate needs and connect you with local care coordination, for people 60+ and their caregivers.", "help"],
    ["Levy Senior Center, 300 Dodge Avenue", "847-448-8250", "+18474488250",
     "Programs, events and resources. Office hours Mon–Fri 8:30 a.m.–8 p.m.", "levy"],
  ]],
  ["Someone may be unsafe, abused, neglected or exploited", [
    ["In danger right now", "911", "911", "Call 911 first.", null],
    ["Adult Protective Services Hotline (24 hours)", "1-866-800-1409", "+18668001409",
     "Abuse, neglect, financial exploitation or self-neglect of someone 60+ living in the community. Anyone can report; anonymous reports are accepted.", ["aps", "rep"]],
    ["IDPH Nursing Home Complaint Hotline", "1-800-252-4343", "+18002524343",
     "For someone living in a nursing facility.", "rep"],
    ["HFS Supportive Living Program Complaint Hotline", "1-844-528-8444", "+18445288444",
     "For someone living in a Supportive Living Program setting.", "rep"],
  ]],
  ["A care facility is not treating your parent right", [
    ["Evanston Long-Term Care Ombudsman", "847-448-8696", "+18474488696",
     "Questions about long-term care options and concerns about residents of an Evanston nursing home; for a nursing home outside Evanston, call the same number to be referred. ombudsman@cityofevanston.org", ["svc", "omb"]],
  ]],
  ["Your parent needs help to keep living at home", [
    ["Illinois Senior HelpLine", "1-800-252-8966", "+18002528966",
     "The state’s Community Care Program (in-home services, adult day services, emergency home response) is coordinated by local Care Coordination Units, for people 60+ who meet its eligibility rules. The HelpLine connects you with local care coordination services.", ["ccp", "help"]],
    ["City of Evanston Emergency Assistance", "847-448-8112", "+18474488112",
     "If a bill cannot be paid in an emergency: short-term help for eligible residents facing eviction, a utility shutoff or lack of food; once in 12 months.", "ea"],
    ["Progress Center for Independent Living", "708-209-1500", "+17082091500",
     "A parent with a disability, any age: free services from suburban Cook County’s Center for Independent Living.", ["pc", "pcfaq"]],
  ]],
  ["Help for you, the caregiver", [
    // 15 Dec 2026 (ESCG worker ACQ-1126): the center wrote that the state's
    // listing of its Niles office is not accurate; its Northfield office, from
    // the same state list (crc2, re-read 15 Dec 2026), with the area the list
    // gives it for; AgeOptions from the same list (round 2 after two readers).
    // 15 Dec 2026 (ESCG worker ACQ-1131, owner's yes to nssc.org that day):
    // the center's own Caregiver Support line leads; the state's listings follow.
    ["North Shore Senior Center – Caregiver Support", "847-784-6041", "+18477846041",
     // 25 Dec 2026 (ESCG worker ACQ-1667, decision of the supervising session that day, way (a)):
     // the paper sheet prints the line that is right for an Evanston caregiver and the area
     // agency; the State's other two listings (one the center says is not accurate, one for
     // other townships) are left to the guide's page (nssc and crc2 re-read 25 Dec 2026).
     "Call this line first: respite, counseling, groups. AgeOptions, for all of suburban Cook: 708-383-0258. The State's list shows other numbers; the guide explains them.", ["nssc", "crc2"]],
  ]],
];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

// 15 Dec 2026 (ESCG worker ACQ-1131): a number printed inside a note is a
// tap-to-call link too, so every printed number dials (test_who_to_call_pdf).
const telNote = (s) => esc(s).replace(/\b(\d{3})-(\d{3})-(\d{4})\b/g,
  (m, a, b, c) => `<a href="tel:+1${a}${b}${c}">${m}</a>`);

export function html() {
  const used = [];
  const num = (k) => { if (!used.includes(k)) used.push(k); return used.indexOf(k) + 1; };
  const sections = ROWS.map(([sit, rows]) => `
    <section><h2>${esc(sit)}</h2>
    ${rows.map(([office, n, tel, note, src]) => `
      <div class="row"><div class="who"><b>${esc(office)}</b><br><span class="note">${telNote(note)}</span></div>
      <div class="num"><a href="tel:${tel}">${esc(n)}</a>${src ? `<sup>${[].concat(src).map(num).join(",")}</sup>` : ""}</div></div>`).join("")}
    </section>`).join("");
  const sources = used.map((k, i) => `<li><sup>${i + 1}</sup> <a href="${SRC[k][1]}">${esc(SRC[k][0])}</a></li>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>Who to Call in Evanston When an Older Parent Needs Help</title>
<style>
@page { size: Letter; margin: 0.42in 0.55in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 9.6pt; line-height: 1.22; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 18pt; line-height: 1.15; margin: 0 0 3pt; color: #12324a; letter-spacing: -0.01em; }
.lead { margin: 0 0 4pt; color: #3c4a55; }
h2 { font-weight: 600; font-size: 9.5pt; letter-spacing: .06em; color: #8a5a12; margin: 5pt 0 2pt; border-bottom: 1px solid #d9d2c3; padding-bottom: 2pt; }
.row { display: flex; justify-content: space-between; gap: 14pt; padding: 1.5pt 0; border-bottom: 1px dotted #e2ddd2; break-inside: avoid; }
.row:last-child { border-bottom: 0; }
.who { flex: 1; } .who b, .site { font-weight: 600; }
.note { color: #44525c; font-size: 8.4pt; }
.num { white-space: nowrap; font-size: 12.5pt; font-weight: 600; color: #12324a; min-width: 1.6in; text-align: right; }
.num sup, li sup { font-size: 6.5pt; font-weight: 400; color: #6b7780; margin-left: 2pt; }
.foot { margin-top: 4pt; border-top: 2px solid #12324a; padding-top: 4pt; display: flex; gap: 16pt; font-size: 7.7pt; color: #44525c; }
.foot .l { flex: 1; } .foot .r { flex: 1.15; }
.foot ol { list-style: none; padding: 0; margin: 2pt 0 0; }
.foot li { display: inline; margin: 0 4pt 0 0; }
.site { color: #12324a; font-size: 9pt; }
.dates { display: block; margin: 0 0 3pt; } .dates b, .box b { color: #12324a; }
.box { border: 1px solid #d9d2c3; border-radius: 3pt; padding: 3pt 5pt; margin: 0 0 3pt; }
.tour { text-decoration: underline; text-underline-offset: 2px; }
</style></head><body>
<h1>Who to call in Evanston when an older parent needs help</h1>
<p class="lead">Public offices that handle each situation for an Evanston address. Every number was read on the office&rsquo;s own page on ${CHECKED} (the caregiver row on its page and the state&rsquo;s list, ${CHECKED_CRC} 2026); offices can change them.</p>
${sections}
<div class="foot">
  <div class="l"><div>Sources (checked ${CHECKED}; caregiver row ${CHECKED_CRC}):</div><ol>${sources}</ol></div>
  <div class="r"><a class="site" href="${GUIDE_URL}">evanstonseniorcareguide.com</a><br>
  Free, sourced guides on senior care. The full version of this sheet, &ldquo;Who to call in Evanston,&rdquo; says what each office does, eligibility and the next step.<br>
  <div class="box"><b>Checked on</b> ${CHECKED}. <b>Good through</b> ${GOOD_THROUGH}. ${esc(LINK_LINE)}<br>
  <b>What this is.</b> Every number is from an official public page, the office&rsquo;s own or the Illinois Department on Aging&rsquo;s, dated above. No sign-up needed and nothing sold on this sheet; the tour line below is the only link to a form, and it is optional.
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
