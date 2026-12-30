#!/usr/bin/env node
/* The complete answer to a request for help as one document, to attach to the short note (30 Dec 2026, task ACQ-2051;
   the layout of the prototype in ops/proposals/family-note-prototype on the branch ops/operator-state).

   WHAT IT MAKES. From the choices' codes that the mailbox notification carries ("CODES: {...}") and the day of the
   request: the answer of netlify/functions/help-answer.mjs, every section of it, with an at-a-glance table first,
   as a tagged PDF with real text, Letter size, made with Chromium as the price sheet is (tools/price_sheet.mjs). It
   holds the choices made on the form and nothing else of the person who asked: no address, no reference.

   IT REFUSES where the generator refuses: when a record it would use has one reader or is too old (Stop), it writes
   nothing and exits 3, and the answer is made by hand, as the notification says.

   Use, from the repository root:
     node tools/help_list_pdf.mjs '<codes>' [YYYY-MM-DD] [OUTDIR]       (default: today in Chicago, the system's temporary folder)
   It prints the file it wrote and the note's subject. Exit 0 written, 2 the codes are not a request, 3 refused.
*/
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
/* The day passed is the Chicago day of the request, as the notification gives it: the note, its file name and the answer use it. */
import { answer, note, fits, join, words, Stop, TOWNS, CARE, WHEN, BUDGET, PAY } from "../netlify/functions/help-answer.mjs";
import { PLACES } from "../netlify/functions/help-places.mjs";

const cap = (s) => s[0].toUpperCase() + s.slice(1);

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
export function build(req, today) {
  const made = answer(PLACES, req, today), n = note(PLACES, req, today, made);
  const mail = made.secs.filter((s) => s.mail);
  return { req, today, made, subject: n.subject, file: n.file, trust: n.trust || "Nothing here is a recommendation, no place pays to be listed, and your request was passed to no community.",
    fine: mail.filter((s) => s.lines).map((s) => s.lines[0]), sign: mail.find((s) => s.sign).sign, note: n };
}

/* The complete answer as a document: the generator's sections, laid out to be read on a phone or printed. */
const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const link = (t) => esc(t).replace(/https:\/\/[^\s)]+[^\s).,]/g, (u) => `<a href="${u}">${u.replace("https://", "").replace(/\/$/, "")}</a>`);
export function html(b) {
  const { made, req, today } = b, secs = made.secs.filter((s) => !s.mail);
  const places = secs.filter((s) => s.places).flatMap((s) => s.places.map((p) => ({ town: s.h, ...p })));
  const get = (p, k) => (p.lines.find((l) => l.k === k) || { v: "" }).v;
  const short = (v) => { const i = v.indexOf(". "); return i < 0 ? v : v.slice(0, i); };
  const row = (p) => `<tr><th scope="row">${esc(p.name)}</th><td>${esc(p.town)}</td><td>${esc(short(get(p, "Starting price it prints")))}</td><td>${esc(short(get(p, "Licensed for")))}</td><td>${esc(short(get(p, "Last yearly State inspection")))}</td></tr>`;
  const line = (l) => `<div class="l"><dt>${esc(l.k)}</dt><dd>${l.tel ? `<a href="tel:+1${l.v.replace(/\D/g, "")}">${esc(l.v)}</a>` : l.u ? `${l.own ? "" : esc(l.v) + ": "}<a href="${esc(l.u)}">${esc(l.u.replace("https://", "").replace(/\/$/, ""))}</a>` : esc(l.v)}${esc(l.after || "")}</dd></div>`;
  const merged = (p) => {
    const L = p.lines.slice(), at = (k) => L.findIndex((l) => l.k === k), a = at("Address"), ph = at("Phone");
    const out = [];
    for (let i = 0; i < L.length; i++) {
      const l = L[i];
      if (i === a && ph >= 0) { out.push(`<div class="l"><dt>Address, phone</dt><dd>${esc(l.v)} · <a href="tel:+1${L[ph].v.replace(/\D/g, "")}">${esc(L[ph].v)}</a></dd></div>`); continue; }
      if (i === ph && a >= 0) continue;
      if (l.k === "Price read") continue;
      if (l.k === "Starting price it prints") {
        const r = L[at("Price read")];
        const read = r ? (r.u ? ` Read ${esc(r.v)}: <a href="${esc(r.u)}">${esc(r.u.replace("https://", "").replace(/\/$/, ""))}</a>${esc(r.after || "")}.` : ` (${esc(r.v)})`) : "";
        out.push(`<div class="l"><dt>${esc(l.k)}</dt><dd>${esc(l.v)}${/\.$/.test(l.v) ? "" : "."}${read}</dd></div>`); continue;
      }
      out.push(line(l));
    }
    return out.join("");
  };
  const place = (p) => `<section class="place"><h3>${esc(p.name)}</h3><dl>${merged(p)}</dl></section>`;
  const chosen = `${cap(CARE[req.care])}; ${b.made.secs && req.towns.length === TOWNS.length ? "all 17 towns" : join([...new Set(req.towns)].sort())}; ${WHEN[req.when]}${BUDGET[req.budget] ? "; " + BUDGET[req.budget] : ""}.`;
  const parts = [];
  parts.push(`<h1>${esc(b.subject.replace(/^Your /, "Your "))}</h1>`);
  parts.push(`<p class="meta">Prepared ${esc(words(today))} by Evanston Senior Care Guide for the choices made on its request page: ${esc(chosen)}</p>`);
  for (const s of secs) {
    if (s.places) { parts.push(`<h2>${esc(s.h)}</h2>` + s.places.map(place).join("")); continue; }
    if (s.h) parts.push(`<h2>${esc(s.h)}</h2>`);
    parts.push(s.lines.map((t) => `<p>${link(t)}</p>`).join(""));
    if (s === secs[0] && !places.length) {
      const others = TOWNS.filter((t) => !req.towns.includes(t) && PLACES.some((p) => p.town === t && fits(p, req.care)));
      if (others.length) parts.push(`<h2>Towns where the record does show them</h2><p>${esc(join(others))}.</p><p class="small">In alphabetical order, among the 17 towns this guide covers.</p>`);
    }
    if (s === secs[0] && places.length > 1) {
      parts.push(`<h2>At a glance</h2><p class="small">The same facts as in the entries below, by town and in alphabetical order. Nothing here is ranked.</p><table><colgroup><col class="c1"><col class="c2"><col class="c3"><col class="c4"><col class="c5"></colgroup><thead><tr><th scope="col">Place</th><th scope="col">Town</th><th scope="col">Starting price it prints</th><th scope="col">Licensed for</th><th scope="col">Last yearly State inspection</th></tr></thead><tbody>${places.map(row).join("")}</tbody></table>`);
    }
  }
  parts.push(`<div class="fine">${[b.trust].concat(b.fine).map((t) => `<p>${link(t)}</p>`).join("")}<p>${b.sign.map(esc).join("<br>")}</p></div>`);
  const css = `@page{size:Letter;margin:0.6in 0.65in 0.75in}*{box-sizing:border-box}body{font-family:Arial,Helvetica,sans-serif;font-size:11pt;line-height:1.38;color:#111;margin:0}
h1{font-size:19pt;line-height:1.2;margin:0 0 5pt}h2{font-size:14pt;line-height:1.25;margin:14pt 0 4pt;padding-top:6pt;border-top:1.5pt solid #111;break-after:avoid}h3{font-size:12.5pt;margin:0 0 3pt;break-after:avoid}
p{margin:0 0 6pt}.meta,.small{font-size:10pt;color:#333}.place{padding:6pt 0 3pt;border-top:0.75pt solid #999;break-inside:avoid}dl{margin:0}.l{display:flex;gap:8pt;margin:0 0 1.5pt}dt{flex:0 0 25%;font-weight:bold}dd{margin:0;flex:1}
table{width:100%;border-collapse:collapse;font-size:9.5pt;line-height:1.28;margin:3pt 0 6pt;table-layout:fixed}th,td{border:0.75pt solid #888;padding:3pt 4pt;text-align:left;vertical-align:top}thead th{background:#eee}tbody th{font-weight:bold}tr{break-inside:avoid}
col.c1{width:21%}col.c2{width:12%}col.c3{width:31%}col.c4{width:21%}col.c5{width:15%}
a{color:#0b3d91;text-decoration:underline;word-break:break-word}.fine{margin-top:14pt;padding-top:6pt;border-top:1.5pt solid #111;font-size:10pt}`;
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>${esc(b.subject)}</title><meta name="author" content="Evanston Senior Care Guide"><style>${css}</style></head><body>${parts.join("\n")}</body></html>`;
}

export async function pdf(b, out) {
  const { chromium } = createRequire(import.meta.url)("playwright");
  const browser = await chromium.launch(); const page = await browser.newPage();
  await page.setContent(html(b), { waitUntil: "load" });
  await page.pdf({ path: out, format: "Letter", printBackground: true, preferCSSPageSize: true, tagged: true, displayHeaderFooter: true,
    headerTemplate: "<span></span>", footerTemplate: '<div style="font-size:8pt;font-family:Arial,Helvetica,sans-serif;color:#444;width:100%;text-align:center">Evanston Senior Care Guide · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>' });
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
