// Tests of the note and the list (prototype v2): every combination of choices on the request form, against the standard.
import { build, html, count, parsePrice, rows, LIMITS } from "./note.mjs";
const REPO = process.env.ESCG_REPO || "/home/claude/evanston-senior-care-guide";
const A = await import(REPO + "/netlify/functions/help-answer.mjs"); const { PLACES } = await import(REPO + "/netlify/functions/help-places.mjs");
const T = A.TOWNS, sets = [T.slice(), ["Evanston"], ["Deerfield", "Evanston", "Lake Forest", "Morton Grove"], ["Kenilworth"], ["Wilmette"], ["Glenview", "Northbrook", "Highland Park", "Lincolnwood", "Lake Bluff"], ["Skokie", "Winnetka", "Glencoe"], ["Lake Forest", "Lake Bluff"]];
const fail = {}, bad = (k, d) => { (fail[k] = fail[k] || []).push(d); };
const un = (h) => h.replace(/<style>[\s\S]*?<\/style>/, "").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/\s+/g, " ");
let combos = 0, minW = 999, maxW = 0, sumW = 0, sumAll = 0, sumBefore = 0; const forms = {};
for (const p of PLACES) for (const care of ["memory", "assisted", "unsure"]) { const m = A.answer(PLACES, { care, towns: [p.town], when: "soon", budget: "unsure", pay: ["own"], followUp: false }, "2026-12-30"); for (const s of m.secs.filter((s) => s.places)) for (const q of s.places) { const v = q.lines.find((l) => l.k === "Starting price it prints").v; if (!parsePrice(v).covered) bad("price wording not understood", q.name + ": " + v); } }
for (const care of ["memory", "assisted", "unsure"]) for (const when of ["now", "soon", "later", "learning"]) for (const budget of ["u5", "5to7", "7to10", "o10", "unsure"]) for (const pay of [["own"], ["medicaid", "va"]]) for (const towns of sets) {
  combos++; const req = { care, towns, when, budget, pay, followUp: false }, id = [care, when, budget, pay.join("+"), towns.length === 17 ? "all" : towns.join("/")].join(" | ");
  let b; try { b = build(req, "2026-12-30"); } catch (e) { bad("build threw", id + ": " + e.message); continue; }
  const w = b.leadWords; minW = Math.min(minW, w); maxW = Math.max(maxW, w); sumW += w; sumAll += b.words; sumBefore += count(b.made.text); forms[JSON.stringify(b.used)] = (forms[JSON.stringify(b.used)] || 0) + 1;
  if (w < LIMITS.min || w > LIMITS.max) bad("words outside " + LIMITS.min + " to " + LIMITS.max, id + ": " + w);
  if ((b.lead.match(/\?/g) || []).length !== 1) bad("not exactly one question", id);
  if (/\b(best|top|recommend|perfect|ideal|guarantee|finest|excellent|great|should choose|we suggest)\b/i.test(b.lead)) bad("ranking or promising word", id);
  if (/Westminster/.test(b.lead) || PLACES.some((p) => p.same_operator && b.lead.includes(p.name))) bad("names the workplace or its sister place in the note", id);
  for (const m of b.lead.matchAll(/([A-Z][^:(.]*?) \(from (\$[\d,]+)\)/g)) { const nm = m[1].replace(/^.*(: | and )/, ""); if (!b.made.text.includes(`${nm} (from ${m[2]})`)) bad("a named price not in the answer", id + ": " + nm + " " + m[2]); }
  for (const t of [b.reply, b.trust, ...b.fine, ...b.sign]) if (!b.text.includes(t)) bad("a required line missing from the email", id);
  const h = html(b, { nofonts: true }), text = un(h), low = text.toLowerCase(), has = (q) => { q = String(q).replace(/\s+/g, " ").trim(); return !q || low.includes(q.toLowerCase()); }, R = rows(b);
  const GROUP = /^(Assisted living|Memory care) starts (below|inside|above) your range: |^(Assisted living|Memory care), starting prices: |^A starting price printed without saying for which kind of care: |^No price printed for /;
  for (const s of b.made.secs.filter((s) => !s.mail)) {
    for (let t of s.lines || []) {
      if (s.h === "Starting prices, as each place prints them" && GROUP.test(t)) continue;
      t = t.replace("Every one of them is below,", "Every one of them is listed here,").replace("Question 2 below", "Question 2 on the first page").replace(/^\d+\. /, "").replace(/ Three questions by phone save visits:$/, "");
      for (const part of t.split(/https:\/\/[^\s)]+[^\s).,]/)) if (part.trim().length > 3 && !has(part)) bad("a line of the answer missing from the document", id + ": " + part.trim().slice(0, 70));
      for (const u of t.match(/https:\/\/[^\s)]+[^\s).,]/g) || []) if (!h.includes(`href="${u}"`)) bad("a link of the answer missing from the document", id + ": " + u);
    }
    for (const p of s.places || []) {
      if (!has(p.name)) bad("a place missing", id + ": " + p.name);
      for (const l of p.lines) {
        const sentences = String(l.v).split(". ");
        if (["Address", "Starting price it prints", "Licensed for", "Also licensed", "Also there", "License", "Last yearly State inspection"].includes(l.k)) for (const q of sentences) if (!has(q.replace(/\.$/, ""))) bad("a fact of a place missing from the document", id + ": " + p.name + " / " + l.k + " / " + q.slice(0, 50));
        if (l.k === "Phone" && (!has(l.v) || !h.includes(`href="tel:+1${l.v.replace(/\D/g, "")}"`))) bad("a phone or its link missing", id + ": " + p.name);
        if (l.k === "Price read" && !has((l.after || "").replace(/^, /, ""))) bad("the day a price was read is missing", id + ": " + p.name);
        if (l.k === "Inspection reports") { const m = (l.after || "").match(/type "([^"]+)"/); if (m && !text.includes(`Search “${m[1]}”`)) bad("the lookup hint is missing", id + ": " + p.name); }
        if (l.u && !h.includes(`href="${l.u.replace(/&/g, "&amp;")}"`)) bad("a link of a place missing", id + ": " + p.name + " / " + l.k);
      }
    }
  }
  for (const g of b.groups) for (const x of g.items) { const r = R.find((r) => r.name === x.name); if (!r) { bad("a priced place has no row", id + ": " + x.name); continue; }
    if (x.from && !r.main.join(" ").includes(x.from)) bad("a row does not show the posted amount", id + ": " + x.name + " " + x.from);
    if (care !== "unsure" && A.BUDGET[budget] && ["below", "inside", "above"].includes(g.where) && r.tag !== (g.where === "inside" ? "In" : g.where[0].toUpperCase() + g.where.slice(1)) + " range") bad("a row's range tag is wrong", id + ": " + x.name);
    if (care !== "unsure" && g.where === "silent" && r.posted) bad("a row shows a price the answer says is not posted", id + ": " + x.name); }
  if (R.some((r) => r.tag && (care === "unsure" || !A.BUDGET[budget]))) bad("a tag without a range", id);
  for (const t of b.fine) for (const part of t.replace(/ Full disclosure: https:\S+$/, "").split(/https:\/\/\S+/)) if (part.trim().length > 3 && !text.includes(part.replace(/\s+/g, " ").trim())) bad("a required line missing from the document", id);
  if (b.listed.length && !/Three questions for your first call/.test(text)) bad("no questions block", id);
  if (/\ba (assisted|eleven|eight|[aeiou])/i.test(b.lead + " " + text.replace(/a apartment|a opening/g, ""))) bad("a wrong article", id + ": " + ((b.lead + " " + text).match(/\ba (assisted|eleven|eight|[aeiou])\S* \S+/i) || [""])[0]);
  if (b.listed.some((p) => PLACES.find((x) => x.name === p.name).same_operator) !== /works at Westminster Place\. Lake Forest Place and Westminster Place have the same operator\./.test(text)) bad("sister-place sentence wrong", id);
  if (!/Disclosure: the author of this guide works at Westminster Place\./.test(text)) bad("standard disclosure sentence missing from page 1", id);
}
const kinds = Object.keys(fail);
console.log(JSON.stringify({ combos, failures: kinds.reduce((a, k) => a + fail[k].length, 0), leadWords: { min: minW, max: maxW, mean: +(sumW / combos).toFixed(1) }, meanEmailWords: +(sumAll / combos).toFixed(0), meanBefore: +(sumBefore / combos).toFixed(0), forms }));
for (const k of kinds) console.log("FAIL", k, fail[k].length, "| e.g.", fail[k].slice(0, 3).join(" ;; ").slice(0, 400));
