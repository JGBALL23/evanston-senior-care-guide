/* ============================================================
   THE ANSWER TO A REQUEST FOR HELP  (/help/)
   ============================================================
   A pure function: the places as read, the choices a family made, the
   day. No network, no store, no name. It is used by the function that
   answers (find-help.mjs), by the page's example (tools/build_help.mjs)
   and by the tests, so what is shown, tested and sent is one text.

   WHICH PLACES. One rule, the same for every town (RULE below): a place
   is in data/help-places.json when the State's facility lookup shows, at
   an address in one of the towns, an assisted living or shared housing
   license, or a long term care license for sheltered care only. Nothing
   else puts a place on the list and nothing takes one off.

   WHAT IT NEVER DOES. It never picks some of the places that fit: every
   place in the towns named is in the answer or named as left out, with
   the reason. It never ranks: towns and places stand in alphabetical
   order and each place has the same lines in the same order. A fact that
   was not found is said to be missing. A price is called a starting
   price, with the day it was read and the page it was read on. It stops
   (Stop) instead of answering when a place's record or its own site has
   fewer than two readers, or when they were read more than MAX_AGE days
   before the day of the answer, so that an old fact cannot go out.
   Whoever calls it then answers by hand. A license whose last day has
   passed since the record was read is shown as what it is: the record of
   that day, with the advice to ask for the current one.
   ============================================================ */

export const SITE = "https://evanstonseniorcareguide.com";
export const MAX_AGE = 31;
export const TOWNS = ["Bannockburn", "Deerfield", "Evanston", "Glencoe", "Glenview", "Highland Park", "Highwood",
  "Kenilworth", "Lake Bluff", "Lake Forest", "Lincolnwood", "Morton Grove", "Northbrook", "Northfield", "Skokie",
  "Wilmette", "Winnetka"];
export const CARE = { assisted: "assisted living", memory: "memory care", unsure: "assisted living or memory care" };
export const WHEN = { now: "as soon as possible", soon: "in 1 to 3 months", later: "later than 3 months from now",
  learning: "with no date yet" };
export const BUDGET = { u5: "under $5,000 a month", "5to7": "$5,000 to $7,500 a month", "7to10": "$7,500 to $10,000 a month",
  o10: "over $10,000 a month", unsure: "" };
const BAND = { u5: [0, 5000], "5to7": [5000, 7500], "7to10": [7500, 10000], o10: [10000, 1e9] };
export const PAY = ["own", "ltci", "va", "medicaid", "unsure"];
const LOOKUP = "https://llcs.dph.illinois.gov/s/facility-lookup";
export const DEFAULT_LINE = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.";
export const SAID = "Disclosure: the author of this guide works at Westminster Place.";
/* The rule that decides which places are on the list, and the limits of what a list can tell. The page, the page of
   printed prices and every answer print these words. */
export const RULE = "On the list: every place in these towns that the State licenses for assisted living or shared housing, or for sheltered care only. "
  + "Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care.";
export const SHELTERED = "Sheltered care is the State's other license for personal care. Its rules are not those of assisted living, so ask each such place what its license covers.";
export const NOT_TOTAL = "A starting price is not the total cost. It is the lowest price a place prints, usually for its smallest apartment and often before care.";
export const LIMITS = [
  "It cannot tell you whether a place has an apartment free, what the total monthly cost will be, how good the care is, or whether a place suits the person. A visit, the place's own assessment and its written quote answer those.",
  "It shows the license in force and the prices printed on the day they were read. Address and phone are those of the State's license record, and a place's own site may print another number or its campus address. Earlier licenses, every State visit and what inspectors found are on the State's lookup.",
  "Nothing here is a recommendation, and no place pays to be listed."
];
export const NOT_PASSED = "Your request was passed to no community. That would take your own separate permission, naming the community, and this guide does not ask for it.";
const MADE = "This answer was put together automatically from the State's record and each place's own site, read with AI tools on the days "
  + "shown. Every fact about a place was read twice. It is general information, not medical, legal or financial advice, so confirm "
  + "what matters to you with the place itself.";

export class Stop extends Error {}

const DAY = 86400000;
const at = (iso) => Date.parse(iso + "T12:00:00Z");
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const words = (iso) => { const d = new Date(at(iso)); return `${MONTHS[d.getUTCMonth()]} ${d.getUTCDate()}, ${d.getUTCFullYear()}`; };
export const join = (xs) => (xs.length < 2 ? xs.join("") : xs.slice(0, -1).join(", ") + " and " + xs[xs.length - 1]);
export const sortKey = (name) => name.replace(/^The /, "").toLowerCase();
const byName = (a, b) => (sortKey(a.name) < sortKey(b.name) ? -1 : 1);
const usd = (n) => "$" + n.toLocaleString("en-US");
const cap = (s) => s[0].toUpperCase() + s.slice(1);
/* kind: "sheltered" is a long term care license for sheltered care only (beds). Every other entry holds an assisted
   living or shared housing license (units). */
export const isSheltered = (p) => p.kind === "sheltered";
const assistedUnits = (p) => (p.units.permanent || 0) + (p.units.floating || 0);
const memoryUnits = (p) => p.units.alzheimers || 0;

export function fits(p, care) {
  if (care === "memory") return p.program === "Yes" || !!p.memory_elsewhere;
  if (care === "assisted") return isSheltered(p) ? !p.memory_only : (assistedUnits(p) > 0 || !!p.sheltered);
  return true;
}

/* Two readers for the State's record, two for the place's own site and, where an entry also rests on the long term
   care record of a nursing home on the same campus (sheltered beds, a memory care program), two for that. */
const campusRecord = (p) => !isSheltered(p) && (!!p.sheltered || !!p.memory_elsewhere);
export const readTwice = (p) => (p.read_by || []).length > 1 && (p.own_site_by || []).length > 1 && (!campusRecord(p) || (p.ltc_by || []).length > 1);
export function usable(p, today) {
  if (!readTwice(p)) throw new Stop(p.name + ": one reading only");
  const age = Math.round((at(today) - at(p.read)) / DAY);
  if (age > MAX_AGE || age < 0) throw new Stop(p.name + ": its record was read " + p.read);
}

/* The license in force on the day of the answer: the one read, or the next one where the record already shows it. */
function licenseOn(p, today) {
  const L = p.license, N = p.license_next;
  if (at(L.to) >= at(today)) return { L, ended: false };
  if (N && at(N.from) <= at(today) && at(N.to) >= at(today)) return { L: N, ended: false };
  return { L, ended: true };
}

/* A line about a place: {k: what it is, v: the words, u: an address, tel: a number to call, after: words after the link}. */
export function priceWords(p) {
  const x = p.price;
  if (!x) return "not known: no site of its own was found";
  const bits = ["assisted", "memory"].filter((k) => x[k]).map((k) => {
    const [n, note, period] = x[k];
    return `${CARE[k]} from ${usd(n)}${period === "" ? "" : " a month"}${note ? ` (${note})` : ""}`;
  });
  if (x.other) bits.push(`from ${usd(x.other)}, without saying for which kind of care`);
  /* 28 Dec 2026 (reader check of #591): named as the place's page names it; the page does not say "one-time". */
  if (x.fee) bits.push(`a community service fee of ${usd(x.fee)}`);
  /* A price whose page prints no period is not turned into one "a month": the answer says that it is taken so. */
  const open = ["assisted", "memory"].some((k) => x[k] && x[k][2] === "") || x.other;
  return bits.length ? bits.join("; ") + (open ? '. Its page does not say "a month"' : "") : "none";
}

/* One place: the same lines in the same order for every place. "Also licensed" and "Also there" stand where the record or
   the place's own site has something to say under them. */
function placeLines(p, today) {
  const a = isSheltered(p) ? 0 : assistedUnits(p), m = isSheltered(p) ? 0 : memoryUnits(p), size = [];
  if (a) size.push(`${a} apartments for assisted living`);
  if (m) size.push(`${m}${a ? "" : " apartments"} for memory care`);
  const forWhat = isSheltered(p) ? `${p.beds} sheltered care beds${p.program === "Yes" ? ". The record lists a memory care program" : ""}`
    : (size.length ? join(size) : "none given on the record");
  const out = [{ k: "Address", v: `${p.address}, ${p.town}` }, { k: "Phone", v: p.phone, tel: true },
    { k: "Starting price it prints", v: priceWords(p) },
    p.price ? { k: "Price read", v: "on its own page", u: p.price.url, after: `, ${words(p.price.read)}` } : { k: "Price read", v: `no site of its own was found (looked ${words(p.read)})` },
    { k: "Licensed for", v: forWhat }];
  const also = [];
  if (p.sheltered) also.push(`${p.sheltered} sheltered care beds, another State license for personal care`);
  if (p.memory_elsewhere && p.program !== "Yes") also.push("a memory care program");
  if (also.length) out.push({ k: "Also licensed", v: `${join(also)}, on ${p.campus_record || "its nursing home's record"}. Ask which license covers the room you are shown` });
  if (p.campus && p.campus.length) out.push({ k: "Also there", v: join(p.campus) });
  const { L, ended } = licenseOn(p, today);
  out.push({ k: "License", v: `${isSheltered(p) ? "sheltered care" : "assisted living"}, ${L.status.toLowerCase()}, ${words(L.from)} to ${words(L.to)}${p.new_holder ? ". Probationary here means a new license holder" : ""}`
    + (ended ? `. That is the record as read on ${words(p.read)}: ask for the license that applies now` : "") });
  const old = p.last_annual && (at(p.read) - at(p.last_annual)) / DAY > 366;
  /* An old date is not the State's last visit: the lookup lists visits made for other reasons too, and the line says so
     for every place alike. */
  out.push({ k: "Last yearly State inspection", v: p.last_annual ? words(p.last_annual) + (old ? (isSheltered(p) ? ". Ask whether there has been a later one"
    : ". Illinois calls for one every year, so ask whether there has been a later one") + ". The State's lookup also lists visits made for other reasons" : "")
    : "none on the record yet" });
  out.push(p.page ? { k: "Inspection reports", v: "every State visit, and how to open each report", u: SITE + p.page }
    : { k: "Inspection reports", v: "the State's lookup", u: LOOKUP, after: `: type "${p.type_in}" and choose the name` });
  out.push(p.contact ? { k: "Its own site", v: new URL(p.contact).hostname.replace(/^www\./, ""), u: p.contact, own: true } : { k: "Its own site", v: "none found" });
  return out;
}

/* Where the printed starting prices stand against the range the family
   gave: a comparison of numbers, with every place named. */
function againstBudget(fit, care, budget) {
  const ps = fit.filter((p) => fits(p, care)).sort(byName);
  if (!ps.length) return [];
  const has = ps.filter((p) => p.price && p.price[care]), none = ps.filter((p) => !has.includes(p));
  const named = (xs) => join(xs.map((p) => `${p.name} (from ${usd(p.price[care][0])})`));
  const out = [];
  if (has.length && BAND[budget]) {
    const [lo, hi] = BAND[budget];
    const n = (p) => p.price[care][0];
    [["starts below your range", has.filter((p) => n(p) < lo)], ["starts inside your range", has.filter((p) => n(p) >= lo && n(p) <= hi)],
      ["starts above your range", has.filter((p) => n(p) > hi)]]
      .forEach(([t, g]) => { if (g.length) out.push(`${cap(CARE[care])} ${t}: ${named(g)}.`); });
  } else if (has.length) out.push(`${cap(CARE[care])}, starting prices: ${named(has)}.`);
  /* A price printed without its kind of care is shown as that, apart from the places that print none. */
  const loose = none.filter((p) => p.price && p.price.other), silent = none.filter((p) => !loose.includes(p));
  if (loose.length) out.push(`A starting price printed without saying for which kind of care: ${join(loose.map((p) => `${p.name} (from ${usd(p.price.other)})`))}.`);
  if (silent.length) out.push(`No price printed for ${CARE[care]}: ${join(silent.map((p) => p.name))}.`);
  return out;
}

function timing(when) {
  const steps = "Illinois asks for three things before a move-in: an assessment made no more than 120 days before it, a written service plan and a contract. ";
  const more = SITE + "/guides/how-long-to-move-into-assisted-living-illinois/";
  return {
    now: steps + "The assessment sets the pace, so ask each place for its form on the first call: " + more,
    soon: steps + "That leaves time to visit two or three places first, one of them at a mealtime: " + more,
    later: "With more than three months, ask each place whether it keeps a waiting list, what a place on it costs and whether that comes back. What happens before a move-in: " + more,
    learning: "With no date yet, one visit shows what to look for. The one-page tour checklist: " + SITE + "/downloads/senior-living-tour-checklist.pdf"
  }[when];
}

function paying(pay) {
  const T = {
    own: `Own funds. As a yardstick, the Illinois statewide median for assisted living is $6,219 a month (CareScout 2025 survey; not a price of any place here). What a written quote should show: ${SITE}/guides/assisted-living-quote-checklist-illinois/`,
    ltci: `Long-term care insurance. It can pay if the policy covers assisted living. Read three parts of it before a move: who qualifies, where care is covered and when payments start: ${SITE}/guides/long-term-care-insurance-assisted-living-illinois/`,
    va: `A veterans' benefit. Aid and Attendance raises the pension of a veteran or surviving spouse who already qualifies for one and needs daily help: ${SITE}/guides/va-aid-and-attendance-benefit/`,
    medicaid: `Medicaid. In Illinois it does not pay in a licensed assisted living place. Its route to that kind of care is the Supportive Living Program, in other buildings: ${SITE}/guides/does-medicaid-pay-for-assisted-living-illinois/`,
    unsure: `Not sure yet. A few questions, with no name, show which programs may help: ${SITE}/#paying-nav`
  };
  return PAY.filter((k) => pay.includes(k)).map((k) => T[k]);
}

/* The answer as sections: {h, lines} for text, {name, lines} for a place. */
export function sections(places, req, today) {
  const { care, when, budget, pay } = req;
  const towns = [...new Set(req.towns)].sort();
  if (!CARE[care] || !WHEN[when] || BUDGET[budget] === undefined || !towns.length || !pay.length) throw new Stop("an answer is missing from the request");
  if (towns.some((t) => !TOWNS.includes(t)) || pay.some((k) => !PAY.includes(k))) throw new Stop("a choice that is not on the form");
  const here = places.filter((p) => towns.includes(p.town));
  here.forEach((p) => usable(p, today));
  const fit = here.filter((p) => fits(p, care)).sort(byName), left = here.filter((p) => !fit.includes(p)).sort(byName);
  const empty = towns.filter((t) => !fit.some((p) => p.town === t));
  const n = fit.length, where = towns.length === TOWNS.length ? "the 17 towns this guide covers" : join(towns);
  const sheltered = fit.some(isSheltered), s = n === 1 ? "" : "s";
  const what = { assisted: `place${s} licensed for assisted living${sheltered ? " or sheltered care" : ""}`, memory: `licensed place${s} with a memory care program`,
    unsure: `place${s} licensed for assisted living${sheltered ? ", sheltered care" : ""} or memory care` }[care];
  const out = [];
  const reads = here.map((p) => p.read).sort(), read = reads.length && (reads[0] === reads[reads.length - 1] ? "on " + words(reads[0])
    : `between ${words(reads[0])} and ${words(reads[reads.length - 1])}`);
  const intro = [`You asked about ${CARE[care]} in ${where}, ${WHEN[when]}${BUDGET[budget] ? ", at " + BUDGET[budget] : ""}.`];
  if (n) {
    intro.push(`The State's record shows ${n} ${what} there. ${n === 1 ? "It is" : "Every one of them is"} below, `
      + `${n === 1 ? "with its facts" : "by town and in alphabetical order, with the same facts for each"}. Nothing here is ranked or recommended. The facts were read ${read}.`);
  } else intro.push(`The State's record shows no ${what.replace(/^places/, "place").replace(/^licensed places/, "licensed place")} there. To look further, reply with other towns.`);
  out.push({ lines: [intro.join(" ")] });
  if (n && empty.length && towns.length < TOWNS.length) out.push({ lines: [`The record shows none in ${join(empty)}.`] });
  if (left.length) {
    out.push({ lines: [(care === "memory" ? "Left out, because the record lists no memory care program there: "
      : "Left out, because they are for memory care only: ") + join(left.map((p) => p.name)) + "."] });
  }
  if (n) {
    const kinds = care === "unsure" ? ["assisted", "memory"] : [care];
    const lines = kinds.flatMap((k) => againstBudget(fit, k, budget));
    const open = fit.some((p) => p.price && kinds.some((k) => p.price[k] && p.price[k][2] === ""));
    lines.push(NOT_TOTAL + " Question 2 below asks for the total." + (open ? ' Where a page does not say "a month", the price is taken as monthly here.' : ""));
    out.push({ h: "Starting prices, as each place prints them", lines });
    towns.forEach((t) => {
      const ps = fit.filter((p) => p.town === t);
      if (ps.length) out.push({ h: t, places: ps.map((p) => ({ name: p.name, lines: placeLines(p, today) })) });
    });
    const kind = care === "unsure" ? "the help needed" : CARE[care];
    out.push({ h: "Ask each one first", lines: ["No public record shows who has an opening today. Three questions by phone save visits:",
      `1. Is there an opening for ${kind} now? If not, how long is the wait?`,
      "2. What is the full monthly price for the help needed, what does it include, and what makes it go up?",
      `3. Is the apartment you would show us licensed for ${care === "unsure" ? "that help" : CARE[care]} today?`] });
  }
  if (care === "unsure") {
    out.push({ h: "Which kind fits", lines: [`Assisted living helps with daily tasks such as bathing, dressing and medicines. Memory care is usually a secured area with staff trained in dementia care. Six questions, with no name, suggest where to start: ${SITE}/#assessment`] });
  }
  out.push({ h: "Your timing", lines: [timing(when)] });
  /* Medicaid alone: no place on this list takes it, so that comes before the list. */
  const money = { h: "Paying", lines: paying(pay) };
  if (pay.includes("medicaid") && !pay.includes("own") && !pay.includes("ltci")) out.splice(1, 0, money); else out.push(money);
  const sister = fit.filter((p) => p.same_operator).map((p) => p.name).sort();
  out.push({ h: "What this list cannot tell you", lines: [LIMITS[0], LIMITS[1], RULE.replace("these towns", "the towns you chose")]
    .concat(sheltered ? [SHELTERED] : [], [LIMITS[2]], sister.length ? [`${join(sister)} and Westminster Place have the same operator.`] : [], [NOT_PASSED]) });
  out.push({ lines: ["If something is missing, or a place tells you otherwise, reply to the email and it is looked up again. To have it all deleted, reply DELETE. "
    + (req.followUp ? "As you asked, one more message comes in about two weeks. Nothing else is sent unless you reply." : "Nothing more is sent unless you reply.")] });
  /* The email says who sends it and how it was made. The page /help/ says both itself, so what it shows leaves these out (onPage). */
  out.push({ mail: true, lines: [MADE] });
  out.push({ mail: true, lines: [`${SAID} Full disclosure: ${SITE}/sourcing/#disclosure`] });
  out.push({ mail: true, lines: [DEFAULT_LINE] });
  out.push({ mail: true, sign: SIGN });
  return { sections: out, count: n, towns };
}

const lineText = (l) => `${l.k}: ${l.u ? (l.own ? "" : l.v + " ") + l.u : l.v}${l.after || ""}`;
export function toText(secs) {
  return ["Hello,"].concat(secs.map((s) => {
    if (s.sign) return s.sign.join("\n");
    if (s.places) return s.h.toUpperCase() + "\n\n" + s.places.map((p) => p.name + "\n" + p.lines.map(lineText).join("\n")).join("\n\n");
    return (s.h ? s.h.toUpperCase() + "\n" : "") + s.lines.join("\n");
  })).join("\n\n") + "\n";
}

const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const link = (t) => esc(t).replace(/https:\/\/[^\s)]+[^\s).,]/g, (u) => `<a href="${u}">${u.replace("https://", "").replace(/\/$/, "")}</a>`);

export const onPage = (secs) => secs.filter((s) => !s.mail);

/* The same words as simple HTML: headings, paragraphs and links, no
   picture, no color and nothing that is loaded when it is opened. MARK
   is for the page: a link to a place's own site opens apart and counts in
   the one total (nav.js, data-own-site). */
export function toHtml(secs, wrap = true, mark = false) {
  const p = (t, gap = 10) => `<p style="margin:0 0 ${gap}px">${t}</p>`;
  const own = mark ? ' data-own-site target="_blank" rel="noopener"' : "";
  const line = (l) => p(`<strong>${esc(l.k)}:</strong> ` + (l.tel ? `<a href="tel:+1${l.v.replace(/\D/g, "")}">${esc(l.v)}</a>`
    : l.u ? `<a href="${esc(l.u)}"${l.own || /^Price/.test(l.k) ? own : ""}>${esc(l.v)}</a>` : esc(l.v)) + esc(l.after || ""), 5);
  const place = (x) => `<div style="border-top:1px solid #d5d8da;padding:14px 0 8px"><h3 style="font-size:18px;line-height:1.35;margin:0 0 7px">${esc(x.name)}</h3>${x.lines.map(line).join("")}</div>`;
  const inner = (wrap ? [p("Hello,")] : []).concat(secs.map((s) => {
    if (s.sign) return p(s.sign.map(esc).join("<br>"));
    const h = s.h ? `<h2 style="font-size:20px;line-height:1.3;margin:26px 0 9px">${esc(s.h)}</h2>` : "";
    return h + (s.places ? s.places.map(place).join("") : s.lines.map((t) => p(link(t), 9)).join(""));
  })).join("\n");
  return wrap ? `<!DOCTYPE html><html lang="en"><body style="font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.5;color:#111;max-width:640px">${inner}</body></html>` : inner;
}

export function answer(places, req, today) {
  const { sections: secs, count, towns } = sections(places, req, today);
  const area = towns.length === TOWNS.length ? "Evanston and the North Shore" : join(towns);
  const c = cap(CARE[req.care]);
  return { count, subject: `${c} in ${area}: ${count ? count + (count === 1 ? " licensed place" : " licensed places") : "what the State's record shows"}`,
    text: toText(secs), html: toHtml(secs), secs };
}


/* The helpers of the list's rows (moved here from tools/help_list_pdf.mjs on 30 Dec 2026 so that the page and the
   document say the same thing). */
const getl = (p, k) => p.lines.find((l) => l.k === k);
const val = (p, k) => (getl(p, k) || { v: "" }).v;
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

export function costCell(p, req, groups) {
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
  let tag = "", from = "";
  /* The top range (over $10,000 a month) has no upper end: no row is marked against it (help-note v3, refreshed 30 Dec 2026). */
  if (req.care !== "unsure" && BUDGET[req.budget] && req.budget !== "o10") for (const w of ["below", "inside", "above"]) {
    const hit = groups.filter((g) => g.where === w).flatMap((g) => g.items).find((x) => x.name === p.name);
    if (hit) { tag = (w === "inside" ? "In" : cap(w)) + " range"; if (w === "inside") from = hit.from; }
  }
  /* Where two kinds of care are shown, each note names its kind, so a note stays beside its own price (reader check, 30 Dec 2026). */
  const notes = [...new Set(note)];
  return { main, note: notes, tag, from, posted, mine: mine.length > 0 };
}


/* The finding the list and the page show first, from the rows of costCell (30 Dec 2026, ACQ-2056 and ACQ-2057). A
   price printed without its kind of care is not counted as a price of the kind asked about (release check, 30 Dec 2026).
   With one or two places inside the range, it names them with the starting price the answer gives for them, by the
   note's own rule: never when one of them is Westminster Place or a place marked same_operator (a cell's `own`); then
   the count alone (30 Dec 2026, ACQ-2066). */
export function finding(cells, req, n) {
  /* With the top range the finding gives the plain count: it has no upper end (help-note v3, refreshed 30 Dec 2026). */
  const kind = req.care === "unsure" ? "" : CARE[req.care], k = kind ? kind + " " : "", band = req.budget !== "o10" && BUDGET[req.budget];
  const posted = cells.filter((c) => c.posted).length;
    const inside = cells.filter((c) => /^In /.test(c.tag)).length, pk = kind ? cells.filter((c) => c.mine).length : posted;
    let head, sup = "";
    if (n === 1) head = posted ? "This community posts a starting price." : `This community posts no ${k}price online.`;
    else if (band && kind && posted) {
      const ins = cells.filter((c) => /^In /.test(c.tag)), name = ins.length <= 2 && ins.every((c) => c.from && !c.own);
      head = inside ? `${cap(num(inside))} of the ${num(n)} ${inside === 1 ? "posts" : "post"} a starting price inside your range${name ? ": " + join(ins.map((c) => `${c.name} (from ${c.from})`)) : ""}.` : `None of the ${num(n)} posts a starting price inside your range.`;
      sup = !(n - pk) ? "" : pk ? `${cap(num(pk))} ${pk === 1 ? "posts" : "post"} ${an(kind)} ${k}price; for the other ${num(n - pk)} you have to ask. ` : `None posts ${an(kind)} ${k}price, so ask each one. `;
    } else { head = pk ? `We found ${k}starting prices on ${pk === n ? (n === 2 ? "both" : "all " + num(n)) : num(pk) + " of the " + num(n)} sites.` : `None of the ${num(n)} posts ${an(kind)} ${k}price online.`; sup = pk && n - pk ? `For the other ${num(n - pk)} you have to ask. ` : ""; }
    sup += "Starting prices are not the full cost: ask each for a written monthly total that includes care, plus any fees due before move-in.";
  return { head, sup };
}

/* ============================================================
   THE NOTE  (version 3, 30 Dec 2026, task ACQ-2076, key help-note-v3-20261230; the form the operator's builder sends
   since that day, ops/proposals/help-note-v3-2026-12-30.md)
   ============================================================
   The emailed copy of an answer is a short note with the complete answer attached as one document
   (tools/help_list_pdf.mjs makes the document from the codes below). Every fact and every figure in the note comes from
   answer(): the note only chooses what to say first. In this order: "Hi there,"; an acknowledgment in a natural voice,
   chosen by what the person told us (the kind of care; looking ahead with no date yet or a move later than three
   months; the kind of care not known); what their own choices found: one to three places that publish a starting
   price inside or below the range are named, one line each, with the price their own line prints ("/month" only where
   that line says "a month"), its unit and a fee that line states; otherwise counts, and with nothing inside the range
   the lowest published amount without a name; "Additional fees and care costs may apply." wherever a price is
   stated, and that the whole list is attached; ONE question with two or three easy answers, chosen by what they told
   us and never one the form already asked (NOTE_QUESTIONS); "Warmly," and the signature. Then, word for word: the
   reply and DELETE line, one line with three safeguards, the sentence on how the answer was made, the disclosure
   sentence with its link, the default line. Westminster Place and a place marked same_operator are never named in
   the note: the counts are given instead. Nothing is ranked or called suitable. 50 to 80 words before "Warmly"
   (NOTE_WORDS): first the clause on phone numbers goes, then the unit in a place's line, then the acknowledgment
   shortens; where even the shortest form is over 80 (a fee to state, a third place to name) it is sent, up to 92.
   The invitation (OFFER) stays on the list's first page, in the page's answer and before the form; in the note the
   tailored question takes its place.
   ============================================================ */
const NUM = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"];
const num = (n) => (n <= 12 ? NUM[n] : String(n));
/* A word holds a letter or a digit: a dash or a bullet mark standing alone is not a word (version 3). */
export const wordCount = (t) => t.trim().split(/\s+/).filter((w) => /[\p{L}\p{N}]/u.test(w)).length;
/* The words of the note before "Warmly" (version 3, 30 Dec 2026): flex only where even the shortest form is over max. */
export const NOTE_WORDS = { min: 50, max: 80, flex: 92, mixed: 100 };
const an = (w) => (/^[aeiou]/i.test(w || "") ? "an" : "a");
export const TRUST = "Nothing here is a recommendation, no place pays to be listed, and your request was passed to no community.";
/* THE INVITATION (30 Dec 2026, task ACQ-2070; the owner's own words of that day, kept in the private table). It is an
   offer, made once on each of these: the first page of the list, the answer on /help/ and one line before the form.
   Since version 3 of the note (ACQ-2076) the note and the later message ask their own one question instead. Nothing
   waits for it and nothing is shown later or less without it. It promises a comparison of the listed places on what the
   person names, from the same records, and nothing more: no ranking, no recommendation, no tour, no introduction. */
export const OFFER = "Would you like help narrowing down your options? Tell us what matters most to your family, and we'll help you compare them.";
export const OFFER_LIST = "Reply to the email this list came with.";
export const OFFER_ADDRESS = "hello@evanstonseniorcareguide.com";
export const OFFER_SUBJECT = "Help comparing";
export const OFFER_FORM = "After the list, you can ask for help comparing the places. Nothing depends on asking.";

/* THE ONE QUESTION of the note, by what the person told us: the first row that applies (version 3). Each offers only what
   the records and the guide's pages can answer; none asks what the form asked, none asks about health, and none offers
   an introduction, a tour, a call from a place or the passing on of details. CHOICES: the list the last two rows choose
   from, in this order: location always (ticking every town does not say where the person would rather be);
   affordability not with the top range; the level of care for assisted living only; then State inspection results and
   the size of the community. As soon as possible keeps "how soon a move could happen" as the third; otherwise, where
   long-term care insurance or VA benefits were named as a way of paying, that way takes the third place (NOTE_THIRD).
   (Refreshed on 30 Dec 2026, after the first request answered in this form.) */
export const NOTE_QUESTIONS = {
  town: "Would one of those towns work for you? Reply with its name and I'll send that list.",
  medicaid: "Would it help to see how the Supportive Living Program works, or are you comparing private-pay options too?",
  care: "Would it help to walk through which level of care fits, or to compare costs first?",
  priceUnknown: "Would it help to have the questions to ask about price on a first call, or is location the bigger concern right now?",
  limited: (how) => `Would it help to look at nearby towns, or ${how}?`,
  limitedAll: (how) => `Would it help more to see what those prices include, or to look ${how}?`,
  one: (town) => `Would you like to see nearby towns too, or is staying in ${town} the priority?`,
  urgent: (c) => `What matters most right now — ${c[0]}, ${c[1]}, or how soon a move could happen?`,
  default: (c) => `What's most important to your family right now — ${c[0]}, ${c[1]}, or ${c[2]}?`
};
export const NOTE_CHOICES = ["location", "affordability", "the level of care", "State inspection results", "the size of the community"];
export const NOTE_THIRD = { ltci: "how your long-term care insurance fits in", va: "how VA benefits might help" };
const PAYS_HOW = { va: "at how VA benefits might help with the cost", ltci: "at what to ask your long-term care insurer", other: "at ways families pay for care" };

export const SIGN = ["Joseph Gonzales", "Evanston Senior Care Guide"];
/* THE LATER MESSAGE (version 3, the proposal's draft), sent once and only to whoever ticked the box, in about two weeks:
   built from the request (the kind of care) and the number of places on the list; one question; never a second
   message. With no request given it speaks of "the list you asked for". */
export const FOLLOW_UP_LINE = "Nothing else is sent unless you reply, and your reply goes to no community.";
export function followUpLead(req = null, n = null) {
  const kind = req && CARE[req.care];
  const sent = !kind || n === null ? "the list you asked for"
    : n === 0 ? `what the State's record shows for ${kind} in the towns you chose`
    : n === 1 ? `the list with the one ${kind} community` : `the list of ${n} ${kind} communities`;
  const ask = n === 0 ? "Where do things stand now — still looking, found a place elsewhere, or made a choice? If it would help, reply with another town and I'll send what the record shows there."
    : n === 1 ? "Where do things stand now — still looking, visited the place, or made a choice? If it would help, reply with a nearby town and I'll send that list too."
    : n === 2 ? "Where do things stand now — still comparing, visited a place, or made a choice? If it would help, reply and I'll put the two side by side on one page."
    : "Where do things stand now — still comparing, visited a place, or made a choice? If it would help, tell me which two or three you're weighing and I'll put them side by side on one page.";
  return `Hi there,\n\nTwo weeks ago I sent you ${sent}, and you said I could write once. I hope the search is going well.\n\n${ask}`;
}
/* FOLLOW_UP: the later message before "Warmly" where the request is not given; followUpLead(req, n) builds it from the
   request; followUpText(req, n) is the whole message, with the signature and the required lines. */
export const FOLLOW_UP = followUpLead();
export function followUpText(req = null, n = null) {
  return followUpLead(req, n) + "\n\nWarmly,\n" + SIGN.join("\n") + "\n\n" + FOLLOW_UP_LINE + "\n\n" + DEFAULT_LINE + "\n";
}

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

/* The choices as codes, one line, so that the document can be made from them (tools/help_list_pdf.mjs). They are the
   choices of the form and nothing else: no address, no reference. */
export const codes = (req) => JSON.stringify({ care: req.care, towns: [...new Set(req.towns)].sort(), when: req.when, budget: req.budget,
  pay: [...(req.pay || [])].sort(), followUp: !!req.followUp });
/* The attached file is named for the kind of care asked about (version 2). */
export const listFile = (today, care) => `Your-${care === "memory" ? "memory-care" : care === "assisted" ? "assisted-living" : "senior-living"}-list-${today}.pdf`;

/* The unit a place's own line gives for its starting price, as the note may name it. */
const UNITS = ["studio", "one bedroom", "shared suite", "shared room", "shared studio"];
const BANDTXT = { u5: "under $5,000 a month", "5to7": "between $5,000 and $7,500 a month", "7to10": "between $7,500 and $10,000 a month", o10: "over $10,000 a month" };
/* The forms of the note, fullest first (the ladder). */
/* The one sentence on Medicaid when it is named together with own funds or long-term care insurance (ACQ-2091). */
/* The shorter wording of 31 Dec 2026 (ACQ-2094, step b): 14 words in place of 22; nothing else reworded. */
export const MEDICAID_TOO = "One thing to know: Illinois Medicaid doesn't pay in licensed assisted living (details attached).";
const FORMS = [{ ack: 2, tap: 1, units: 1 }, { ack: 2, tap: 0, units: 1 }, { ack: 2, tap: 0, units: 0 }, { ack: 1, tap: 0, units: 1 },
  { ack: 1, tap: 0, units: 0 }, { ack: 0, tap: 0, units: 1 }, { ack: 0, tap: 0, units: 0 }];

export function note(places, req, today, made = answer(places, req, today)) {
  const secs = made.secs, n = made.count;
  const towns = [...new Set(req.towns)].sort(), all = towns.length === TOWNS.length;
  const mail = secs.filter((s) => s.mail), fine = mail.filter((s) => s.lines).map((s) => s.lines[0]), sign = mail.find((s) => s.sign).sign;
  const reply = secs.filter((s) => !s.mail && !s.h && s.lines && /reply DELETE/.test(s.lines[0])).map((s) => s.lines[0])[0];
  const rec = (name) => places.find((p) => p.name === name) || {};
  const own = (name) => name === "Westminster Place" || !!rec(name).same_operator;
  /* A place's short name is a field of its record (help-places.mjs, "short"), never a rule applied to names. */
  const shortName = (name) => rec(name).short || name;
  const listed = secs.filter((s) => s.places).flatMap((s) => s.places.map((p) => ({ town: s.h, ...p })));
  const sheltered = listed.some((p) => isSheltered(rec(p.name)));
  const m = secs[0].lines[0].match(/The State's record shows (\d+|no) (.+?) there\./), what0 = m ? m[2] : "licensed places";
  /* The top range (over $10,000 a month) has no upper end: the note gives the count and the span of the published prices
     and says nothing of inside or below (refreshed 30 Dec 2026). */
  const groups = priceGroups(secs), band = !!BUDGET[req.budget] && req.budget !== "o10";
  const kindWord = CARE[req.care], pays = req.pay || [];
  const amt = (s) => +String(s).replace(/[^\d]/g, "");
  const pick = (ws) => groups.filter((g) => ws.includes(g.where)).flatMap((g) => g.items.map((x) => ({ ...x, kind: g.kind, where: g.where })));
  /* The price a named place prints for this kind of care, taken apart from its own line. */
  const detail = (x) => {
    const p = listed.find((q) => q.name === x.name), pr = parsePrice(val(p, "Starting price it prints"));
    const seg = pr.segs.find((s) => s.kind === x.kind && s.amt === x.from);
    if (!seg) throw new Error("the price of " + x.name + " was not found in its own line");
    const unit = (seg.note || "").split("; ")[0], FEE = /a (community (?:service )?fee) of (\$[\d,]+)/, fm = (seg.note || "").match(FEE) || (pr.fee || "").match(FEE);
    return { name: x.name, town: p.town, amt: seg.amt, month: seg.month, unit: UNITS.includes(unit) ? unit : "", fee: fm ? { label: fm[1], amt: fm[2] } : null };
  };
  const money = (d) => (d.month ? d.amt + " a month" : d.amt + " (not stated as monthly)");
  const bullet = (d, form) => { const nm = shortName(d.name);
    const unit = form.units && d.unit ? d.unit : "";
    /* One bracket: "(studio)", "(not stated as monthly)" or "(studio, not stated as monthly)" (release check of #621). */
    const said = [unit, d.month ? "" : "not stated as monthly"].filter(Boolean).join(", ");
    return `- ${nm}${nm.includes(d.town) ? "" : ", " + d.town} — ${d.month ? d.amt + "/month" : "from " + d.amt}${said ? ` (${said})` : ""}${d.fee ? `, plus a ${d.fee.amt} ${d.fee.label}` : ""}`; };
  /* The same place as words in a sentence, for the page's summary. */
  const prose = (d, form) => { const nm = shortName(d.name);
    return `${nm}${nm.includes(d.town) ? "" : " in " + d.town} (${d.month ? d.amt + " a month" : "from " + d.amt}${form.units && d.unit ? `, ${d.unit}` : ""}${d.month ? "" : ", not stated as monthly"}${d.fee ? `, plus a ${d.fee.amt} ${d.fee.label}` : ""})`; };
  const others = TOWNS.filter((t) => !towns.includes(t) && places.some((p) => p.town === t && fits(p, req.care)));
  const where = all ? "the 17 towns this guide covers" : towns.length <= 3 ? join(towns) : `the ${num(towns.length)} towns you chose`;
  const medicaid = n > 0 && pays.includes("medicaid") && secs.some((s) => s.h === "Paying" && (s.lines || []).some((l) => /^Medicaid\. In Illinois it does not pay in a licensed assisted living place\./.test(l)));
  /* THE NOTE, VERSION 3, MEDICAID WITH OWN FUNDS OR INSURANCE (31 Dec 2026, ACQ-2091, key help-note-medicaid-with-own-funds-20261231):
     when Medicaid is named together with own funds or long-term care insurance and a range is given, the note keeps the
     ordinary finding for the range, then ONE sentence on Medicaid, then the Medicaid question; the short acknowledgment
     keeps it within NOTE_WORDS.flex. Medicaid alone (or with no range) keeps the form where its fact stands first, and so
     does a note whose ordinary finding with the Medicaid sentence would be over NOTE_WORDS.flex even in the short form. */
  /* THE MIXED FORM, VERSION 3 (31 Dec 2026, ACQ-2094, key help-note-mixed-form-decision-20261231): (b) the shorter Medicaid
     sentence; (a) the limit for this form only is NOTE_WORDS.mixed (100) words before "Warmly"; (a2) a note still over it
     names no place: the finding takes the count form and the rest stays; (c) only a note over the limit even in the count
     form takes the Medicaid-first form. The rules for naming a place are unchanged. */
  let mixed = medicaid && (pays.includes("own") || pays.includes("ltci")) && !!BUDGET[req.budget];
  let medFirst = medicaid && !mixed;
  const body = (form, countOnly = false) => {
    const late = req.when === "later" || req.when === "learning";
    const ack = form.ack === 0 ? "I know this search can feel overwhelming, and I'm happy to help make it easier."
      : form.ack === 1 ? "I know finding the right community for someone you love can feel overwhelming. I'm happy to help make that search easier."
      : req.care === "unsure" ? "I know it's hard to search before you know which kind of care fits. I'm happy to help make that easier."
      : late ? `Looking into ${kindWord} ahead of time gives you room to compare, and I'm happy to help make that search easier.`
      : `I know finding the right ${req.care === "memory" ? "memory care" : "assisted living community"} for someone you love can feel overwhelming. I'm happy to help make that search easier.`;
    let find = "", ds = [], priced = false, limited = false, noPrices = false;
    const com = (k) => (k === 1 ? "community" : "communities");
    if (!n) {
      const kind = what0.replace(/^places/, "place").replace(/^licensed places/, "licensed place");
      find = `The State's record shows no ${kind} in ${where}.` + (others.length ? ` It does show ${others.length === 1 ? "one" : "them"} in ${num(others.length)} of the other towns this guide covers, and the attached page names ${others.length === 1 ? "that town" : "those towns"}.` : " The attached page says what the record does show.");
    } else if (n === 1) {
      const p = listed[0], hidden = own(p.name), g1 = pick(["below", "inside", "above", "printed"]);
      const what1 = req.care === "memory" ? "State-licensed community with a memory care program" : req.care === "assisted" ? `community licensed for assisted living${sheltered ? " or sheltered care" : ""}` : `community licensed for assisted living${sheltered ? ", sheltered care" : ""} or memory care`;
      /* Its one price above the range is "nothing inside or below the range": the question of that row (the table's order),
         and the amount without the place's name (release check of #621). */
      const above1 = req.care !== "unsure" && band && g1.length > 0 && g1.every((x) => x.where === "above");
      find = above1 ? "" : `The one ${what1} in ${where} ${hidden ? "is on the attached page" : "is " + shortName(p.name)}.`;
      if (above1) { const d = detail(g1.slice().sort((a, b) => amt(a.from) - amt(b.from))[0]); priced = true; limited = true;
        find = `The one ${what1} in ${where} doesn't publish a starting price ${BANDTXT[req.budget]}; its published starting price is ${money(d)}.`; }
      else if (g1.length && req.care === "unsure") { priced = true;
        /* The kind of care not known: each starting price with its kind of care (release check of #621). */
        const low = (kind) => { const xs = g1.filter((x) => x.kind === kind).sort((a, b) => amt(a.from) - amt(b.from)); return xs.length ? detail(xs[0]) : null; }, al = low("assisted living"), mc = low("memory care");
        find += al && mc && !al.month && !mc.month ? ` Its published starting prices (not stated as monthly) are ${al.amt} for assisted living and ${mc.amt} for memory care.`
          : ` Its published starting prices begin at ${[al ? money(al) + " for assisted living" : "", mc ? money(mc) + " for memory care" : ""].filter(Boolean).join(" and ")}.`; }
      else if (g1.length) { const d = detail(g1.slice().sort((a, b) => amt(a.from) - amt(b.from))[0]); priced = true;
        find += ` It publishes a starting price of ${money(d)}${band && g1[0].where !== "printed" ? `, ${g1[0].where === "inside" ? "within" : g1[0].where} your range` : ""}.`; }
      else { noPrices = true; find += " It doesn't publish a price online, so that's the first thing to ask."; }
    } else if (req.care !== "unsure" && band) {
      const inside = pick(["inside"]), below = pick(["below"]), above = pick(["above"]), aff = inside.concat(below);
      if (aff.length && aff.length <= 3 && !medFirst && !aff.some((x) => own(x.name)) && countOnly) {
        /* (a2) The count form of the mixed note: the same places, no name, no amount. */
        const range = below.length && inside.length ? "within or below your range" : below.length ? "below your range" : "within your range";
        find = `${cap(num(aff.length))} ${com(aff.length)} ${aff.length === 1 ? "publishes a starting price" : "publish a starting price"} ${range}; ${aff.length === 1 ? "it is" : "they are"} marked in the attached list.`; priced = true;
      } else if (aff.length && aff.length <= 3 && !medFirst && !aff.some((x) => own(x.name))) {
        ds = aff.slice().sort((a, b) => a.name.localeCompare(b.name)).map(detail);
        const monthly = ds.every((d) => d.month);
        const range = below.length && inside.length ? "within or below your range" : below.length ? "below your range" : monthly && !mixed ? BANDTXT[req.budget] : "within your range";
        /* With Medicaid and own funds: the shorter finding of the proposal's example G (no kind of care, "within your range"). */
        find = `${cap(num(aff.length))} ${mixed ? "" : kindWord + " "}${com(aff.length)} ${aff.length === 1 ? "publishes a starting price" : "publish starting prices"} ${range}:`; priced = true;
      } else if (aff.length) {
        const k = inside.length || below.length; priced = true;
        find = `${cap(num(k))} of the ${n} ${k === 1 ? `publishes ${an(kindWord)} ${kindWord} starting price` : `publish ${kindWord} starting prices`} ${inside.length ? "within your range" + (below.length ? `, and ${num(below.length)} below it` : "") : "below your range"}. ${aff.length === 1 ? "It's" : "They're"} marked on the attached list.`;
      } else if (above.length) {
        limited = true; priced = true;
        const low = detail(above.slice().sort((a, b) => amt(a.from) - amt(b.from) || a.name.localeCompare(b.name))[0]), quiet = n - new Set(above.map((x) => x.name)).size;
        find = `None of the ${n} publishes ${an(kindWord)} ${kindWord} starting price ${BANDTXT[req.budget]}; the lowest published is ${money(low)}${quiet ? `, and ${num(quiet)} ${quiet === 1 ? "doesn't" : "don't"} publish one` : ""}.`;
      } else { noPrices = true; find = `None of the ${n} publishes ${an(kindWord)} ${kindWord} price, so price is the first thing to ask each one.`; }
    } else {
      const pr = pick(["below", "inside", "above", "printed"]), names = new Set(pr.map((x) => x.name));
      if (!pr.length) { noPrices = true; find = `None of the ${n} publishes ${req.care === "unsure" ? "a" : an(kindWord) + " " + kindWord} price, so price is the first thing to ask each one.`; }
      else if (req.care === "unsure") {
        const low = (kind) => { const xs = pr.filter((x) => x.kind === kind).sort((a, b) => amt(a.from) - amt(b.from)); return xs.length ? detail(xs[0]) : null; }, al = low("assisted living"), mc = low("memory care");
        /* Neither price stated as monthly: said once at the end (refreshed 30 Dec 2026). */
        const both = al && mc && !al.month && !mc.month, say = (d) => (both ? d.amt : money(d));
        find = `Published starting prices begin at ${[al ? say(al) + " for assisted living" : "", mc ? say(mc) + " for memory care" : ""].filter(Boolean).join(" and ")}${both ? " (neither stated as monthly)" : ""}` + (names.size < n ? `; ${num(n - names.size)} of the ${n} ${n - names.size === 1 ? "doesn't" : "don't"} publish one` : "") + "."; priced = true;
      } else {
        const dd = pr.map(detail).sort((a, b) => amt(a.amt) - amt(b.amt)), k = dd.length, monthly = dd.every((d) => d.month); priced = true;
        find = k === 1 ? `One of the ${n} publishes ${an(kindWord)} ${kindWord} starting price: ${money(dd[0])}. The others you'll need to ask.`
          : `${k === n ? (n === 2 ? "Both" : "All " + n) : cap(num(k)) + " of the " + n} publish ${kindWord} starting prices, from ${dd[0].amt} to ${dd[k - 1].amt}${monthly ? " a month" : ""}${k < n ? "; the others you'll need to ask" : ""}.`;
      }
    }
    const tail = [];
    if (priced) tail.push("Additional fees and care costs may apply.");
    if (n >= 2) tail.push(`I've attached ${n === 2 ? "both" : "all " + n} options${mixed ? "" : " for comparison"}${form.tap ? ", with phone numbers you can tap" : ""}.`);
    else if (n === 1) tail.push("I've attached its details.");
    const medic = medFirst ? "One thing to know first: Illinois Medicaid doesn't pay in licensed assisted living. Its route is the Supportive Living Program, in other buildings (details attached)." : "";
    /* THE ONE QUESTION, by what they told us; never one they have already answered (NOTE_QUESTIONS, the first row that applies). */
    const Q = NOTE_QUESTIONS;
    let ask, q;
    if (!n) { q = "town"; ask = Q.town; }
    else if (medicaid) { q = "medicaid"; ask = Q.medicaid; }
    else if (req.care === "unsure") { q = "care"; ask = Q.care; }
    else if (noPrices) { q = "price-unknown"; ask = Q.priceUnknown; }
    else if (limited) { q = "limited"; const how = pays.includes("va") ? PAYS_HOW.va : pays.includes("ltci") ? PAYS_HOW.ltci : PAYS_HOW.other;
      ask = all ? Q.limitedAll(how) : Q.limited(how); }
    else if (n === 1 && !all) { q = "one"; ask = Q.one(listed[0].town); }
    else { const urgent = req.when === "now";
      const base = NOTE_CHOICES.filter((c) => !(c === "affordability" && req.budget === "o10") && !(c === "the level of care" && req.care !== "assisted"));
      const third = urgent ? "" : pays.includes("ltci") ? NOTE_THIRD.ltci : pays.includes("va") ? NOTE_THIRD.va : "";
      const c = third ? base.slice(0, 2).concat([third]) : base.slice(0, 3);
      q = urgent ? "urgent" : "default"; ask = urgent ? Q.urgent(c) : Q.default(c); }
    const bl = ds.map((d) => bullet(d, form));
    /* The page's summary: the note's sentences of fact, with the lines of the named places as words in the sentence. */
    /* A published price is claimed only where one is published (release check of #621). */
    const anyPrice = pick(["below", "inside", "above", "printed"]).length > 0;
    const fact = medic ? [medic, n >= 2 ? `I've attached ${n === 2 ? "both" : "all " + n} options with ${anyPrice ? "their published starting prices" : "their State records"}.`
      : `I've attached the one licensed community there, with ${anyPrice ? "its published price and State record" : "its State record"}.`]
      : [ds.length ? find.replace(/:$/, ": " + join(ds.map((d) => prose(d, form))) + ".") : find].concat(tail);
    if (medic) return { paras: [ack, medic, fact[1], ask], q, fact, bullets: 0 };
    const mid = bl.length ? find + "\n" + bl.join("\n") + (tail.length ? "\n" + tail.join(" ") : "") : [find].concat(tail).join(" ");
    if (mixed) return { paras: [ack, mid, MEDICAID_TOO, ask], q, fact: fact.concat([MEDICAID_TOO]), bullets: bl.length };
    return { paras: [ack, mid, ask], q, fact, bullets: bl.length };
  };
  /* The fullest form inside the limit: first the line on tapping goes, then the units, then the acknowledgment shortens.
     Where even the shortest form is over the limit (a fee to state, three places to name), it is sent up to NOTE_WORDS.flex. */
  let sent = null, used = null;
  /* With Medicaid and own funds: the short acknowledgment only, the unit kept while the note stays within NOTE_WORDS.flex. */
  /* The words of the shortest mixed form tried at each step (named, count), kept with a fallback so the tests can see why. */
  const mixedOver = [];
  if (mixed) for (const countOnly of [false, true]) { let w = 0; for (const form of FORMS.filter((f) => f.ack === 0)) { const b = body(form, countOnly); w = wordCount("Hi there,\n\n" + b.paras.join("\n\n")); if (w <= NOTE_WORDS.mixed) { sent = b; used = { ...form, q: b.q, ...(countOnly ? { count: 1 } : {}), ...(w > NOTE_WORDS.max ? { flex: w } : {}) }; break; } } if (sent) break; mixedOver.push(w); }
  if (mixed && !sent) { mixed = false; medFirst = true; }
  if (!sent) for (const form of FORMS) { const b = body(form); if (wordCount("Hi there,\n\n" + b.paras.join("\n\n")) <= NOTE_WORDS.max) { sent = b; used = { ...form, q: b.q }; break; } }
  if (!sent) { const form = FORMS[FORMS.length - 1], b = body(form), w = wordCount("Hi there,\n\n" + b.paras.join("\n\n")); if (w > NOTE_WORDS.flex) throw new Error("no form of the note stays inside " + NOTE_WORDS.flex + " words: " + w); sent = b; used = { ...form, q: b.q, flex: w }; }
  if (mixedOver.length) used = { ...used, mixedOver };
  const lead = "Hi there,\n\n" + sent.paras.join("\n\n");
  const area = all ? "Evanston and the North Shore" : towns.length <= 3 ? join(towns) : `${num(towns.length)} towns`;
  const subject = n ? `Your ${CARE[req.care]} list: ${n} ${n === 1 ? "community" : "communities"} in ${area}` : `Your ${CARE[req.care]} request for ${all ? area : join(towns)}`;
  const text = lead + "\n\nWarmly,\n" + sign.join("\n") + "\n\n" + [reply, TRUST].concat(fine).join("\n\n") + "\n";
  /* The summary the page shows first: the note's own sentences of fact, without the greeting, the acknowledgment (it
     speaks as a letter) and the question (the page has no one to reply to), and with what is attached to the note said
     as what stands below on the page. With no place in the towns chosen, the page's list names no other town, so the
     summary names them itself (release check of 30 Dec 2026). */
  const summary = sent.fact.map((t) => t.replace(/^One thing to know(?: first)?: /, "").replace(/\(details attached\)/, "(details below)")
    .replace(/^I've attached /, "The list below has ").replace(/, and the attached page names (that town|those towns)\.$/, `: ${join(others)}.`)
    .replace(/The attached page says/, "The list below says").replace(/is on the attached page\./, "is in the list below.").replace(/(?:on|in) the attached list\./, "in the list below."));
  return { subject, lead, text, leadWords: wordCount(lead), words: wordCount(text), used, file: listFile(today, req.care), day: today, groups, summary, codes: codes(req),
    sign, fine, reply, trust: TRUST, listed, placeTowns: [...new Set(listed.map((p) => p.town))], question: sent.paras[sent.paras.length - 1],
    bullets: sent.bullets, followUp: followUpText(req, n) };
}

/* ============================================================
   THE ANSWER ON THE PAGE, IN THE ORDER OF THE LIST  (30 Dec 2026, task ACQ-2057)
   ============================================================
   What /help/ shows after a request, from the same generator and with the same facts as the emailed list
   (tools/help_list_pdf.mjs): (1) the finding first, in one tinted box (costCell and finding, shared with the list);
   (2) a short table: community and town, posted cost for the kind asked about, a phone number that dials; town, then
   name, nothing ranked; (3) the three questions; (4) behind each name, closed until tapped (details and summary,
   readable without script), every line of its record; (5) "Good to know", closed until tapped: the rest of the
   answer, word for word. Every line of onPage(secs) is in it. Links to a place's own site and price page carry
   data-own-site (nav.js counts them once). It ranks and recommends nothing.
   ============================================================ */
/* The invitation on the page, a block of its own after the table (30 Dec 2026, ACQ-2070): two ways to answer, a reply to
   the note that comes by email or a message to the guide's public address. Nothing is sent from the page. */
export const offerHtml = () => `<div class="ha__offer"><p class="ha__offer-q">${esc(OFFER)}</p>`
  + `<p>Reply to the note that comes by email, or write to <a href="mailto:${OFFER_ADDRESS}?subject=${encodeURIComponent(OFFER_SUBJECT)}">${OFFER_ADDRESS}</a> with the subject “${OFFER_SUBJECT}”.</p></div>`;
export function pageHtml(places, req, made) {
  const secs = onPage(made.secs), n = made.count, groups = priceGroups(made.secs);
  const listed = secs.filter((s) => s.places).flatMap((s) => s.places.map((p) => ({ town: s.h, ...p })));
  const towns = [...new Set(req.towns)].sort(), all = towns.length === TOWNS.length;
  const kind = req.care === "unsure" ? "" : CARE[req.care];
  const telOf = (v) => "tel:+1" + v.replace(/\D/g, "");
  const own = ' data-own-site target="_blank" rel="noopener"';
  const out = [];
  if (n) {
    const ownOp = (name) => name === "Westminster Place" || !!(places.find((x) => x.name === name) || {}).same_operator;
    const cells = listed.map((p) => ({ name: p.name, town: p.town, phone: val(p, "Phone"), own: ownOp(p.name), ...costCell(p, req, groups) }));
    const pt = [...new Set(listed.map((p) => p.town))];
    out.push(`<p class="ha__count">${esc(cap(num(n)))} ${n === 1 ? "community" : "communities"} in ${esc(num(pt.length))} ${pt.length === 1 ? "town" : "towns"}${n > 1 ? ", listed by town and then by name" : ""}. Tap a phone number to call.</p>`);
    const { head, sup } = finding(cells, req, n);
    out.push(`<div class="ha__finding"><strong>${esc(head)}</strong><span>${esc(sup)}</span></div>`);
    /* Shown, not folded (release check, 30 Dec 2026): the towns with none, the places left out, and Medicaid when it is the
       only way of paying chosen (the generator puts that before the list). */
    const shown = secs.filter((s) => !s.places && !s.h && s !== secs[0] && !/reply DELETE/.test(s.lines[0])).flatMap((s) => s.lines);
    const medicaidOnly = secs.indexOf(secs.find((s) => s.h === "Paying")) === 1 ? secs[1].lines : [];
    if (shown.length || medicaidOnly.length) out.push(`<div class="ha__note">${shown.concat(medicaidOnly).map((t) => `<p>${link(t)}</p>`).join("")}</div>`);
    const head3 = req.care === "unsure" ? "Starting price posted" : cap(kind) + " cost";
    const row = (c) => `<tr><th scope="row"><span class="ha__nm">${esc(c.name)}</span><span class="ha__tw">${esc(c.town)}</span></th>`
      + `<td><span class="ha__pm${c.posted ? " ha__pm--y" : ""}">${c.main.map(esc).join("<br>")}</span>${c.tag ? `<span class="ha__tag">${esc(c.tag)}</span>` : ""}${c.note.length ? `<span class="ha__pn">${esc(c.note.join(" "))}</span>` : ""}</td>`
      + `<td class="ha__ph"><a class="ha__tel" href="${telOf(c.phone)}">${esc(c.phone)}</a></td></tr>`;
    out.push(`<table class="ha__table"><thead><tr><th scope="col">Community</th><th scope="col">${esc(head3)}</th><th scope="col">Phone</th></tr></thead><tbody>${cells.map(row).join("")}</tbody></table>`);
    const sister = (secs.flatMap((s) => s.lines || []).find((t) => / and Westminster Place have the same operator\.$/.test(t)));
    if (sister) out.push(`<p class="ha__small">${esc(sister)}</p>`);
    out.push(offerHtml());
    const ask = secs.find((s) => s.h === "Ask each one first");
    if (ask) out.push(`<h3 class="ha__h">Three questions for your first call</h3><ol class="ha__q">${ask.lines.slice(1).map((t) => `<li>${esc(t.replace(/^\d+\. /, ""))}</li>`).join("")}</ol>`
      + `<p class="ha__small">${esc(ask.lines[0].replace(/ Three questions by phone save visits:$/, ""))}</p>`);
    const line = (l) => `<p class="ha__l"><strong>${esc(l.k)}:</strong> ` + (l.tel ? `<a class="ha__tel" href="${telOf(l.v)}">${esc(l.v)}</a>`
      : l.u ? `<a href="${esc(l.u)}"${l.own || /^Price/.test(l.k) ? own : ""}>${esc(l.v)}</a>` : esc(l.v)) + esc(l.after || "") + "</p>";
    out.push(`<h3 class="ha__h">Each place in full</h3><p class="ha__small">Tap a name for its address, license, last yearly State inspection and links.</p>`
      + listed.map((p) => `<details class="ha__place"><summary><span class="ha__nm">${esc(p.name)}</span><span class="ha__tw">${esc(p.town)}</span></summary><div class="ha__body">${p.lines.map(line).join("")}</div></details>`).join(""));
  } else {
    const others = TOWNS.filter((t) => !towns.includes(t) && places.some((p) => p.town === t && fits(p, req.care)));
    const none = (secs[0].lines[0].match(/The State's record shows no .+? there\./) || [secs[0].lines[0]])[0].replace(/ there\.$/, ` in ${all ? "the 17 towns this guide covers" : join(towns)}.`);
    out.push(`<div class="ha__finding"><strong>${esc(none)}</strong>${others.length ? `<span>Towns where the record does show them, in alphabetical order among the 17 this guide covers: ${esc(join(others))}.</span>` : ""}</div>`);
    out.push(offerHtml());
  }
  /* Good to know: every other line of the answer, word for word, under its own heading. Lines without a heading of
     their own (the towns with none, the places left out) go under "About this list", wherever the generator put them. */
  const sister = (secs.flatMap((s) => s.lines || []).find((t) => / and Westminster Place have the same operator\.$/.test(t)));
  const p_ = (t) => `<p>${link(t)}</p>`, h4 = (h) => `<h4 class="ha__gh">${esc(h)}</h4>`;
  const loose = secs.filter((s) => !s.places && !s.h && s !== secs[0] && !/reply DELETE/.test(s.lines[0]));
  const gk = [h4("About this list") + [secs[0], ...loose].flatMap((s) => s.lines).map(p_).join("")];
  for (const s of secs) {
    if (s.places || s.h === "Ask each one first" || !s.h) continue;
    gk.push(h4(s.h) + s.lines.filter((t) => !(n && t === sister)).map(p_).join(""));
  }
  for (const s of secs.filter((s) => !s.h && s.lines && /reply DELETE/.test(s.lines[0]))) gk.push(h4("Changes and deleting") + s.lines.map(p_).join(""));
  /* With no place listed there is nothing above it, so it stands open. */
  out.push(`<details class="ha__more"${n ? "" : " open"}><summary>Good to know: timing, paying, what this list cannot tell you, changes and deleting</summary><div class="ha__body">${gk.join("")}</div></details>`);
  return `<div class="ha">${out.join("\n")}</div>`;
}
