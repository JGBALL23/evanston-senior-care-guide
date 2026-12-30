// PROTOTYPE (supervising session, 30 Dec 2026; private table row rectFuIn9aW16E54b): the short note and the attached
// document for a request for help. A reference for the build, not a part of the site. Run it against a checkout of
// main: ESCG_REPO=/path/to/site NODE_PATH=/opt/npm-tools/node_modules node note.mjs '<request json>' outdir --pdf
// Every fact comes from the site's own generator (netlify/functions/help-answer.mjs): this file only chooses what the
// note says first and lays the complete answer out as a document. It ranks and recommends nothing.
// Usage: node note.mjs '<json request>' <outdir> [--pdf]     request: {care, towns, when, budget, pay, followUp}
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
const REPO = process.env.ESCG_REPO || process.cwd();
const A = await import(REPO + "/netlify/functions/help-answer.mjs");
const { PLACES } = await import(REPO + "/netlify/functions/help-places.mjs");
const { CARE, TOWNS, join, words } = A;

const NUM = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"];
const num = (n) => (n <= 12 ? NUM[n] : String(n));
const cap = (s) => s[0].toUpperCase() + s.slice(1);
export const count = (t) => t.trim().split(/\s+/).filter(Boolean).length;

/* The price lines of the answer, read back: [{kind, where: below|inside|above|printed|loose|silent, items: [{name, from}]}] */
function priceGroups(secs) {
  const sec = secs.find((s) => s.h === "Starting prices, as each place prints them");
  if (!sec) return [];
  const out = [];
  for (const l of sec.lines) {
    let m;
    if ((m = l.match(/^(Assisted living|Memory care) starts (below|inside|above) your range: (.*)\.$/))) out.push({ kind: m[1].toLowerCase(), where: m[2], raw: m[3] });
    else if ((m = l.match(/^(Assisted living|Memory care), starting prices: (.*)\.$/))) out.push({ kind: m[1].toLowerCase(), where: "printed", raw: m[2] });
    else if ((m = l.match(/^A starting price printed without saying for which kind of care: (.*)\.$/))) out.push({ kind: "", where: "loose", raw: m[1] });
    else if ((m = l.match(/^No price printed for (assisted living|memory care): (.*)\.$/))) out.push({ kind: m[1], where: "silent", raw: m[2] });
  }
  for (const g of out) {
    if (g.where === "silent") g.items = g.raw.split(/, | and /).map((name) => ({ name }));
    else g.items = [...g.raw.matchAll(/(?:^|, | and )(.+?) \(from (\$[\d,]+)\)/g)].map((x) => ({ name: x[1], from: x[2] }));
  }
  return out;
}

const ACK = {
  memory: "Looking into memory care is a lot to take on, so I'll keep this short.",
  assisted: "Looking into assisted living is a lot to take on, so I'll keep this short.",
  unsure: "Not being sure yet which kind of care fits is normal, so I'll keep this short."
};
const ASK = {
  now: "Is there a date you are working toward, such as a hospital discharge? Reply and I'll tell you what to ask each place first.",
  soon: "Is there a date you are working toward? Reply with it and I'll tell you what to ask each place first.",
  later: "What has you looking now: a change at home, or planning ahead? Reply in a line and I'll point you to what matters first.",
  learning: "What would help most right now: what each kind of care costs, or what to look for on a first visit? Reply with either and I'll send the short answer."
};

export function build(req, today) {
  const made = A.answer(PLACES, req, today), secs = made.secs, n = made.count;
  const towns = [...new Set(req.towns)].sort(), all = towns.length === TOWNS.length;
  const mail = secs.filter((s) => s.mail), fine = mail.filter((s) => s.lines).map((s) => s.lines[0]), sign = mail.find((s) => s.sign).sign;
  const reply = secs.filter((s) => !s.mail && !s.h && s.lines && /reply DELETE/.test(s.lines[0])).map((s) => s.lines[0])[0];
  const m = secs[0].lines[0].match(/The State's record shows (\d+|no) (.+?) there\./);
  const what = m ? m[2] : "licensed places";
  const groups = priceGroups(secs), kinds = req.care === "unsure" ? ["assisted living", "memory care"] : [CARE[req.care]];
  const band = !!A.BUDGET[req.budget];
  const body = (form) => {
    const where = all ? "the 17 towns this guide covers" : (form.towns && towns.length <= 4 ? join(towns) : `the ${num(towns.length)} towns you chose`);
    const s = [ACK[req.care]];
    if (!n) {
      const kind = what.replace(/^places/, "place").replace(/^licensed places/, "licensed place");
      const others = TOWNS.filter((t) => !towns.includes(t) && PLACES.some((p) => p.town === t && A.fits(p, req.care)));
      s.push(`The State's record shows no ${kind} in ${where}.`);
      s.push(others.length ? `It does show ${others.length === 1 ? "one" : "them"} in ${num(others.length)} of the other towns this guide covers, and the attached page names ${others.length === 1 ? "that town" : "those towns"}.` : "The attached page says what the record does show.");
      s.push(others.length ? `Would ${others.length === 1 ? "that town" : "one of those towns"} work for you? Reply with ${others.length === 1 ? "a yes" : "it"} and I'll send that list.` : "Is there a town outside these that would work for you? Reply with it and I'll say what the record shows there.");
      return s;
    }
    const plain = what.replace(/^places? licensed for /, "").replace(/^licensed places? with /, "with ");
    s.push(n === 1 ? `There is one State-licensed place ${/^with /.test(plain) ? plain : "for " + plain} in ${where}.` : `There are ${n} State-licensed places ${/^with /.test(plain) ? plain : "for " + plain} in ${where}.`);
    const named = (xs) => join(xs.map((x) => `${x.name} (from ${x.from})`));
    let priced = false;
    const own = (x) => x.name === "Westminster Place" || PLACES.some((p) => p.name === x.name && p.same_operator);
    if (req.care !== "unsure" && band) {
      const inside = groups.filter((g) => g.where === "inside").flatMap((g) => g.items), below = groups.filter((g) => g.where === "below").flatMap((g) => g.items),
        above = groups.filter((g) => g.where === "above").flatMap((g) => g.items);
      if (inside.length && inside.length <= 3 && form.names && !inside.some(own)) { s.push(`${cap(num(inside.length))} print${inside.length === 1 ? "s" : ""} a starting price (not the total cost) inside the range you gave: ${named(inside)}.`); priced = true; }
      else if (inside.length) s.push(`${cap(num(inside.length))} print${inside.length === 1 ? "s" : ""} a starting price inside the range you gave.`);
      else if (below.length || above.length) s.push(`None prints a starting price inside the range you gave: ${[below.length ? `${num(below.length)} start${below.length === 1 ? "s" : ""} below it` : "", above.length ? `${num(above.length)} start${above.length === 1 ? "s" : ""} above it` : ""].filter(Boolean).join(" and ")}.`);
      else s.push(`None prints a starting price for ${CARE[req.care]}, so that has to be asked.`);
    } else {
      const names = new Set(groups.filter((g) => g.where !== "silent").flatMap((g) => g.items.map((x) => x.name)));
      s.push(names.size ? (band ? `Of these, ${num(names.size)} print${names.size === 1 ? "s" : ""} a starting price; the list sets each against the range you gave.` : `Of these, ${num(names.size)} print${names.size === 1 ? "s" : ""} a starting price; for the others you have to ask.`)
        : "None prints a starting price, so that has to be asked.");
    }
    s.push(n === 1 ? "The attached page has its address, phone, printed price, license and last State inspection." : `The attached list has all ${n}, each with address, phone, printed price, license and last State inspection.`);
    s.push(ASK[req.when]);
    return s;
  };
  /* The fullest form that stays inside 60 to 100 words. */
  let sent = null, used = null;
  for (const form of [{ towns: true, names: true }, { towns: false, names: true }, { towns: true, names: false }, { towns: false, names: false }]) {
    const b = body(form), w = count("Hello, " + b.join(" "));
    if (w <= 100) { sent = b; used = form; break; }
  }
  if (!sent) throw new Error("no form of the note stays inside 100 words");
  const lead = "Hello,\n\n" + sent[0] + "\n\n" + sent.slice(1, -1).join(" ") + "\n\n" + sent[sent.length - 1];
  const area = all ? "Evanston and the North Shore" : join(towns);
  const subject = n ? `Your ${CARE[req.care]} list for ${area} (${n} ${n === 1 ? "place" : "places"})` : `Your ${CARE[req.care]} request for ${area}`;
  const file = "Your-senior-living-list-" + today + ".pdf";
  const TRUST = "Nothing here is a recommendation, no place pays to be listed, and your request was passed to no community.";
  const text = lead + "\n\n" + sign.join("\n") + "\n\n" + [reply, TRUST].concat(fine).join("\n\n") + "\n";
  return { req, today, made, subject, lead, text, leadWords: count(lead), words: count(text), sign, fine, reply, used, file, groups, trust: TRUST };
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
  const chosen = `${cap(CARE[req.care])}; ${b.made.secs && req.towns.length === TOWNS.length ? "all 17 towns" : join([...new Set(req.towns)].sort())}; ${A.WHEN[req.when]}${A.BUDGET[req.budget] ? "; " + A.BUDGET[req.budget] : ""}.`;
  const parts = [];
  parts.push(`<h1>${esc(b.subject.replace(/^Your /, "Your "))}</h1>`);
  parts.push(`<p class="meta">Prepared ${esc(words(today))} by Evanston Senior Care Guide for the choices made on its request page: ${esc(chosen)}</p>`);
  for (const s of secs) {
    if (s.places) { parts.push(`<h2>${esc(s.h)}</h2>` + s.places.map(place).join("")); continue; }
    if (s.h) parts.push(`<h2>${esc(s.h)}</h2>`);
    parts.push(s.lines.map((t) => `<p>${link(t)}</p>`).join(""));
    if (s === secs[0] && !places.length) {
      const others = TOWNS.filter((t) => !req.towns.includes(t) && PLACES.some((p) => p.town === t && A.fits(p, req.care)));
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

if (process.argv[1] && process.argv[1].endsWith("note.mjs") && process.argv[2]) {
  const req = JSON.parse(process.argv[2]), outdir = process.argv[3], today = process.env.ESCG_TODAY || new Date().toISOString().slice(0, 10);
  const b = build(req, today); fs.mkdirSync(outdir, { recursive: true });
  fs.writeFileSync(path.join(outdir, "subject.txt"), b.subject + "\n"); fs.writeFileSync(path.join(outdir, "note.txt"), b.text); fs.writeFileSync(path.join(outdir, "list.html"), html(b));
  if (process.argv.includes("--pdf")) await pdf(b, path.join(outdir, b.file));
  console.log(JSON.stringify({ subject: b.subject, leadWords: b.leadWords, words: b.words, before: count(b.made.text), form: b.used, file: b.file, places: b.made.count }));
}
