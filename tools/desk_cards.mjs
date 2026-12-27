#!/usr/bin/env node
// Desk cards: one small printable per one-page sheet, to stand at a desk or
// go in a folder's pocket (ESCG worker ACQ-1817, 26 Dec 2026).
//
// Why: the owner, 26 Dec 2026: "Make the resource genuinely valuable enough
// that distributing it makes their own jobs easier." A desk that hands out
// a sheet has to keep a stack printed and current. A card does neither: a
// professional points at it, a family scans its code, and the code opens
// the live page that always carries the current sheet. The card prints the
// question it answers in the family's words (as /for-organizations/ already
// prints it), the code, the guide's address, the sheet's Checked on and
// Good through dates, and a short "What this is" box with the default
// disclosure in full (ops/operator/disclosure-policy.md on the loop branch).
// It names no community and carries no tour line: it leads only to the
// sheet's own guide page, so it is a general printable.
//
// What it is: a 4.25 x 5.5 inch one-page PDF per card (a quarter of a US
// Letter sheet), built from the HTML below by Chromium, as the sheets are.
// No form, no script, no tracking pixel. The code's link carries the card's
// own ref tag (card-...), so visits from a card are counted the way the site
// already counts ?ref= visits (the privacy notice: a tag names the link, for
// example "one sheet"). The QR code is drawn as SVG by the vendored MIT
// library tools/vendor/qrcode-generator-2.0.4.mjs (Kazuhiko Arase).
//
// Usage: node tools/desk_cards.mjs [--html DIR]
// Writes _dist/downloads/desk-card-<name>.pdf for each card in CARDS.
// Test:  python3 tools/test_desk_cards_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import qrcode from "./vendor/qrcode-generator-2.0.4.mjs";
import { goodThrough, LINK_LINE } from "./sheet_dates.mjs";
import * as wtc from "./who_to_call_sheet.mjs";
import * as dc from "./discharge_questions_sheet.mjs";
import * as cap from "./check_a_place_sheet.mjs";

// The tour checklist's check date (see its card below).
export const TOUR_CHECKED = "11 November 2026";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const SITE = "https://evanstonseniorcareguide.com";
export const DEFAULT_LINE = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.";

// name, question (the words /for-organizations/ prints for it), what the
// sheet is, guide slug the code opens (a page that offers the sheet), ref
// tag, checked date, good-through date, what the sheet's contents rest on.
export const CARDS = [
  {
    name: "who-to-call",
    question: "Who do we call first?",
    what: "The offices, local services and statewide hotlines for an Evanston address, on one free page.",
    slug: "evanston-who-to-call",
    ref: "card-wtc",
    sheet: "evanston-who-to-call.pdf",
    checked: wtc.CHECKED,
    good: wtc.GOOD_THROUGH,
    basis: "Every number is read on an official public page, the office\u2019s own or the Illinois Department on Aging\u2019s, and the sheet gives each date.",
  },
  {
    name: "discharge-questions",
    question: "The hospital says Mom can go home, and we don\u2019t think she\u2019s safe.",
    what: "Questions for an Illinois family whose parent may go from the hospital to a nursing home or rehab, to ask before the discharge day, on one free page.",
    // Reader review 26 Dec 2026 (ops/reviews/desk-cards.md, R1): Medicare.gov, Fast appeals.
    extra: "On Medicare in the hospital and think it is too soon? Follow the Important Message from Medicare no later than the scheduled discharge day. In a Medicare Advantage plan, you can also ask the plan for an appeal, but different rules apply.",
    slug: "hospital-discharge-who-to-call-evanston",
    ref: "card-dc",
    sheet: "hospital-discharge-questions.pdf",
    checked: dc.CHECKED,
    good: dc.GOOD_THROUGH,
    basis: "Every line is taken from one of the site\u2019s dated guides, each citing its official sources.",
  },
  // 26 Dec 2026 (ESCG worker ACQ-1826): the sheet "How to check a nursing home
  // or assisted living yourself". Its guide offers the sheet (build-guides.py,
  // CHECK_A_PLACE_SHEET). The card for /senior-living-evanston/ is not built
  // here: it is the owner's decision (the page may come to name communities).
  {
    name: "check-a-place",
    question: "Which place is good?",
    what: "Where an Illinois nursing home\u2019s or assisted living\u2019s public record is and how to read it, on one free page. It names no place and recommends none.",
    slug: "check-illinois-inspection-records",
    ref: "card-check",
    sheet: "check-a-place-yourself.pdf",
    checked: cap.CHECKED,
    good: cap.GOOD_THROUGH,
    basis: "Every line is taken from one of the site\u2019s dated guides, each citing its official sources.",
  },
  // 27 Dec 2026 (ESCG worker ACQ-1854): the tour checklist
  // (senior-living-tour-checklist.pdf). Since #569 its footer is the default
  // line, with no tour line and no tour link, so its card is a general
  // printable. The code opens a general guide that offers the checklist
  // (build-guides.py, TOUR_CHECKLIST), never the home page's tour section.
  // Checked on: the checklist's own footer says "Checked November 2026"; the
  // file was made on 11 November 2026 (its PDF creation date, and the date
  // build-guides.py gives the approved PDF), so the card uses that day.
  {
    name: "tour-checklist",
    question: "We\u2019re touring senior living. What do we ask?",
    what: "One page of questions to ask at every community you tour, with a column for each of up to three, so the answers can be compared side by side. It names no community and ranks none.",
    slug: "assisted-living-cost-illinois",
    ref: "card-tour",
    sheet: "senior-living-tour-checklist.pdf",
    checked: TOUR_CHECKED,
    good: goodThrough(TOUR_CHECKED),
    basis: "Its questions follow the site\u2019s dated guides, each citing its official sources.",
  },
];
export const cardUrl = (c) => `${SITE}/guides/${c.slug}/?ref=${c.ref}`;
export const cardOut = (c) => join(ROOT, "_dist", "downloads", `desk-card-${c.name}.pdf`);

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export function qrSvg(text) {
  const q = qrcode(0, "M");
  q.addData(text);
  q.make();
  const n = q.getModuleCount(), quiet = 4, size = n + 2 * quiet;
  let d = "";
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++)
    if (q.isDark(r, c)) d += `M${c + quiet},${r + quiet}h1v1h-1z`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${size} ${size}" shape-rendering="crispEdges" role="img" aria-label="QR code: ${esc(text)}"><rect width="${size}" height="${size}" fill="#fff"/><path d="${d}" fill="#12324a"/></svg>`;
}

export function html(c) {
  const url = cardUrl(c);
  const shown = url.replace(/^https:\/\//, "").replace(/\?.*$/, "");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>${esc(c.question)} (desk card, Evanston Senior Care Guide)</title>
<style>
@page { size: 4.25in 5.5in; margin: 0.3in 0.32in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 8.6pt; line-height: 1.28; margin: 0; }
a { color: inherit; text-decoration: none; }
.brand { font-weight: 600; font-size: 8pt; letter-spacing: .06em; color: #8a5a12; text-transform: uppercase; margin: 0 0 6pt; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 17pt; line-height: 1.15; margin: 0 0 5pt; color: #12324a; }
.long h1 { font-size: 14pt; } .long .extra { font-size: 7.6pt; } .long .box { padding: 4pt 6pt; } .long .what { font-size: 8.6pt; margin-bottom: 6pt; } .long .code svg { width: 1.25in; height: 1.25in; } .long .code { margin-bottom: 6pt; }
.extra { margin: -4pt 0 8pt; font-size: 8pt; color: #3c4a55; }
.what { margin: 0 0 8pt; color: #3c4a55; font-size: 9.4pt; }
.code { display: flex; gap: 10pt; align-items: center; margin: 0 0 8pt; }
.code svg { width: 1.45in; height: 1.45in; flex: none; }
.code .t { font-size: 9pt; }
.site { font-weight: 600; color: #12324a; }
.dates { margin: 0 0 7pt; font-size: 8.4pt; }
.dates b { color: #12324a; }
.box { border: 1px solid #d9d2c3; border-radius: 4pt; padding: 5pt 7pt; font-size: 7.6pt; color: #44525c; }
.box h2 { font-size: 7.6pt; letter-spacing: .06em; text-transform: uppercase; margin: 0 0 2pt; color: #8a5a12; }
.box p { margin: 0 0 2pt; }
</style></head><body${c.extra ? ' class="long"' : ""}>
<p class="brand">Evanston Senior Care Guide</p>
<h1>${esc(c.question)}</h1>
<p class="what">${esc(c.what)}</p>${c.extra ? `
<p class="extra">${esc(c.extra)}</p>` : ""}
<div class="code"><a href="${url}">${qrSvg(url)}</a>
<div class="t">Scan to open the guide and its current one-page sheet, or type<br><a class="site" href="${url}">${esc(shown).replace(/\//g, "/<wbr>")}</a></div></div>
<p class="dates"><b>Checked on</b> ${esc(c.checked)}. <b>Good through</b> ${esc(c.good)}. ${esc(LINK_LINE)}</p>
<div class="box"><h2>What this is</h2>
<p>${esc(c.basis)} No sign-up needed. Educational only, not legal or medical advice.</p>
<p>${esc(DEFAULT_LINE)}</p></div>
</body></html>`;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const i = process.argv.indexOf("--html");
  const { chromium } = createRequire(import.meta.url)("playwright");
  const browser = await chromium.launch();
  for (const c of CARDS) {
    const doc = html(c);
    if (i > 0) writeFileSync(join(process.argv[i + 1], `desk-card-${c.name}.html`), doc);
    const out = cardOut(c);
    mkdirSync(dirname(out), { recursive: true });
    const page = await browser.newPage();
    await page.setContent(doc, { waitUntil: "networkidle" });
    await page.evaluate(() => document.fonts.ready);
    const ok = await page.evaluate(() => ["600 12px Fraunces", "400 12px Inter", "600 12px Inter"].every((f) => document.fonts.check(f)));
    if (!ok) { await browser.close(); console.error("web fonts did not load; not writing " + out); process.exit(1); }
    await page.pdf({ path: out, width: "4.25in", height: "5.5in", printBackground: true, preferCSSPageSize: true, tagged: true });
    await page.close();
    console.log("wrote " + out);
  }
  await browser.close();
}
