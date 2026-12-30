// Tests of the short note and the attached document (prototype). ESCG_REPO=/path/to/site NODE_PATH=/opt/npm-tools/node_modules node test.mjs [--pdf]
import fs from "node:fs";
import { execFileSync } from "node:child_process";
import { build, html, pdf, count } from "./note.mjs";
const REPO = process.env.ESCG_REPO || process.cwd();
const A = await import(REPO + "/netlify/functions/help-answer.mjs");
const { PLACES } = await import(REPO + "/netlify/functions/help-places.mjs");
const today = process.env.ESCG_TODAY || "2026-12-29";
const townSets = [["Evanston"], ["Evanston", "Glenview"], ["Deerfield", "Evanston", "Lake Forest", "Morton Grove"], ["Glenview", "Lincolnwood", "Morton Grove", "Northbrook", "Skokie", "Wilmette"], A.TOWNS, ["Bannockburn"], ["Lake Forest"], ["Winnetka", "Kenilworth"]];
const BANNED = /\b(best|top|recommend(ed|s)?|perfect|guarantee[ds]?|ideal|great fit|we chose|our pick|should choose|must|urgent|act now|limited)\b/i;
let n = 0, fails = [], minW = 999, maxW = 0, sumBefore = 0, sumAfter = 0, zero = 0, named = 0, forms = {};
for (const care of Object.keys(A.CARE)) for (const towns of townSets) for (const when of Object.keys(A.WHEN)) for (const budget of Object.keys(A.BUDGET)) for (const followUp of [false, true]) {
  const req = { care, towns, when, budget, pay: ["unsure"], followUp }; let b;
  try { b = build(req, today); } catch (e) { fails.push(["build", JSON.stringify(req), String(e.message).slice(0, 80)]); continue; }
  n++; const id = `${care}/${towns.length}/${when}/${budget}/${followUp}`;
  const w = b.leadWords; minW = Math.min(minW, w); maxW = Math.max(maxW, w); sumBefore += count(b.made.text); sumAfter += b.words; if (!b.made.count) zero++;
  forms[JSON.stringify(b.used)] = (forms[JSON.stringify(b.used)] || 0) + 1;
  if (w < 60 || w > 100) fails.push(["words " + w, id]);
  if ((b.lead.match(/\?/g) || []).length !== 1) fails.push(["questions", id]);
  if (BANNED.test(b.lead)) fails.push(["banned word", id, b.lead.match(BANNED)[0]]);
  // every place and price in the lead stands in the full answer, word for word
  for (const m of b.lead.matchAll(/([A-Z][^.:;]*?) \(from (\$[\d,]+)\)/g)) { named++; const pair = `${m[1].replace(/^.*: /, "").replace(/^and /, "")} (from ${m[2]})`; if (!b.made.text.includes(pair.replace(/^.*(?:, | and )(?=[A-Z])/, ""))) fails.push(["pair not in the answer", id, pair]); }
  if (/Westminster Place/.test(b.lead) || PLACES.filter((p) => p.same_operator).some((p) => b.lead.includes(p.name))) fails.push(["names in the lead a place of the disclosure sentence or one marked same_operator", id]);
  // the count in the lead is the generator's
  if (b.made.count && !new RegExp(`(There are ${b.made.count} |There is one )`).test(b.lead)) fails.push(["count", id]);
  // safeguards in the email itself, word for word
  for (const t of [A.DEFAULT_LINE, A.SAID + " Full disclosure: " + A.SITE + "/sourcing/#disclosure", "read with AI tools", "reply DELETE", "passed to no community", "no place pays to be listed", followUp ? "one more message comes in about two weeks" : "Nothing more is sent unless you reply."]) if (!b.text.includes(t)) fails.push(["missing: " + t.slice(0, 30), id]);
  if (!b.text.trim().endsWith(A.DEFAULT_LINE)) fails.push(["last line", id]);
  // the document holds the whole answer: every line of every section
  const h = html(b).replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/\s+/g, " ");
  for (const sec of b.made.secs) { if (sec.places) { for (const p of sec.places) if (!h.includes(p.name)) fails.push(["place missing in the document", id, p.name]); } else if (sec.lines) for (const l of sec.lines) { const first = l.replace(/https:\/\/\S+/g, " ").replace(/\s+/g, " ").trim().slice(0, 60); if (!h.includes(first)) fails.push(["line missing in the document", id, first]); } }
}
console.log(JSON.stringify({ built: n, failures: fails.length, leadWords: [minW, maxW], averageWordsBefore: Math.round(sumBefore / n), averageWordsAfter: Math.round(sumAfter / n), withNoPlace: zero, pricePairsNamed: named, forms }));
if (fails.length) console.log(JSON.stringify(fails.slice(0, 12)));
if (process.argv.includes("--pdf")) {
  for (const [name, req] of [["one", { care: "assisted", towns: ["Evanston"], when: "now", budget: "5to7", pay: ["own"], followUp: false }], ["wide", { care: "unsure", towns: A.TOWNS, when: "learning", budget: "unsure", pay: ["unsure"], followUp: true }], ["none", { care: "memory", towns: ["Bannockburn"], when: "soon", budget: "u5", pay: ["medicaid"], followUp: false }]]) {
    const b = build(req, today), out = `/tmp/famnote-${name}.pdf`; await pdf(b, out);
    const info = execFileSync("pdfinfo", [out]).toString(), text = execFileSync("pdftotext", ["-layout", out, "-"]).toString().replace(/\s+/g, " ");
    const places = b.made.secs.filter((s) => s.places).flatMap((s) => s.places.map((p) => p.name));
    const miss = places.filter((x) => !text.includes(x.replace(/\s+/g, " ")));
    console.log(JSON.stringify({ pdf: name, pages: +info.match(/Pages:\s+(\d+)/)[1], tagged: /Tagged:\s+yes/.test(info), letter: /612 x 792/.test(info), kb: Math.round(fs.statSync(out).size / 1024), places: places.length, placesMissing: miss.length, trust: text.includes("passed to no community") && text.includes("Nothing here is a recommendation"), disclosure: text.includes("Disclosure: the author of this guide works at Westminster Place"), fonts: execFileSync("pdffonts", [out]).toString().split("\n").slice(2).filter(Boolean).every((l) => /yes\s+(yes|no)\s+(yes|no)\s+\d+/.test(l)) }));
    fs.unlinkSync(out);
  }
}
