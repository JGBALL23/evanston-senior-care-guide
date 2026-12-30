// PROTOTYPE v2 (supervising session, 30 Dec 2026): the short note and the attached list for a request for help.
// Every fact comes from the site's own generator (netlify/functions/help-answer.mjs): this file only chooses what the
// note says first and lays the answer out as a document: a one-page summary, a page of addresses and State records,
// then the complete answer word for word. It ranks and recommends nothing.
// Usage: node note.mjs '<json request>' <outdir> [--pdf]     request: {care, towns, when, budget, pay, followUp}
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
const REPO = process.env.ESCG_REPO || "/home/claude/evanston-senior-care-guide";
const A = await import(REPO + "/netlify/functions/help-answer.mjs");
const { PLACES } = await import(REPO + "/netlify/functions/help-places.mjs");
const { CARE, TOWNS, join, words } = A;

export const LIMITS = { min: 50, max: 80 };   // words of the note before the signature
const NUM = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"];
const num = (n) => (n <= 12 ? NUM[n] : String(n));
const cap = (s) => s[0].toUpperCase() + s.slice(1);
const an = (w) => (/^[aeiou]/i.test(w || "") ? "an" : "a");
export const count = (t) => t.trim().split(/\s+/).filter(Boolean).length;
const rec = (name) => PLACES.find((p) => p.name === name) || {};
const own = (name) => name === "Westminster Place" || !!rec(name).same_operator;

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
  memory: ["Looking into memory care is a lot to take on, so here is the short version.", "Looking into memory care is a lot to take on."],
  assisted: ["Looking into assisted living is a lot to take on, so here is the short version.", "Looking into assisted living is a lot to take on."],
  unsure: ["Not knowing yet which kind of care fits is normal, so here is the short version.", "Not knowing yet which kind of care fits is normal."]
};
const ASK = {
  now: "Are you working toward a date, such as a hospital discharge? Reply and I'll tell you what to ask first.",
  soon: "Is there a date you are working toward? Reply and I'll tell you what to ask first.",
  later: "Is this for a change at home, or planning ahead? Reply and I'll point you to what matters first.",
  learning: "Which would help more: what care costs, or what to look for on a first visit? Reply and I'll send the short answer."
};

export function build(req, today) {
  const made = A.answer(PLACES, req, today), secs = made.secs, n = made.count;
  const towns = [...new Set(req.towns)].sort(), all = towns.length === TOWNS.length;
  const mail = secs.filter((s) => s.mail), fine = mail.filter((s) => s.lines).map((s) => s.lines[0]), sign = mail.find((s) => s.sign).sign;
  const reply = secs.filter((s) => !s.mail && !s.h && s.lines && /reply DELETE/.test(s.lines[0])).map((s) => s.lines[0])[0];
  const listed = secs.filter((s) => s.places).flatMap((s) => s.places.map((p) => ({ town: s.h, ...p })));
  const sheltered = listed.some((p) => rec(p.name).kind === "sheltered");
  const m = secs[0].lines[0].match(/The State's record shows (\d+|no) (.+?) there\./), what0 = m ? m[2] : "licensed places";
  const groups = priceGroups(secs), band = !!A.BUDGET[req.budget];
  const body = (form) => {
    const where = all ? "the 17 towns this guide covers" : (towns.length <= 2 || (form.towns && towns.length <= 4) ? join(towns) : `the ${num(towns.length)} towns you chose`);
    const s = [ACK[req.care][form.ack ? 0 : 1]];
    if (!n) {
      const kind = what0.replace(/^places/, "place").replace(/^licensed places/, "licensed place");
      const others = TOWNS.filter((t) => !towns.includes(t) && PLACES.some((p) => p.town === t && A.fits(p, req.care)));
      s.push(`The State's record shows no ${kind} in ${where}.`);
      s.push(others.length ? `It does show ${others.length === 1 ? "one" : "them"} in ${num(others.length)} of the other towns this guide covers, and the attached page names ${others.length === 1 ? "that town" : "those towns"}.` : "The attached page says what the record does show.");
      s.push(others.length ? `Would ${others.length === 1 ? "that town" : "one of those towns"} work for you? Reply with ${others.length === 1 ? "a yes" : "it"} and I'll send that list.` : "Is there a town outside these that would work for you? Reply with it and I'll say what the record shows there.");
      return s;
    }
    const com = n === 1 ? "community" : "communities";
    const what = req.care === "memory" ? `state-licensed ${com} with a memory care program`
      : req.care === "assisted" ? `${com} licensed for assisted living${sheltered ? " or sheltered care" : ""}`
      : `${com} licensed for assisted living${sheltered ? ", sheltered care" : ""} or memory care`;
    s.push(n === 1 ? `The attached page has the one ${what} in ${where}, with its phone number, price and State record.`
      : `The attached list has all ${n} ${what} in ${where}, with phone numbers you can tap.`);
    const named = (xs) => join(xs.map((x) => `${x.name} (from ${x.from})`)), posts = (k) => (k === 1 ? "posts" : "post");
    if (req.care !== "unsure" && band) {
      const pick = (w) => groups.filter((g) => g.where === w).flatMap((g) => g.items), inside = pick("inside"), below = pick("below"), above = pick("above");
      if (n === 1) s.push(inside.length ? "Its starting price is inside your range." : below.length ? "Its starting price is below your range." : above.length ? "Its starting price is above your range." : `It posts no ${CARE[req.care]} price online, so that is the first thing to ask.`);
      else if (inside.length && inside.length <= 2 && form.names && !inside.some((x) => own(x.name))) s.push(`${cap(num(inside.length))} ${posts(inside.length)} a starting price inside your range: ${named(inside)}.`);
      else if (inside.length) s.push(`${cap(num(inside.length))} ${posts(inside.length)} a starting price inside your range.`);
      else if (below.length || above.length) s.push(`None posts a starting price inside your range: ${[below.length ? `${num(below.length)} ${below.length === 1 ? "starts" : "start"} below it` : "", above.length ? `${num(above.length)} ${above.length === 1 ? "starts" : "start"} above it` : ""].filter(Boolean).join(" and ")}.`);
      else s.push(`None posts ${an(CARE[req.care])} ${CARE[req.care]} price online, so that is the first thing to ask.`);
    } else {
      const k = new Set(groups.filter((g) => g.where !== "silent").flatMap((g) => g.items.map((x) => x.name))).size;
      s.push(n === 1 ? (k ? "It posts a starting price." : "It posts no price online, so that is the first thing to ask.")
        : k === n ? "All of them post a starting price." : k ? `${cap(num(k))} of them ${posts(k)} a starting price; the others you will need to ask.` : "None posts a price online, so that is the first thing to ask.");
    }
    s.push(ASK[req.when]);
    return s;
  };
  /* The fullest form that stays inside the limits. */
  let sent = null, used = null;
  for (const form of [{ ack: 1, towns: 1, names: 1 }, { ack: 1, towns: 0, names: 1 }, { ack: 1, towns: 1, names: 0 }, { ack: 1, towns: 0, names: 0 }, { ack: 0, towns: 0, names: 1 }, { ack: 0, towns: 0, names: 0 }]) {
    const b = body(form), w = count("Hello, " + b.join(" "));
    if (w <= LIMITS.max) { sent = b; used = form; break; }
  }
  if (!sent) throw new Error("no form of the note stays inside " + LIMITS.max + " words");
  const lead = "Hello,\n\n" + sent[0] + "\n\n" + sent.slice(1, -1).join(" ") + "\n\n" + sent[sent.length - 1];
  const placeTowns = [...new Set(listed.map((p) => p.town))];
  const area = all ? "Evanston and the North Shore" : towns.length <= 3 ? join(towns) : `${num(towns.length)} towns`;
  const subject = n ? `Your ${CARE[req.care]} list: ${n} ${n === 1 ? "community" : "communities"} in ${area}` : `Your ${CARE[req.care]} request for ${all ? area : join(towns)}`;
  const file = `Your-${req.care === "memory" ? "memory-care" : req.care === "assisted" ? "assisted-living" : "senior-living"}-list-${today}.pdf`;
  const TRUST = "Nothing here is a recommendation, no place pays to be listed, and your request was passed to no community.";
  const text = lead + "\n\n" + sign.join("\n") + "\n\n" + [reply, TRUST].concat(fine).join("\n\n") + "\n";
  return { req, today, made, subject, lead, text, leadWords: count(lead), words: count(text), sign, fine, reply, used, file, groups, trust: TRUST, listed, placeTowns };
}

/* ---------- the document ---------- */
const HERE = path.dirname(new URL(import.meta.url).pathname);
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
    for (const s of mine) { main.push(kinds.length > 1 ? `${cap(s.kind)} from ${s.amt}${s.month ? " a month" : ""}` : (s.month ? `${s.amt} a month to start` : `${s.amt} starting price`)); if (s.note) note.push(cap(s.note) + "."); }
    if (pr.fee) note.push(cap(pr.fee) + ".");
  } else if (pr.loose) { main.push(`${pr.loose.amt}${pr.loose.month ? " a month" : ""} starting price`); note.push("Its page does not say for which kind of care."); }
  else { posted = false; main.push(pr.none || kinds.length > 1 ? "No price posted" : `No ${kinds[0]} price posted`); note.push("Ask for a written quote."); }
  if (pr.tail && posted) note.push(pr.tail + ".");
  let tag = "";
  if (req.care !== "unsure" && A.BUDGET[req.budget]) for (const w of ["below", "inside", "above"]) if (groups.some((g) => g.where === w && g.items.some((x) => x.name === p.name))) tag = (w === "inside" ? "In" : cap(w)) + " range";
  return { main, note: [...new Set(note)], tag, posted };
}

const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const shortDate = (iso) => `${MON[+iso.slice(5, 7) - 1]} ${+iso.slice(8, 10)}, ${iso.slice(0, 4)}`;
export function recordsDate(b) { const d = b.listed.map((p) => rec(p.name).read).filter(Boolean).sort(); return shortDate(d.length ? d[d.length - 1] : b.today); }

function fonts() {
  const out = [];
  for (const [pkg, fam, file, weight] of [["playfair-display", "Playfair Display", "playfair-display-latin-400-normal.woff2", 400], ["dm-sans", "DM Sans", "dm-sans-latin-400-normal.woff2", 400], ["dm-sans", "DM Sans", "dm-sans-latin-700-normal.woff2", 700]]) {
    const f = path.join(HERE, "node_modules", "@fontsource", pkg, "files", file);
    if (fs.existsSync(f)) out.push(`@font-face{font-family:'${fam}';font-weight:${weight};font-style:normal;src:url(data:font/woff2;base64,${fs.readFileSync(f).toString("base64")}) format('woff2')}`);
  }
  return out.join("");   // without the files the system's copy of each font, or the fallback, is used
}

/* One row for each listed place: what the summary table shows. */
export function rows(b) { return b.listed.map((p) => ({ name: p.name, town: p.town, phone: val(p, "Phone"), ...costCell(p, b.req, b.groups) })); }

export function html(b, opt = {}) {
  const { made, req, today, listed } = b, secs = made.secs.filter((s) => !s.mail), n = listed.length;
  const kind = req.care === "unsure" ? "" : CARE[req.care], k = kind ? kind + " " : "";
  const kindTitle = req.care === "memory" ? "Memory care" : req.care === "assisted" ? "Assisted living" : "Assisted living and memory care";
  const towns = [...new Set(req.towns)].sort(), all = towns.length === TOWNS.length, pt = b.placeTowns;
  const reqLine = [CARE[req.care], all ? "all 17 towns" : towns.length <= 3 ? join(towns) : `${towns.length} towns`, A.WHEN[req.when], A.BUDGET[req.budget]].filter(Boolean).join(" · ");
  const cells = rows(b), posted = cells.filter((c) => c.posted).length, band = A.BUDGET[req.budget];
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
    const inside = cells.filter((c) => /^In /.test(c.tag)).length, rest = n - posted;
    let head, sup = "";
    if (n === 1) head = posted ? "This community posts a starting price." : `This community posts no ${k}price online.`;
    else if (band && kind && posted) {
      head = inside ? `${cap(num(inside))} of the ${num(n)} ${inside === 1 ? "posts" : "post"} a starting price inside your range.` : `None of the ${num(n)} posts a starting price inside your range.`;
      sup = rest ? `${cap(num(posted))} ${posted === 1 ? "posts" : "post"} ${an(kind)} ${k}price at all; for the other ${num(rest)} you have to ask. ` : "";
    } else { head = posted ? `We found ${k}starting prices on ${posted === n ? "all " + num(n) : num(posted) + " of the " + num(n)} sites.` : `None of the ${num(n)} posts ${an(kind)} ${k}price online.`; sup = posted && rest ? `For the other ${num(rest)} you have to ask. ` : ""; }
    sup += "Starting prices are not the full cost: ask each for a written monthly total that includes care, plus any fees due before move-in.";
    P.push(`<div class="call"><b>${esc(head)}</b><span>${esc(sup)}</span></div>`);
    const ask = secs.find((s) => s.h === "Ask each one first"), qs = ask ? ask.lines.slice(1).map((t) => t.replace(/^\d+\. /, "")) : [];
    const questions = ask ? `<div class="qb"><h2>Three questions for your first call</h2><ol class="q">${qs.map((t, i) => `<li><span class="qn">0${i + 1}</span><span>${esc(t)}</span></li>`).join("")}</ol><p class="note">${esc(ask.lines[0].replace(/ Three questions by phone save visits:$/, ""))} Want help narrowing this list? Reply to the email it came with.</p></div>` : "";
    const head3 = req.care === "unsure" ? "Starting price posted" : cap(kind) + " cost";
    const row = (c) => `<tr><th scope="row"><span class="nm">${esc(c.name)}</span><span class="tw">${esc(c.town)}</span></th><td><span class="pm${c.posted ? " y" : ""}">${c.main.map(esc).join("<br>")}${c.tag ? ` <span class="tg">${esc(c.tag)}</span>` : ""}</span><span class="pn">${esc(c.note.join(" "))}</span></td><td class="ph"><a href="${tel(c.phone)}">${esc(c.phone)}</a></td></tr>`;
    const table = `<table><colgroup><col class="c1"><col class="c2"><col class="c3"></colgroup><thead><tr><th scope="col">Community</th><th scope="col">${esc(head3)}</th><th scope="col">Phone</th></tr></thead><tbody>${cells.map(row).join("")}</tbody></table>`;
    P.push(n > 7 ? questions + `<h2>All ${n}, by town</h2>` + table : table + questions);
    P.push(`<p class="foot">${discHtml} ${esc(dflt)} Addresses, State records and sources are on the next page.</p>`);
  } else {
    P.push(`<h1>${esc(kindTitle)}: what the State's record shows</h1>`);
    P.push(`<p class="for">Your request: ${esc(reqLine)}</p>`);
    const others = TOWNS.filter((t) => !req.towns.includes(t) && PLACES.some((p) => p.town === t && A.fits(p, req.care)));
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
.gk p{margin:0 0 4pt}.gk a{font-weight:400;word-break:break-word}.fine{break-inside:avoid;margin-top:7pt;padding-top:6pt;border-top:1pt solid #cfd8dc;color:#405b68}`;
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>${esc(b.subject)}</title><meta name="author" content="Evanston Senior Care Guide"><style>${opt.nofonts ? "" : fonts()}${css}</style></head><body>${P.join("\n")}</body></html>`;
}

export async function pdf(b, out) {
  const { chromium } = createRequire(import.meta.url)("playwright");
  const mf = fs.existsSync(path.join(HERE, "mark66.png")) ? path.join(HERE, "mark66.png") : REPO + "/favicon-180.png";
  const mark = "data:image/png;base64," + fs.readFileSync(mf).toString("base64");
  const font = "font-family:'DM Sans',Arial,Helvetica,sans-serif;font-size:8.6pt;font-weight:700;letter-spacing:.4pt;-webkit-print-color-adjust:exact";
  const header = `<div style="width:100%;${font}"><div style="position:fixed;top:0;left:0;right:0;height:8px;background:#00675f"></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin:0 0.62in;padding-top:13px"><span style="color:#00675f;display:flex;align-items:center;gap:8px"><img src="${mark}" style="width:22px;height:22px;border-radius:5px">EVANSTON SENIOR CARE GUIDE</span><span style="color:#405b68">RECORDS &nbsp;/&nbsp; ${recordsDate(b).toUpperCase()}</span></div></div>`;
  const footer = `<div style="width:100%;${font}"><div style="margin:0 0.62in;border-top:1px solid #cfd8dc;padding-top:7px;display:flex;justify-content:space-between"><span style="color:#00675f">Evanston Senior Care Guide</span><span style="color:#405b68"><span class="pageNumber"></span> / <span class="totalPages"></span></span></div></div>`;
  const browser = await chromium.launch(); const page = await browser.newPage();
  await page.setContent(html(b), { waitUntil: "load" }); await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out, format: "Letter", printBackground: true, preferCSSPageSize: true, tagged: true, displayHeaderFooter: true, headerTemplate: header, footerTemplate: footer });
  await browser.close();
}

if (process.argv[1] && process.argv[1].endsWith("note.mjs") && process.argv[2]) {
  const req = JSON.parse(process.argv[2]), outdir = process.argv[3], today = process.env.ESCG_TODAY || new Date().toISOString().slice(0, 10);
  const b = build(req, today); fs.mkdirSync(outdir, { recursive: true });
  fs.writeFileSync(path.join(outdir, "subject.txt"), b.subject + "\n"); fs.writeFileSync(path.join(outdir, "note.txt"), b.text); fs.writeFileSync(path.join(outdir, "list.html"), html(b));
  if (process.argv.includes("--pdf")) await pdf(b, path.join(outdir, b.file));
  console.log(JSON.stringify({ subject: b.subject, leadWords: b.leadWords, words: b.words, before: count(b.made.text), form: b.used, file: b.file, places: b.made.count }));
}
