#!/usr/bin/env node
/* THE OPERATOR'S COMPARISON SHEET (30 Dec 2026, task ACQ-2071). For the person who answers the invitation to ask for help
   comparing (OFFER in netlify/functions/help-answer.mjs): one page that sets two to five places of that person's own
   answer side by side on up to four points they named.

   WHAT IT TAKES. The choices' codes that the mailbox notification carries ("CODES: {...}"), the names of two to five
   places from that answer, and one to four points from this fixed list:
     price       posted starting price, and what its page says it covers
     license     kind of license and program
     status      license status and period
     inspection  last annual State inspection, and where the guide has a record page the visits and plans of correction
                 listed there
     size        size (the units on the State's record)
     contact     address and phone
   WHAT IT MAKES. One page in the list's design (tools/help_list_pdf.mjs): the places as columns in the answer's own
   order (town, then name), one row for each point in the order of the list above. Every value comes from the answer
   (help-answer.mjs), the places' entries (help-places.mjs) or the record pages' data (data/evanston-records.json,
   data/town-records.json); a value that is not published reads "not published: ask", with the question to ask.
   Nothing is ranked, marked best or recommended, and nothing is said about openings. The same disclosure lines as the
   list, with the site's sentence on the shared operator when a place marked same_operator is among the columns.
   It holds nothing of the person but the choices and the points named: no address, no name, no reference.
   IT REFUSES where the generator refuses (Stop): nothing is written, exit 3.

   Use, from the repository root:
     node tools/help_compare_pdf.mjs '<codes>' '<name>|<name>[|...]' '<point>,<point>[,...]' [YYYY-MM-DD] [OUTDIR]
   It prints the file it wrote. Exit 0 written, 2 the codes, names or points are not usable, 3 refused.
*/
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { Stop, CARE, costCell, join } from "../netlify/functions/help-answer.mjs";
import { PLACES } from "../netlify/functions/help-places.mjs";
import { request, build, fonts, pdf } from "./help_list_pdf.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const RECORDS = ["data/evanston-records.json", "data/town-records.json"].map((f) => JSON.parse(fs.readFileSync(path.join(ROOT, f), "utf8")));

/* The fixed list of points, in the order the sheet shows them. */
export const POINTS = {
  price: "Posted starting price",
  license: "License and program",
  status: "License status and period",
  inspection: "Last annual State inspection",
  size: "Size on the State's record",
  contact: "Address and phone"
};
/* The question to ask where a value is not published. */
export const ASK = {
  price: "Ask for the monthly starting price and what it includes.",
  license: "Ask which license the apartment you would see is under.",
  status: "Ask for the dates of its current license.",
  inspection: "Ask when its last yearly State inspection was, and for that report.",
  size: "Ask how many apartments it has for the care you need.",
  contact: "Ask for its address and main phone number."
};
export const NOT_PUBLISHED = "not published: ask";
export const LIMITS = { places: [2, 5], points: [1, 4] };

const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const val = (p, k) => ((p.lines.find((l) => l.k === k) || {}).v || "");
const tel = (v) => "tel:+1" + v.replace(/\D/g, "");
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const short = (d) => d.replace(/^([A-Z][a-z]{2})[a-z]* /, "$1 ");
const usDate = (d) => { const m = String(d).match(/^(\d{1,2}) ([A-Z][a-z]+) (\d{4})$/); return m ? `${m[2]} ${+m[1]}, ${m[3]}` : d; };

/* The record page's data for a listed place, found by the link the answer itself gives to its record page. */
export function recordOf(p) {
  const u = (p.lines.find((l) => l.k === "Inspection reports") || {}).u || "";
  const m = u.match(/^https:\/\/evanstonseniorcareguide\.com\/senior-living-[a-z-]+\/([a-z0-9-]+)\/$/);
  if (m) for (const d of RECORDS) { const r = d.places.find((x) => x.slug === m[1]); if (r) return { r, from: d.visits_from, url: u }; }
  /* Outside Evanston the answer links the State's lookup; the guide's record page is the one data/town-records.json
     builds, used only where that page exists in this repository (release check of ACQ-2071). */
  const town = RECORDS[1].places.find((x) => x.name === p.name && p.town === x.town);
  if (town) {
    const dir = `senior-living-${town.town.toLowerCase().replace(/ /g, "-")}/${town.slug}`;
    if (fs.existsSync(path.join(ROOT, dir, "index.html"))) return { r: town, from: RECORDS[1].visits_from, url: `https://evanstonseniorcareguide.com/${dir}/` };
  }
  return null;
}

/* The values of one place on one point: a list of short lines, or null when nothing is published. */
export function cell(point, p, b) {
  const entry = PLACES.find((x) => x.name === p.name) || {};
  if (point === "price") {
    const c = costCell(p, b.req, b.groups);
    if (!c.posted) return null;
    return [...c.main, ...(c.tag ? [c.tag] : []), ...c.note];
  }
  if (point === "license") {
    const lic = val(p, "License"), kind = (lic.match(/^(assisted living|sheltered care)/) || [])[1];
    if (!kind) return null;
    return [`${kind[0].toUpperCase() + kind.slice(1)} license`, entry.program === "Yes" ? "Alzheimer's Special Care Program: yes" : entry.program === "No" ? "Alzheimer's Special Care Program: no" : ""].filter(Boolean);
  }
  if (point === "status") {
    const m = val(p, "License").match(/^(?:assisted living|sheltered care), ([a-z]+), (.+? to [A-Z][a-z]+ \d{1,2}, \d{4})(?:\. (.+))?$/);
    /* The answer's own explanation stays with the status (for example what "probationary" means here). */
    return m ? [m[1][0].toUpperCase() + m[1].slice(1), m[2], ...(m[3] ? [m[3].replace(/\.?$/, ".")] : [])] : null;
  }
  if (point === "inspection") {
    const [last, ...more] = val(p, "Last yearly State inspection").split(". ");
    const out = last && /\d{4}/.test(last) ? [last, ...(more.length ? [more.join(". ").replace(/\.?$/, ".")] : [])] : [];
    const rec = recordOf(p);
    if (rec) {
      const v = rec.r.visits, plans = v.filter((x) => x.posted.includes("plan")).map((x) => usDate(x.ended));
      /* One line, so that five columns still print on one page (release check of ACQ-2071). */
      out.push(`${v.length} State ${v.length === 1 ? "visit" : "visits"} since ${usDate(rec.from)} on the guide's record page; ${plans.length ? `plan of correction posted: ${join(plans.map(short))}` : "no plan of correction posted"}.`);
    }
    return out.length ? out : null;
  }
  if (point === "size") {
    const lf = val(p, "Licensed for");
    return lf ? [lf] : null;
  }
  if (point === "contact") {
    const a = val(p, "Address"), ph = val(p, "Phone");
    return a || ph ? [a, ph].filter(Boolean) : null;
  }
  throw new Error("not a point: " + point);
}

/* The sheet's content, checked: the names must be places of this answer, the points from the fixed list. */
export function sheet(req, names, points, today, places = PLACES) {
  const b = build(req, today, places);
  const uniq = [...new Set(names)], pts = [...new Set(points)];
  if (uniq.length < LIMITS.places[0] || uniq.length > LIMITS.places[1]) throw new Error(`name ${LIMITS.places[0]} to ${LIMITS.places[1]} places`);
  if (pts.length < LIMITS.points[0] || pts.length > LIMITS.points[1]) throw new Error(`name ${LIMITS.points[0]} to ${LIMITS.points[1]} points`);
  const bad = pts.filter((x) => !POINTS[x]);
  if (bad.length) throw new Error("not a point of the list: " + bad.join(", "));
  const missing = uniq.filter((n) => !b.listed.some((p) => p.name === n));
  if (missing.length) throw new Error("not a place of this answer: " + missing.join(", "));
  const cols = b.listed.filter((p) => uniq.includes(p.name));
  const rows = Object.keys(POINTS).filter((k) => pts.includes(k)).map((k) => ({ k, label: POINTS[k], cells: cols.map((p) => cell(k, p, b)) }));
  const sameOp = cols.some((p) => (places.find((x) => x.name === p.name) || {}).same_operator);
  const disc = b.fine.find((t) => /^Disclosure:/.test(t)) || "", dflt = b.fine.find((t) => /independent educational resource/.test(t)) || "";
  const sister = sameOp ? ((b.made.secs.flatMap((s) => s.lines || []).join(" ").match(/[A-Z][A-Za-z' ]+ and Westminster Place have the same operator\./) || [""])[0]) : "";
  return { b, cols, rows, disc, dflt, sister, file: `Comparison-${req.care === "memory" ? "memory-care" : req.care === "assisted" ? "assisted-living" : "senior-living"}-${today}.pdf` };
}

export function html(s, opt = {}) {
  const { b, cols, rows } = s, req = b.req;
  const discUrl = (s.disc.match(/(https:\S+)$/) || [])[1];
  const discHtml = esc(s.disc.replace(/ Full disclosure: https:\S+$/, "")) + (s.sister ? " " + esc(s.sister) : "") + (discUrl ? ` <a href="${discUrl}">Full disclosure</a>.` : "");
  /* The phone number is a tel: link, as on the list (ACQ-2073). */
  const value = (r, t, i) => (r.k === "contact" && t === val(cols[i], "Phone") && /\d/.test(t) ? `<a href="${tel(t)}">${esc(t)}</a>` : esc(t));
  const td = (r, c, i) => `<td data-place="${esc(cols[i].name)}">${c ? c.map((t, j) => `<span class="${j ? "s" : "m"}">${value(r, t, i)}</span>`).join("") : `<span class="m na">${NOT_PUBLISHED}</span><span class="s">${esc(ASK[r.k])}</span>`}</td>`;
  const head = `<tr><th scope="col" class="pt">Point</th>${cols.map((p) => `<th scope="col"><span class="nm">${esc(p.name)}</span><span class="tw">${esc(p.town)}</span></th>`).join("")}</tr>`;
  const body = rows.map((r) => `<tr><th scope="row" class="pt">${esc(r.label)}</th>${r.cells.map((c, i) => td(r, c, i)).join("")}</tr>`).join("");
  const css = `@page{size:Letter ${cols.length > 3 ? "landscape" : "portrait"};margin:${cols.length > 3 ? "0.7in 0.5in 0.6in" : "0.85in 0.62in 0.75in"}}
*{box-sizing:border-box}body{margin:0;font-family:'DM Sans',Arial,Helvetica,sans-serif;color:#21323b;font-size:10.6pt;line-height:1.42;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:400;font-size:21pt;line-height:1.15;margin:0 0 4pt;color:#13324a}
.sub{margin:0 0 3pt;font-size:11pt}.for{margin:0 0 12pt;font-size:9.4pt;color:#405b68}
table{width:100%;border-collapse:separate;border-spacing:0;table-layout:fixed;margin:0 0 12pt}
thead th{background:#13324a;color:#fff;text-align:left;padding:7pt 9pt;font-size:10pt;vertical-align:bottom}thead th:first-child{border-radius:6pt 0 0 0}thead th:last-child{border-radius:0 6pt 0 0}
.nm{display:block;font-weight:700}.tw{display:block;font-weight:400;font-size:8.8pt;opacity:.85}
tbody th,tbody td{padding:7pt 9pt;vertical-align:top;border-bottom:1pt solid #dfe6e9;text-align:left}tbody tr:nth-child(odd) td,tbody tr:nth-child(odd) th{background:#f0f5f6}
th.pt{width:21%;font-size:9.6pt;color:#00675f}thead th.pt{color:#fff}a{color:#00675f;font-weight:700;text-decoration:underline;text-underline-offset:2pt}td .m{display:block;font-weight:700}td .s{display:block;font-size:9pt;color:#405b68}td .na{color:#8a4b00}
.note,.foot{font-size:9.2pt;color:#405b68;margin:0 0 5pt}
@media print, screen and (min-width:641px){.w h1{font-size:17pt}.w .sub{font-size:9.6pt}.w .for{margin-bottom:7pt}.w th.pt{width:14%;font-size:8.8pt}.w tbody th,.w tbody td{padding:4pt 6pt}.w td .m{font-size:9.2pt}.w td .s{font-size:7.9pt;line-height:1.3}.w thead th{padding:5pt 6pt;font-size:9pt}.w .note,.w .foot{font-size:8.4pt;margin:0 0 3pt}}
@media screen and (max-width:640px){body{padding:16px;font-size:16px}h1{font-size:26px}table,thead,tbody,tr,th,td{display:block;width:auto}thead{display:none}
tbody tr{margin:0 0 14px;border:1px solid #dfe6e9;border-radius:10px;overflow:hidden}tbody th.pt{width:auto;background:#13324a!important;color:#fff;font-size:15px}
tbody td::before{content:attr(data-place);display:block;font-weight:700;color:#13324a;font-size:14px}td .s{font-size:14px}}`;
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Side by side: ${esc(join(cols.map((p) => p.name)))}</title><meta name="author" content="Evanston Senior Care Guide"><style>${opt.nofonts ? "" : fonts()}${css}</style></head><body${cols.length > 3 ? ' class="w"' : ""}>
<h1>${esc(cols.length === 2 ? "Two places side by side" : `${["", "", "", "Three", "Four", "Five"][cols.length]} places side by side`)}</h1>
<p class="sub">On the ${rows.length === 1 ? "point" : "points"} you named, from the same records as your list. In the list's order, by town and then by name.</p>
<p class="for">Your request: ${esc(CARE[req.care])}</p>
<table><thead>${head}</thead><tbody>${body}</tbody></table>
<p class="note">Where a value is not published, the sheet says what to ask. Nothing here is ranked or recommended, and no record shows who has an opening.</p>
<p class="foot">${discHtml} ${esc(s.dflt)}</p>
</body></html>`;
}

/* ONE PAGE (release check of ACQ-2071): the sheet is measured at the printed page's own width and, when it would run
   over, scaled down as a whole until it fits; never below FIT_MIN, and the test holds every sheet it prints above it. */
export const FIT_MIN = 0.72;
export async function fit(page, cols) {
  await page.emulateMedia({ media: "print" });
  const land = cols > 3, m = land ? [0.7, 0.5, 0.6] : [0.85, 0.62, 0.75];
  const w = Math.floor(((land ? 11 : 8.5) - 2 * m[1]) * 96), h = Math.floor(((land ? 8.5 : 11) - m[0] - m[2]) * 96) - 4;
  await page.setViewportSize({ width: w, height: h });
  return page.evaluate(({ h, min }) => {
    document.body.style.zoom = "1";
    const need = document.documentElement.scrollHeight, z = need > h ? Math.max(min, Math.floor((h / need) * 100) / 100) : 1;
    document.body.style.zoom = String(z);
    return z;
  }, { h, min: FIT_MIN });
}

const chicagoToday = () => new Intl.DateTimeFormat("en-CA", { timeZone: "America/Chicago" }).format(new Date());
if (process.argv[1] && process.argv[1].endsWith("help_compare_pdf.mjs")) {
  const [codes, names, points] = process.argv.slice(2, 5);
  const today = process.argv[5] || chicagoToday(), outdir = process.argv[6] || (await import("node:os")).tmpdir();
  let s;
  try {
    if (!/^\d{4}-\d\d-\d\d$/.test(today)) throw new Error("the day is YYYY-MM-DD");
    s = sheet(request(codes), String(names || "").split("|").map((x) => x.trim()).filter(Boolean), String(points || "").split(",").map((x) => x.trim()).filter(Boolean), today);
  } catch (e) {
    if (e instanceof Stop) { console.error("help_compare_pdf: REFUSED, as the generator refuses: " + e.message + ". Nothing was written."); process.exit(3); }
    console.error("help_compare_pdf: " + e.message); process.exit(2);
  }
  fs.mkdirSync(outdir, { recursive: true });
  const out = path.join(outdir, s.file);
  let zoom = 1;
  await pdf(s.b, out, html(s), async (page) => { zoom = await fit(page, s.cols.length); });
  console.log(JSON.stringify({ wrote: out, zoom, places: s.cols.map((p) => p.name), points: s.rows.map((r) => r.k) }));
}
