#!/usr/bin/env node
// One-page printable of the starting prices of assisted living and memory care near Evanston, as each place prints
// them on its own site, for a desk that hands families paper (work order P3 of 28 Dec 2026, private table row
// recczAAau8nywkepd; task ACQ-1983).
//
// What it says: every price line is the line of that place's card on /senior-living-prices/ (tools/build_prices.mjs,
// the same rules), with the day it was read; the sentence that a starting price is not the total cost and the
// questions that get the total are the price page's own; the places that print no care price are counted, and named
// on the page the sheet links. It ranks and recommends nothing. Only the places that print an assisted living or a
// memory care price are named: the places that print none are counted, so the sheet names no place that is the
// author's workplace or has its operator, and carries the default disclosure line alone
// (ops/operator/disclosure-policy.md, section 0, points 1, 4 and 6, on the loop branch). The generator refuses to write a sheet that names
// one of those places.
//
// Dates: "Checked on" is the day the prices were read; "Good through" is one month later (work order P3), so a desk
// knows when to ask for the next one.
//
// What it is: a US Letter, one-page PDF built from the HTML below by Chromium (as the other sheets). No form, no
// script. Its link and QR code open /help/ with the tag REF.
//
// Usage: node tools/price_sheet.mjs [--html out.html]
// Writes _dist/downloads/senior-living-prices-near-evanston.pdf.
// Test:  python3 tools/test_price_sheet_pdf.py

import { createRequire } from "node:module";
import { writeFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { parseDay, fmtDay } from "./sheet_dates.mjs";
import { qrSvg } from "./desk_cards.mjs";
import { TOWNS, sortKey, fits, NOT_TOTAL } from "../netlify/functions/help-answer.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const OUT = join(ROOT, "_dist", "downloads", "senior-living-prices-near-evanston.pdf");
export const REF = "sheet-prices";
const SITE = "https://evanstonseniorcareguide.com";
export const HELP_URL = `${SITE}/help/?ref=${REF}`;
export const PRICES_URL = `${SITE}/senior-living-prices/`;
export const PLACES = JSON.parse(readFileSync(join(ROOT, "data", "help-places.json"), "utf8"));
export const DISCLOSURE = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.";
// Never named on this sheet (see the head of this file).
export const NOT_NAMED = ["Westminster Place", "Lake Forest Place", "Ten Twenty Grove"];

const usd = (n) => "$" + n.toLocaleString("en-US");
// The same words as tools/build_prices.mjs.
export const starting = (x) => `from ${usd(x[0])}${x[2] === "" ? "" : " a month"}${x[1] ? ` (${x[1]})` : ""}`;
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const day = (iso) => { const [y, m, d] = iso.split("-").map(Number); return `${d} ${MONTHS[m - 1]} ${y}`; };

export const ROWS = PLACES.filter((p) => p.price && (p.price.assisted || p.price.memory || p.price.other)).map((p) => {
  const pr = p.price, lines = [];
  if (fits(p, "assisted")) lines.push(["Assisted living", pr.assisted ? starting(pr.assisted) : "no price printed"]);
  if (fits(p, "memory")) lines.push(["Memory care", pr.memory ? starting(pr.memory) : "no price printed"]);
  if (pr.fee) lines.push(["Community service fee", `${usd(pr.fee)} for assisted living and memory care`]);
  if (pr.other) lines.push(["Without naming the kind", `rates starting at ${usd(pr.other)}`]);
  return { name: p.name, town: p.town, lines, read: pr.read || p.read,
    month: ["assisted", "memory"].some((k) => pr[k] && pr[k][2] === "") || !!pr.other };
}).sort((a, b) => (TOWNS.indexOf(a.town) - TOWNS.indexOf(b.town)) || (sortKey(a.name) < sortKey(b.name) ? -1 : 1));
export const SILENT = PLACES.length - ROWS.length;
export const READ = ROWS.map((r) => r.read).sort()[0];
export const CHECKED = day(READ);
const plusMonth = (s) => { const d = parseDay(s); return fmtDay(new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, d.getUTCDate()))); };
export const GOOD_THROUGH = plusMonth(CHECKED);
// The price page's own sentences (tools/build_prices.mjs, section "From a starting price to the total cost").
export const ASK = [
  "Care. Many places charge for help by level, on top of the apartment. Ask for the price with the help needed now, and what the next level costs.",
  "A larger apartment, or a second person. The printed price is usually for the smallest apartment and one person.",
  "One-time fees. Ask what is due before moving in and what comes back.",
  "The next increase. Ask when the price last went up, and by how much.",
];
export const TOTAL_LINE = "Ask each place for the total in writing.";

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export function html() {
  const doc = sheet();
  const named = NOT_NAMED.filter((n) => doc.includes(n));
  if (named.length) throw new Error("the sheet names a place it may not name: " + named.join(", "));
  return doc;
}

function sheet() {
  let town = "";
  const rows = ROWS.map((r) => {
    const head = r.town !== town ? `<tr class="town"><th colspan="2">${esc(r.town)}</th></tr>` : "";
    town = r.town;
    return `${head}<tr><td class="nm">${esc(r.name)}</td><td>${r.lines.map(([k, v]) => `${esc(k)}: ${esc(v)}`).join("; ")}${r.month ? ' <span class="q">Its page does not say &ldquo;a month&rdquo;.</span>' : ""}</td></tr>`;
  }).join("\n");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=block" rel="stylesheet">
<title>Starting Prices of Assisted Living and Memory Care near Evanston</title>
<style>
@page { size: Letter; margin: 0.45in 0.55in; }
* { box-sizing: border-box; }
body { font-family: "Inter", sans-serif; color: #1d2a33; font-size: 8.4pt; line-height: 1.22; margin: 0; }
a { color: inherit; text-decoration: none; }
h1 { font-family: "Fraunces", serif; font-weight: 600; font-size: 17pt; line-height: 1.12; margin: 0 0 3pt; color: #12324a; }
.lead { margin: 0 0 5pt; color: #3c4a55; font-size: 9pt; }
table { width: 100%; border-collapse: collapse; }
td { padding: 1.2pt 4pt; vertical-align: top; border-bottom: 1px solid #ece6da; }
td.nm { width: 36%; font-weight: 600; color: #12324a; }
tr.town th { text-align: left; font-size: 8.4pt; letter-spacing: .06em; color: #8a5a12; padding: 5pt 4pt 1pt; border-bottom: 1px solid #d9d2c3; }
.q { color: #5b6872; }
h2 { font-weight: 600; font-size: 9pt; letter-spacing: .06em; color: #8a5a12; margin: 7pt 0 2pt; }
ul { margin: 0; padding-left: 12pt; } li { margin: 0 0 1pt; }
.foot { display: flex; gap: 10pt; margin-top: 8pt; border-top: 2px solid #12324a; padding-top: 6pt; font-size: 8pt; color: #44525c; }
.foot svg { width: 0.95in; height: 0.95in; flex: none; }
.site { color: #12324a; font-size: 9.4pt; font-weight: 600; }
</style></head><body>
<h1>Starting prices of assisted living and memory care near Evanston</h1>
<p class="lead">As each place prints them on its own site, read on ${CHECKED}. ${esc(NOT_TOTAL)} Nothing here is ranked or recommended, and no place pays to be listed.</p>
<table>
${rows}
</table>
<p class="lead" style="margin-top:4pt">The other ${SILENT} licensed places in the ${TOWNS.length} towns this guide covers print no price for assisted living or memory care, and none without naming the kind. They are named, with the page each was looked for on, at evanstonseniorcareguide.com/senior-living-prices.</p>
<h2>FROM A STARTING PRICE TO THE TOTAL COST</h2>
<ul>${ASK.map((a) => `<li>${esc(a)}</li>`).join("")}</ul>
<p>${esc(TOTAL_LINE)}</p>
<div class="foot">
  ${qrSvg(HELP_URL)}
  <div><a class="site" href="${HELP_URL}">evanstonseniorcareguide.com/help</a><br>
  Every licensed place in ${TOWNS.length} towns that fits the kind of care, the town and the monthly range a family gives, with the State&rsquo;s record and the starting price each prints. Free.<br>
  <b>Checked on</b> ${CHECKED}. <b>Good through</b> ${GOOD_THROUGH}: prices change without notice; ask for the next sheet.<br>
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
  if (!ok) { await browser.close(); console.error("web fonts did not load; not writing the PDF"); process.exit(1); }
  await page.pdf({ path: OUT, format: "Letter", printBackground: true, preferCSSPageSize: true, tagged: true });
  await browser.close();
  console.log("wrote " + OUT);
}
