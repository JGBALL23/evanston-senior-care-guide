/* Offline test of the operator's comparison sheet (tools/help_compare_pdf.mjs, 30 Dec 2026, task ACQ-2071).

   Run:  node tools/test_help_compare.mjs

   Over every pair of places and every set of one to four points: the columns are the places named, in the answer's
   own order; every point named has its row and nothing else; every value is the answer's or the record data's, or
   reads "not published: ask" with its question; nothing ranks or recommends, nothing speaks of openings but the one
   sentence that says no record shows them; the disclosure lines are the list's, with the sentence on the shared
   operator exactly when such a place is a column; nothing of the person is held. Then the refusals, one page as a PDF
   for the widest sheet, and the sheet at a phone's width. Touches no live site and sends nothing. */
import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const A = await import(join(ROOT, "netlify/functions/help-answer.mjs"));
const { PLACES } = await import(join(ROOT, "netlify/functions/help-places.mjs"));
const C = await import(join(ROOT, "tools/help_compare_pdf.mjs"));
const L = await import(join(ROOT, "tools/help_list_pdf.mjs"));
let pass = 0, fail = 0;
function check(name, ok, detail = "") { ok ? pass++ : fail++; console.log(`${ok ? "PASS" : "FAIL"}  ${name.padEnd(74)} ${ok ? "" : detail}`); }

/* 2 Jan 2027 (ESCG worker ACQ-2118): the newest day an entry was read, not the first entry's: the entries of Des Plaines,
   Niles, Norridge and Park Ridge were read on another day than the others, and a day before their read is no "today". */
const day = [...new Set(PLACES.map((p) => p.read))].sort().pop();
const T = PLACES.map((p) => ({ ...p, read_by: ["a", "b"], own_site_by: ["a", "b"], ltc_by: ["a", "b"] }));
const KEYS = Object.keys(C.POINTS);
const sets = [];
for (let m = 1; m < 1 << KEYS.length; m++) { const s = KEYS.filter((_, i) => m & (1 << i)); if (s.length <= 4) sets.push(s); }
const RANKS = /\b(best|top|recommend(ed|s)?|perfect|guarantee[ds]?|ideal|great fit|we chose|our pick|should choose|must|urgent|act now|limited|promise[ds]?|ensure[ds]?|introduc(e|tion)|placement|place you|arrange|winner|better|worse|cheapest|safest)\b/i;
const un = (h) => h.replace(/<style>[\s\S]*?<\/style>/, "").replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/\s+/g, " ");
const own = (name) => !!(T.find((p) => p.name === name) || {}).same_operator;

let n = 0, bad = [];
const pairs = [];
for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) pairs.push([T[i], T[j]]);
for (const [x, y] of pairs) for (const care of ["unsure", "assisted"]) {
  const req = { care, towns: [...new Set([x.town, y.town])].sort(), when: "soon", budget: care === "assisted" ? "5to7" : "unsure", pay: ["own"], followUp: false };
  if (care === "assisted" && !(A.fits(x, "assisted") && A.fits(y, "assisted"))) continue;
  const made = A.answer(T, req, day);
  for (const pts of sets) {
    const id = `${x.name} / ${y.name} / ${care} / ${pts.join(",")}`;
    let s, h;
    try { s = C.sheet(req, [y.name, x.name], pts, day, T); h = C.html(s, { nofonts: true }); } catch (e) { bad.push("build " + id + ": " + e.message); continue; }
    n++;
    const listedOrder = s.b.listed.map((p) => p.name).filter((nm) => nm === x.name || nm === y.name);
    if (JSON.stringify(s.cols.map((p) => p.name)) !== JSON.stringify(listedOrder) || s.cols.length !== 2) bad.push("columns " + id);
    if (JSON.stringify(s.rows.map((r) => r.k)) !== JSON.stringify(KEYS.filter((k) => pts.includes(k)))) bad.push("rows " + id);
    for (const r of s.rows) r.cells.forEach((c, i) => {
      const p = s.cols[i];
      if (c === null) { if (!h.includes(`<td data-place="${p.name.replace(/&/g, "&amp;")}"><span class="m na">${C.NOT_PUBLISHED}</span><span class="s">${C.ASK[r.k]}</span></td>`)) bad.push("not published without its question " + id); return; }
      if (!c.length || c.some((t) => !t || !String(t).trim())) bad.push("an empty value " + id);
      const lines = p.lines.map((l) => l.v).join(" | ");
      if (r.k === "contact" && c.some((t) => !lines.includes(t))) bad.push("contact not the answer's " + id);
      if (r.k === "size" && c[0] !== p.lines.find((l) => l.k === "Licensed for").v) bad.push("size not the answer's " + id);
      if (r.k === "status" && (!lines.includes(c[1]) || (/Probationary here means/.test(lines) !== c.some((t) => /^Probationary here means/.test(t))))) bad.push("license period or its explanation not the answer's " + id);
      if (r.k === "license") { const e = T.find((q) => q.name === p.name); if (!c[0].toLowerCase().startsWith(p.lines.find((l) => l.k === "License").v.split(",")[0]) || !c.includes(`Alzheimer's Special Care Program: ${e.program === "Yes" ? "yes" : "no"}`)) bad.push("license or program not the data's " + id); }
      if (r.k === "price") { const cc = A.costCell(p, req, s.b.groups); if (JSON.stringify(c) !== JSON.stringify([...cc.main, ...(cc.tag ? [cc.tag] : []), ...cc.note])) bad.push("price not the answer's " + id); }
      if (r.k === "inspection") {
        const dated = p.lines.find((l) => l.k === "Last yearly State inspection").v.split(". ")[0];
        if (/\d{4}/.test(dated) ? c[0] !== dated : /\d{4}/.test(c[0]) && !/since/.test(c[0])) bad.push("inspection date not the answer's " + id);
        const rec = C.recordOf(p);
        if (rec && !c.some((t) => t.startsWith(`${rec.r.visits.length} State visit`) || t.startsWith(`${rec.r.visits.length} State visits`))) bad.push("visits not the record page's " + id);
        if (rec && !c.some((t) => /plan of correction/i.test(t))) bad.push("plans of correction missing " + id);
        if (rec) { const plans = rec.r.visits.filter((v) => v.posted.includes("plan")).length; const line = c.find((t) => /plan of correction/i.test(t)) || "";
          if (plans ? ((line.split("plan of correction posted:")[1] || "").match(/\d{4}/g) || []).length !== plans : !/; no plan of correction posted\.$/.test(line)) bad.push("plan dates not the record's " + id); }
      }
    });
    const text = un(h);
    if (RANKS.test(text.replace(/Nothing here is ranked or recommended/g, ""))) bad.push("a ranking word " + id + ": " + text.match(RANKS)[0]);
    if (/\bopening/i.test(text.replace(/no record shows who has an opening/, ""))) bad.push("a word on openings " + id);
    if (!text.includes(A.SAID) || !text.includes(A.DEFAULT_LINE) || !/href="https:\/\/evanstonseniorcareguide\.com\/sourcing\/#disclosure"/.test(h)) bad.push("disclosure lines " + id);
    const sister = /and Westminster Place have the same operator\./.test(text);
    if (sister !== s.cols.some((p) => own(p.name))) bad.push("shared-operator sentence " + id);
    if (/@|\bref(erence)?\b|mailto:/i.test(text)) bad.push("something of the person " + id);
    /* ACQ-2073: with the contact point, each place's phone is one tel: link; without it, there is none. */
    const tels = (h.match(/href="tel:\+1\d{10}"/g) || []).length;
    const phones = s.cols.filter((p) => /\d/.test((p.lines.find((l) => l.k === "Phone") || {}).v || ""));
    if (pts.includes("contact") ? tels !== phones.length || phones.some((p) => !h.includes(`href="tel:+1${p.lines.find((l) => l.k === "Phone").v.replace(/\D/g, "")}"`)) : tels !== 0) bad.push("tel: links " + id);
  }
}
check(`every pair of places (${pairs.length}) and every set of one to four points (${sets.length}): columns, rows, values`, n > 0 && bad.length === 0, `${n} sheets; ` + bad.slice(0, 4).join(" | "));
{ const paged = T.filter((p) => { const a = A.answer(T, { care: "unsure", towns: [p.town], when: "soon", budget: "unsure", pay: ["own"] }, day); const q = a.secs.filter((s) => s.places).flatMap((s) => s.places).find((x) => x.name === p.name); return q && C.recordOf({ town: p.town, ...q }); });
  check("every place with a record page in this repository is found with its visits (Evanston and the other towns)", paged.length >= 20 && paged.some((p) => p.town !== "Evanston") && paged.some((p) => p.name === "Emerald Place"), paged.length + " found"); }
{ const s = C.sheet({ care: "assisted", towns: ["Evanston"], when: "soon", budget: "5to7", pay: ["own"], followUp: false }, T.filter((p) => p.town === "Evanston" && A.fits(p, "assisted")).slice(0, 2).map((p) => p.name), ["contact"], day, T), h = C.html(s, { nofonts: true });
  const css = (h.match(/<style>([\s\S]*?)<\/style>/) || [])[1] || "";
  check("the header's first cell is light on the dark header, and links have the list's style (ACQ-2073)", /thead th\.pt\{color:#fff\}/.test(css) && /(^|\})a\{color:#00675f;font-weight:700;text-decoration:underline/.test(css) && /<a href="https:\/\/evanstonseniorcareguide\.com\/sourcing\/#disclosure">Full disclosure<\/a>/.test(h)); }
check("the fixed list of points has six, each with its question", KEYS.length === 6 && KEYS.every((k) => C.ASK[k] && /^Ask /.test(C.ASK[k])));

/* the refusals */
const req = { care: "assisted", towns: ["Evanston"], when: "soon", budget: "5to7", pay: ["own"], followUp: false };
const ev = A.answer(T, req, day).secs.filter((s) => s.places).flatMap((s) => s.places.map((p) => p.name));
const throws = (f) => { try { f(); return ""; } catch (e) { return e instanceof A.Stop ? "stop" : e.message; } };
check("it refuses one place, six places, no point, five points, a point not on the list, a place not in the answer",
  /2 to 5 places/.test(throws(() => C.sheet(req, [ev[0]], ["price"], day, T)))
  && /2 to 5 places/.test(throws(() => C.sheet({ ...req, towns: A.TOWNS }, T.slice(0, 6).map((p) => p.name), ["price"], day, T)))
  && /1 to 4 points/.test(throws(() => C.sheet(req, ev.slice(0, 2), [], day, T)))
  && /1 to 4 points/.test(throws(() => C.sheet(req, ev.slice(0, 2), KEYS.slice(0, 5), day, T)))
  && /not a point/.test(throws(() => C.sheet(req, ev.slice(0, 2), ["openings"], day, T)))
  && /not a place of this answer/.test(throws(() => C.sheet(req, [ev[0], "Somewhere Else"], ["price"], day, T))));
const one = PLACES.map((p, i) => ({ ...p, read_by: i === 0 ? ["a"] : ["a", "b"], own_site_by: ["a", "b"], ltc_by: ["a", "b"] }));
check("it refuses where the generator refuses (a record with one reader)", throws(() => C.sheet({ ...req, towns: [PLACES[0].town] }, ["x", "y"], ["price"], day, one)) === "stop");
check("the codes are checked as the list checks them", /field the form does not have/.test(throws(() => L.request('{"care":"assisted","towns":["Evanston"],"when":"soon","budget":"5to7","pay":["own"],"followUp":false,"email":"a@b.co"}'))));

/* one page, and the phone's width */
let chromium = null; try { ({ chromium } = createRequire(import.meta.url)("playwright")); } catch (e) { chromium = null; }
if (!chromium) console.log("SKIP  the page checks: playwright is not installed here");
else {
  const browser = await chromium.launch();
  /* The widest sheets: the five places whose cells are longest on the four longest points, and a set the release check
     found (release check of ACQ-2071: the first five in the data were not the worst case). */
  const all = { ...req, towns: A.TOWNS, care: "unsure", budget: "unsure" }, P4 = ["price", "status", "inspection", "size"];
  const full = C.sheet(all, T.slice(0, 5).map((p) => p.name), P4, day, T).b.listed;
  const len = (p) => P4.map((k) => (C.cell(k, p, C.sheet(all, [p.name, full.find((q) => q.name !== p.name).name], P4, day, T).b) || [C.ASK[k]]).join(" ").length).reduce((a, x) => a + x, 0);
  const longest = [...full].sort((a, b) => len(b) - len(a)).slice(0, 5).map((p) => p.name);
  const wide = C.sheet(all, longest, P4, day, T);
  const found = C.sheet({ care: "unsure", towns: ["Evanston", "Glenview"], when: "soon", budget: "unsure", pay: ["own"], followUp: false }, ["The Mather", "Trulee Evanston", "Westminster Place", "Emerald Place", "Arbor Terrace Glenview"], P4, day, T);
  /* Every set of four points on the widest five-place sets: the five longest, the sets the release check found. */
  const A5 = ["Emerald Place", "Trulee Evanston", "Arbor Terrace Highland Park", "The Carrington at Lincolnwood", "Vi at The Glen"];
  const B5 = ["Emerald Place", "Lincolnwood Place", "The Carrington at Lincolnwood", "Montclair Senior Living and Memory Care", "The Wellshire Morton Grove"];
  const fours = sets.filter((x) => x.length === 4);
  const fives = [longest, found.cols.map((p) => p.name), A5, B5];
  let printed = 0, over = [], minZoom = 1;
  for (const names of fives) for (const pts of fours) {
    const s = C.sheet(all, names, pts, day, T), page = await browser.newPage();
    await page.setContent(C.html(s), { waitUntil: "load" });
    const z = await C.fit(page, s.cols.length); minZoom = Math.min(minZoom, z);
    const buf = await page.pdf({ format: "Letter", printBackground: true, preferCSSPageSize: true });
    const pages = (buf.toString("latin1").match(/\/Type\s*\/Page\b/g) || []).length; printed++;
    if (pages !== 1 || z <= C.FIT_MIN) over.push(`${names[0]}.. ${pts.join(",")}: ${pages} pages, zoom ${z}`);
    await page.close();
  }
  check(`one page as a PDF: ${fives.length} widest five-place sets on every set of four points, scaled no lower than ${C.FIT_MIN}`, printed === fives.length * fours.length && over.length === 0, `smallest zoom ${minZoom}; ` + over.slice(0, 3).join(" | "));
  { const s = C.sheet(req, ev.slice(0, 2), ["price", "license", "inspection", "contact"], day, T), page = await browser.newPage();
    await page.setContent(C.html(s), { waitUntil: "load" }); const z = await C.fit(page, 2);
    const buf = await page.pdf({ format: "Letter", printBackground: true, preferCSSPageSize: true });
    check("one page as a PDF: two places, four points, at full size", (buf.toString("latin1").match(/\/Type\s*\/Page\b/g) || []).length === 1 && z === 1); await page.close(); }
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true }); const page = await ctx.newPage();
  await page.setContent(C.html(wide), { waitUntil: "load" });
  check("at 390 px nothing is wider than the screen, and each value names its place", await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth
    && [...document.querySelectorAll("td")].every((td) => getComputedStyle(td, "::before").content.length > 2)));
  await browser.close();
}
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
