#!/usr/bin/env node
/* The complete answer to a request for help as one document, to attach to the short note. VERSION 2 (30 Dec 2026, task
   ACQ-2056; the layout of the prototype's version 2 in ops/proposals/family-note-prototype on the branch
   ops/operator-state, after the guide's own two-page sample).

   WHAT IT MAKES. From the choices' codes that the mailbox notification carries ("CODES: {...}") and the day of the
   request: the answer of netlify/functions/help-answer.mjs as a designed document, a tagged PDF with real text, Letter
   size, made with Chromium as the price sheet is (tools/price_sheet.mjs).
   - Page 1, the summary: the title, the count, the request in one line, one tinted finding on posted prices, a table of
     community, cost and a phone number that dials (with a small mark "In range", "Above range" or "Below range" where
     a range was given), the three questions of "Ask each one first", the disclosure sentence (with the site's own
     sentence on the shared operator when a place marked same_operator is listed) and the default line. With more than
     seven places the three questions stand before the table.
   - Then "Addresses and State records": one card for each place (its name linked to its own site, "Price source",
     "State visits" where the guide has a record page, the address, how to find it in the State's lookup, license
     through, last annual inspection, one small line with the rest of its record).
   - Then "Good to know": the rest of the answer word for word (timing, paying, what the list cannot tell, changes and
     deleting, how the answer was made).
   Every fact comes from the generator; nothing is ranked or recommended. It holds the choices made on the form and
   nothing else of the person who asked: no address, no reference. A price wording this file does not know is shown as
   the site words it (and fails the test).

   IT REFUSES where the generator refuses: when a record it would use has one reader or is too old (Stop), it writes
   nothing and exits 3, and the answer is made by hand, as the notification says.

   Use, from the repository root:
     node tools/help_list_pdf.mjs '<codes>' [YYYY-MM-DD] [OUTDIR]       (default: today in Chicago, the system's temporary folder)
   For the typefaces, first: npm i --no-save @fontsource/playfair-display @fontsource/dm-sans (without them the
   fallbacks are used). It prints the file it wrote and the note's subject. Exit 0 written, 2 the codes are not a
   request, 3 refused.
*/
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
/* The day passed is the Chicago day of the request, as the notification gives it: the note, its file name and the answer use it. */
import { answer, note, fits, join, words, Stop, TOWNS, CARE, WHEN, BUDGET, PAY } from "../netlify/functions/help-answer.mjs";
import { PLACES } from "../netlify/functions/help-places.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const NUM = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"];
const num = (n) => (n <= 12 ? NUM[n] : String(n));
const cap = (s) => s[0].toUpperCase() + s.slice(1);
const an = (w) => (/^[aeiou]/i.test(w || "") ? "an" : "a");
const rec = (name) => PLACES.find((p) => p.name === name) || {};

/* The codes, checked against the form's own choices: anything else is not a request. */
export function request(codes) {
  const r = typeof codes === "string" ? JSON.parse(codes) : codes;
  const keys = ["care", "towns", "when", "budget", "pay", "followUp"];
  if (!r || typeof r !== "object" || Object.keys(r).some((k) => !keys.includes(k))) throw new Error("the codes hold a field the form does not have");
  if (!CARE[r.care] || !WHEN[r.when] || !(r.budget in BUDGET)) throw new Error("care, when or budget is not one of the form's choices");
  if (!Array.isArray(r.towns) || !r.towns.length || r.towns.some((t) => !TOWNS.includes(t))) throw new Error("a town is not one of the 17");
  if (!Array.isArray(r.pay) || !r.pay.length || r.pay.some((p) => !PAY.includes(p))) throw new Error("a way of paying is not one of the form's choices");
  return { care: r.care, towns: [...new Set(r.towns)].sort(), when: r.when, budget: r.budget, pay: [...new Set(r.pay)].sort(), followUp: !!r.followUp };
}

/* The note and the answer it rests on, as the document needs them. */
export function build(req, today, places = PLACES) {
  const made = answer(places, req, today), n = note(places, req, today, made);
  return { req, today, made, subject: n.subject, file: n.file, trust: n.trust, fine: n.fine, sign: n.sign, reply: n.reply, groups: n.groups,
    listed: n.listed, placeTowns: n.placeTowns, note: n };
}

/* ---------- the document ---------- */
const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const link = (t) => esc(t).replace(/https:\/\/[^\s)]+[^\s).,]/g, (u) => `<a href="${u}">${u.replace("https://", "").replace(/\/$/, "")}</a>`);
const getl = (p, k) => p.lines.find((l) => l.k === k);
const val = (p, k) => (getl(p, k) || { v: "" }).v;
const tel = (v) => "tel:+1" + v.replace(/\D/g, "");

/* "Starting price it prints", taken apart. `covered` says whether every character of the line was understood. */
export function parsePrice(v) {
  if (v === "none") return { none: true, segs: [], loose: null, fee: "", tail: "", covered: true };
  let depth = 0, cut = -1;
  for (let i = 0; i < v.length - 1; i++) { if (v[i] === "(") depth++; else if (v[i] === ")") depth--; else if (v[i] === "." && v[i + 1] === " " && !depth) { cut = i; break; } }
  const bodyAll = cut < 0 ? v : v.slice(0, cut), tail = cut < 0 ? "" : v.slice(cut + 2);
  const fm = bodyAll.match(/; (a community (?:service )?fee of \$[\d,]+)$/), fee = fm ? fm[1] : "", body = fm ? bodyAll.slice(0, fm.index) : bodyAll;
  const lm = body.match(/^from (\$[\d,]+)( a month)?, without saying for which kind of care$/);
  const segs = lm ? [] : [...body.matchAll(/(assisted living|memory care) from (\$[\d,]+)( a month)?(?: \(([^)]*)\))?/g)].map((m) => ({ kind: m[1], amt: m[2], month: !!m[3], note: m[4] || "" }));
  const back = lm ? body : segs.map((s) => `${s.kind} from ${s.amt}${s.month ? " a month" : ""}${s.note ? ` (${s.note})` : ""}`).join("; ");
  return { none: false, segs, loose: lm ? { amt: lm[1], month: !!lm[2] } : null, fee, tail, covered: back === body && (!!lm || segs.length > 0) };
}

function costCell(p, req, groups) {
  const raw = val(p, "Starting price it prints"), pr = parsePrice(raw), kinds = req.care === "unsure" ? ["assisted living", "memory care"] : [CARE[req.care]];
  if (!pr.covered) return { main: [raw], note: [], tag: "", posted: true };   // a wording this file does not know: shown as the site words it
  const main = [], note = [], mine = pr.segs.filter((s) => kinds.includes(s.kind));
  let posted = true;
  if (mine.length) {
    for (const s of mine) { main.push(kinds.length > 1 ? `${cap(s.kind)} from ${s.amt}${s.month ? " a month" : ""}` : (s.month ? `${s.amt} a month to start` : `${s.amt} starting price`)); if (s.note) note.push(kinds.length > 1 ? `${cap(s.kind)}: ${s.note}.` : cap(s.note) + "."); }
    if (pr.fee) note.push(cap(pr.fee) + ".");
  } else if (pr.loose) { main.push(`${pr.loose.amt}${pr.loose.month ? " a month" : ""} starting price`); note.push("Its page does not say for which kind of care."); }
  else { posted = false; main.push(pr.none || kinds.length > 1 ? "No price posted" : `No ${kinds[0]} price posted`); note.push("Ask for a written quote."); }
  if (pr.tail && posted) note.push(pr.tail + ".");
  let tag = "";
  if (req.care !== "unsure" && BUDGET[req.budget]) for (const w of ["below", "inside", "above"]) if (groups.some((g) => g.where === w && g.items.some((x) => x.name === p.name))) tag = (w === "inside" ? "In" : cap(w)) + " range";
  /* Where two kinds of care are shown, each note names its kind, so a note stays beside its own price (reader check, 30 Dec 2026). */
  const notes = [...new Set(note)];
  return { main, note: notes, tag, posted, mine: mine.length > 0 };
}

const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const shortDate = (iso) => `${MON[+iso.slice(5, 7) - 1]} ${+iso.slice(8, 10)}, ${iso.slice(0, 4)}`;
export function recordsDate(b) { const d = b.listed.map((p) => rec(p.name).read).filter(Boolean).sort(); return d.length ? shortDate(d[d.length - 1]) : ""; }

/* The typefaces of the guide's sample (Playfair Display, DM Sans), from the npm packages @fontsource/playfair-display
   and @fontsource/dm-sans where they are installed (npm i --no-save @fontsource/playfair-display @fontsource/dm-sans,
   or on NODE_PATH), embedded in the document. Without them the system's copy of each font, or the fallback, is used. */
function fonts() {
  const req = createRequire(import.meta.url), out = [];
  for (const [pkg, fam, file, weight] of [["playfair-display", "Playfair Display", "playfair-display-latin-400-normal.woff2", 400], ["dm-sans", "DM Sans", "dm-sans-latin-400-normal.woff2", 400], ["dm-sans", "DM Sans", "dm-sans-latin-700-normal.woff2", 700]]) {
    let f = null; try { f = req.resolve(`@fontsource/${pkg}/files/${file}`); } catch (e) { f = null; }
    if (f && fs.existsSync(f)) out.push(`@font-face{font-family:'${fam}';font-weight:${weight};font-style:normal;src:url(data:font/woff2;base64,${fs.readFileSync(f).toString("base64")}) format('woff2')}`);
  }
  return out.join("");
}
export const fontsFound = () => (fonts().match(/@font-face/g) || []).length;

/* One row for each listed place: what the summary table shows. */
export function rows(b) { return b.listed.map((p) => ({ name: p.name, town: p.town, phone: val(p, "Phone"), ...costCell(p, b.req, b.groups) })); }

export function html(b, opt = {}) {
  const { made, req, today, listed } = b, secs = made.secs.filter((s) => !s.mail), n = listed.length;
  const kind = req.care === "unsure" ? "" : CARE[req.care], k = kind ? kind + " " : "";
  const kindTitle = req.care === "memory" ? "Memory care" : req.care === "assisted" ? "Assisted living" : "Assisted living and memory care";
  const towns = [...new Set(req.towns)].sort(), all = towns.length === TOWNS.length, pt = b.placeTowns;
  const reqLine = [CARE[req.care], all ? "all 17 towns" : towns.length <= 3 ? join(towns) : `${towns.length} towns`, WHEN[req.when], BUDGET[req.budget]].filter(Boolean).join(" · ");
  const cells = rows(b), posted = cells.filter((c) => c.posted).length, band = BUDGET[req.budget];
  const lakeForest = listed.some((p) => rec(p.name).same_operator);
  const disc = b.fine.find((t) => /^Disclosure:/.test(t)) || "", dflt = b.fine.find((t) => /independent educational resource/.test(t)) || "";
  const sameOp = (secs.flatMap((s) => s.lines || []).join(" ").match(/Lake Forest Place and Westminster Place have the same operator\./) || [""])[0];
  const discUrl = (disc.match(/(https:\S+)$/) || [])[1], discHtml = esc(disc.replace(/ Full disclosure: https:\S+$/, "")) + (lakeForest && sameOp ? " " + sameOp : "") + (discUrl ? ` <a href="${discUrl}">Full disclosure</a>.` : "");
  const P = [];
  /* page 1: the summary */
  if (n) {
    P.push(`<h1>${esc(kindTitle + (pt.length <= 3 ? " in " + join(pt) : " on the North Shore"))}</h1>`);
    P.push(`<p class="sub">${esc(cap(num(n)))} ${n === 1 ? "community" : "communities"} in ${esc(num(pt.length))} ${pt.length === 1 ? "town" : "towns"}${n > 1 ? ", listed by town" : ""}. Tap a phone number to call.</p>`);
    P.push(`<p class="for">Your request: ${esc(reqLine)}</p>`);
    /* A price printed without its kind of care is not counted as a price of the kind asked about (release check, 30 Dec 2026). */
    const inside = cells.filter((c) => /^In /.test(c.tag)).length, pk = kind ? cells.filter((c) => c.mine).length : posted;
    let head, sup = "";
    if (n === 1) head = posted ? "This community posts a starting price." : `This community posts no ${k}price online.`;
    else if (band && kind && posted) {
      head = inside ? `${cap(num(inside))} of the ${num(n)} ${inside === 1 ? "posts" : "post"} a starting price inside your range.` : `None of the ${num(n)} posts a starting price inside your range.`;
      sup = !(n - pk) ? "" : pk ? `${cap(num(pk))} ${pk === 1 ? "posts" : "post"} ${an(kind)} ${k}price; for the other ${num(n - pk)} you have to ask. ` : `None posts ${an(kind)} ${k}price, so ask each one. `;
    } else { head = pk ? `We found ${k}starting prices on ${pk === n ? (n === 2 ? "both" : "all " + num(n)) : num(pk) + " of the " + num(n)} sites.` : `None of the ${num(n)} posts ${an(kind)} ${k}price online.`; sup = pk && n - pk ? `For the other ${num(n - pk)} you have to ask. ` : ""; }
    sup += "Starting prices are not the full cost: ask each for a written monthly total that includes care, plus any fees due before move-in.";
    P.push(`<div class="call"><b>${esc(head)}</b><span>${esc(sup)}</span></div>`);
    const ask = secs.find((s) => s.h === "Ask each one first"), qs = ask ? ask.lines.slice(1).map((t) => t.replace(/^\d+\. /, "")) : [];
    const questions = ask ? `<div class="qb"><h2>Three questions for your first call</h2><ol class="q">${qs.map((t, i) => `<li><span class="qn">0${i + 1}</span><span>${esc(t)}</span></li>`).join("")}</ol><p class="note">${esc(ask.lines[0].replace(/ Three questions by phone save visits:$/, ""))} Questions? Reply to the email it came with.</p></div>` : "";
    const head3 = req.care === "unsure" ? "Starting price posted" : cap(kind) + " cost";
    const row = (c) => `<tr><th scope="row"><span class="nm">${esc(c.name)}</span><span class="tw">${esc(c.town)}</span></th><td><span class="pm${c.posted ? " y" : ""}">${c.main.map(esc).join("<br>")}${c.tag ? ` <span class="tg">${esc(c.tag)}</span>` : ""}</span><span class="pn">${esc(c.note.join(" "))}</span></td><td class="ph"><a href="${tel(c.phone)}">${esc(c.phone)}</a></td></tr>`;
    const table = `<table><colgroup><col class="c1"><col class="c2"><col class="c3"></colgroup><thead><tr><th scope="col">Community</th><th scope="col">${esc(head3)}</th><th scope="col">Phone</th></tr></thead><tbody>${cells.map(row).join("")}</tbody></table>`;
    P.push(n > 7 ? questions + `<h2>All ${n}, by town</h2>` + table : table + questions);
    P.push(`<p class="foot">${discHtml} ${esc(dflt)} Addresses, State records and sources are on the next page.</p>`);
  } else {
    P.push(`<h1>${esc(kindTitle)}: what the State's record shows</h1>`);
    P.push(`<p class="for">Your request: ${esc(reqLine)}</p>`);
    const others = TOWNS.filter((t) => !req.towns.includes(t) && PLACES.some((p) => p.town === t && fits(p, req.care)));
    P.push(`<div class="call"><b>${esc((secs[0].lines[0].match(/The State's record shows no .+? there\./) || [secs[0].lines[0]])[0].replace(/ there\.$/, ` in ${all ? "the 17 towns this guide covers" : join(towns)}.`))}</b>${others.length ? `<span>Towns where the record does show them, in alphabetical order among the 17 this guide covers: ${esc(join(others))}.</span>` : ""}</div>`);
    P.push(`<p class="foot">${discHtml} ${esc(dflt)}</p>`);
  }
  /* page 2: addresses and State records */
  if (n) {
    const card = (p, i) => {
      const site = getl(p, "Its own site"), pr = getl(p, "Price read"), rp = getl(p, "Inspection reports"), lic = val(p, "License"), insp = val(p, "Last yearly State inspection");
      const lm = lic.match(/^(assisted living|sheltered care), ([a-z]+), ([A-Z][a-z]+ \d{1,2}, \d{4}) to ([A-Z][a-z]+ \d{1,2}, \d{4})(?:\. (.*))?$/);
      const ii = insp.indexOf(". "), idate = ii < 0 ? insp : insp.slice(0, ii), irest = ii < 0 ? "" : insp.slice(ii + 2);
      const hint = rp && /llcs\.dph\.illinois\.gov/.test(rp.u || "") && (rp.after || "").match(/type "([^"]+)"/);
      const links = [pr && pr.u ? `<a href="${esc(pr.u)}">Price source</a>` : "", rp && /evanstonseniorcareguide\.com/.test(rp.u || "") ? `<a href="${esc(rp.u)}">State visits</a>` : ""].filter(Boolean).join(" &nbsp; ");
      const notes = [lm && lm[5] ? lm[5] + "." : "", irest ? irest + "." : ""].filter(Boolean).join(" ");
      const dot = (s) => (/[.”"]$/.test(s) ? s : s + ".");
      const det = [dot(`Licensed for ${val(p, "Licensed for")}`), val(p, "Also licensed") ? dot(`Also licensed: ${val(p, "Also licensed")}`) : "", val(p, "Also there") ? dot(`Also there: ${val(p, "Also there")}`) : "",
        lm ? `License: ${lm[1]}, ${lm[2]}, ${lm[3]} to ${lm[4]}.` : "", `Price as posted: ${val(p, "Starting price it prints")}${pr && pr.after ? ` (read ${pr.after.replace(/^, /, "")})` : ""}.`].filter(Boolean).join(" ");
      return `<section class="card${i % 2 ? "" : " alt"}"><div class="top"><h3>${site && site.u ? `<a href="${esc(site.u)}">${esc(p.name)}</a>` : esc(p.name)}</h3><span class="links">${links}</span></div>
<p>${esc(val(p, "Address"))}${hint ? ` &nbsp;•&nbsp; Search “${esc(hint[1])}” in the State lookup.` : ""}</p>
<div class="two"><p>${lm ? `${esc(cap(lm[2]))} through ${esc(lm[4])}${lm[1] === "sheltered care" ? " (sheltered care license)" : ""}` : esc(lic)}</p><p>Last annual inspection &nbsp;/&nbsp; ${esc(cap(idate))}</p></div>${notes ? `<p class="more">${esc(notes)}</p>` : ""}<p class="more">${esc(det)}</p></section>`;
    };
    P.push(`<div class="pb"></div><h1>Addresses and State records</h1><p class="sub s2">Tap a community's name for its contact page, or “Price source” for the page its price was read on.</p>
<p class="lk"><a href="https://llcs.dph.illinois.gov/s/facility-lookup">Illinois facility lookup</a> &nbsp;Search by name, then open the inspection reports.</p>${listed.map(card).join("")}`);
  }
  /* good to know: the rest of the answer, word for word */
  const gk = [`<h3>About this list</h3><p>${esc(secs[0].lines[0].replace("Every one of them is below,", "Every one of them is listed here,"))} Prepared ${esc(words(today))} for the choices made on the guide's request page.</p>`];
  for (const s of secs.slice(1)) {
    if (s.places || s.h === "Ask each one first") continue;
    if (s.h === "Starting prices, as each place prints them") {
      const keep = s.lines.filter((l) => !/^(Assisted living|Memory care) starts (below|inside|above) your range: |^(Assisted living|Memory care), starting prices: |^A starting price printed without saying for which kind of care: |^No price printed for /.test(l)).map((l) => l.replace("Question 2 below", "Question 2 on the first page"));
      if (keep.length) gk.push(`<h3>What a starting price is</h3>` + keep.map((t) => `<p>${link(t)}</p>`).join(""));
      continue;
    }
    if (s.h) gk.push(`<h3>${esc(s.h)}</h3>`); else if (/reply DELETE/.test(s.lines[0])) gk.push(`<h3>Changes and deleting</h3>`);
    gk.push(s.lines.map((t) => `<p>${link(t)}</p>`).join(""));
  }
  P.push(`<div class="gkw"><h2>Good to know</h2><div class="gk">${gk.join("\n")}<div class="fine">${b.fine.filter((t) => !/^Disclosure:/.test(t) && !/independent educational resource/.test(t)).map((t) => `<p>${link(t)}</p>`).join("")}</div></div></div>`);
  const css = `@page{size:Letter;margin:0.9in 0.62in 0.78in}*{box-sizing:border-box}
body{font-family:'DM Sans',Arial,Helvetica,sans-serif;font-size:11pt;line-height:1.42;color:#14354a;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:400;font-size:27pt;line-height:1.14;margin:0 0 5pt;color:#14354a}
h2{font-family:'Playfair Display',Georgia,serif;font-weight:400;font-size:18.5pt;line-height:1.2;margin:12pt 0 5pt;break-after:avoid}
p{margin:0 0 6pt}.sub{font-size:12pt;margin:0 0 3pt}.for{font-size:9.6pt;color:#405b68;margin:0 0 9pt}.lk{font-size:10.6pt;margin:7pt 0 9pt}
.call{background:#e5f4ee;border-radius:10pt;padding:10pt 15pt 11pt;margin:0 0 12pt;break-inside:avoid}.call b{display:block;color:#00675f;font-size:13pt;line-height:1.3;margin-bottom:4pt}.call span{display:block;color:#405b68;font-size:10.8pt}
table{width:100%;border-collapse:separate;border-spacing:0;table-layout:fixed}col.c1{width:35%}col.c2{width:43%}col.c3{width:22%}
thead{display:table-header-group}thead th{background:#14354a;color:#fff;font-size:8.6pt;letter-spacing:.5pt;text-transform:uppercase;text-align:left;padding:7pt 11pt;font-weight:700}
thead th:first-child{border-radius:7pt 0 0 7pt}thead th:last-child{border-radius:0 7pt 7pt 0}
tbody th,tbody td{padding:6pt 11pt;vertical-align:top;text-align:left;font-weight:400}tbody tr:nth-child(odd)>*{background:#f0f5f6}tr{break-inside:avoid}
.nm{display:block;font-weight:700;font-size:11.5pt;line-height:1.3}.tw,.pn{display:block;font-size:9.2pt;color:#405b68}.pm{display:block;font-size:11pt;line-height:1.3}.pm.y{font-weight:700}
.tg{display:inline-block;font-size:7.4pt;font-weight:700;color:#00675f;background:#fff;border:.75pt solid #00675f;border-radius:8pt;padding:.5pt 5pt;text-transform:uppercase;letter-spacing:.3pt;white-space:nowrap;vertical-align:1pt;margin-left:3pt}
td.ph{vertical-align:middle;white-space:nowrap;font-size:11.5pt}a{color:#00675f;font-weight:700;text-decoration:underline;text-underline-offset:2pt}
.qb{break-inside:avoid}ol.q{list-style:none;margin:0 0 4pt;padding:0}ol.q li{display:flex;gap:13pt;margin:0 0 3pt}.qn{color:#00675f;font-weight:700;font-size:10pt;padding-top:1pt}
.note,.foot{font-size:9.4pt;color:#405b68}.foot{margin-top:7pt}.pb{break-before:page}
.s2{font-size:11pt}.card{padding:6pt 12pt 5.5pt;border-radius:6pt;break-inside:avoid}.card.alt{background:#f0f5f6}.card .top{display:flex;justify-content:space-between;align-items:baseline;gap:10pt}
.card h3{font-size:12pt;margin:0;font-family:inherit}.card .links{font-size:9.6pt;white-space:nowrap}.card p{margin:2pt 0 0;font-size:10.4pt}.card .two{display:flex;gap:14pt;color:#405b68}.card .two p{flex:1}.card .more{font-size:8.4pt;line-height:1.33;color:#405b68}
.gkw h2{margin-top:11pt}.gk{columns:2;column-gap:26pt;font-size:8.6pt;line-height:1.34}.gk h3{font-size:10.4pt;margin:8pt 0 2pt;break-after:avoid;font-family:inherit}.gk h3:first-child{margin-top:0}
.gk p{margin:0 0 4pt}.gk a{font-weight:400;word-break:break-word}.fine{margin-top:7pt;padding-top:6pt;border-top:1pt solid #cfd8dc;color:#405b68}`;
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>${esc(b.subject)}</title><meta name="author" content="Evanston Senior Care Guide"><style>${opt.nofonts ? "" : fonts()}${css}</style></head><body>${P.join("\n")}</body></html>`;
}

export async function pdf(b, out) {
  const { chromium } = createRequire(import.meta.url)("playwright");
  /* The site's own mark (favicon-180.png), drawn at 22 px in the header. */
  const mark = "data:image/png;base64," + fs.readFileSync(path.join(ROOT, "favicon-180.png")).toString("base64");
  const font = "font-family:'DM Sans',Arial,Helvetica,sans-serif;font-size:8.6pt;font-weight:700;letter-spacing:.4pt;-webkit-print-color-adjust:exact";
  const face = `<style>${fonts()}</style>`;
  const header = `${face}<div style="width:100%;${font}"><div style="position:fixed;top:0;left:0;right:0;height:8px;background:#00675f"></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin:0 0.62in;padding-top:13px"><span style="color:#00675f;display:flex;align-items:center;gap:8px"><img src="${mark}" style="width:22px;height:22px;border-radius:5px">EVANSTON SENIOR CARE GUIDE</span><span style="color:#405b68">${recordsDate(b) ? "RECORDS &nbsp;/&nbsp; " + recordsDate(b).toUpperCase() : ""}</span></div></div>`;
  const footer = `${face}<div style="width:100%;${font}"><div style="margin:0 0.62in;border-top:1px solid #cfd8dc;padding-top:7px;display:flex;justify-content:space-between"><span style="color:#00675f">Evanston Senior Care Guide</span><span style="color:#405b68"><span class="pageNumber"></span> / <span class="totalPages"></span></span></div></div>`;
  const browser = await chromium.launch(); const page = await browser.newPage();
  await page.setContent(html(b), { waitUntil: "load" }); await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out, format: "Letter", printBackground: true, preferCSSPageSize: true, tagged: true, displayHeaderFooter: true, headerTemplate: header, footerTemplate: footer });
  await browser.close();
}


const chicagoToday = () => new Intl.DateTimeFormat("en-CA", { timeZone: "America/Chicago" }).format(new Date());
if (process.argv[1] && process.argv[1].endsWith("help_list_pdf.mjs")) {
  let req;
  try { req = request(process.argv[2]); } catch (e) { console.error("help_list_pdf: " + e.message); process.exit(2); }
  const today = process.argv[3] || chicagoToday(), outdir = process.argv[4] || (await import("node:os")).tmpdir();
  if (!/^\d{4}-\d\d-\d\d$/.test(today)) { console.error("help_list_pdf: the day is YYYY-MM-DD"); process.exit(2); }
  let b;
  try { b = build(req, today); } catch (e) {
    if (e instanceof Stop) { console.error("help_list_pdf: REFUSED, as the generator refuses: " + e.message + ". Nothing was written; make the answer by hand."); process.exit(3); }
    throw e;
  }
  fs.mkdirSync(outdir, { recursive: true });
  const out = path.join(outdir, b.file);
  await pdf(b, out);
  console.log(JSON.stringify({ wrote: out, subject: b.subject, places: b.made.count }));
}
