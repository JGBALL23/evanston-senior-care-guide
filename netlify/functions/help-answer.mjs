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
export const TOWNS = ["Bannockburn", "Deerfield", "Des Plaines", "Evanston", "Glencoe", "Glenview", "Highland Park",
  "Highwood", "Kenilworth", "Lake Bluff", "Lake Forest", "Lincolnwood", "Morton Grove", "Niles", "Norridge",
  "Northbrook", "Northfield", "Park Ridge", "Skokie", "Wilmette", "Winnetka"];
/* 2 Jan 2027 (ESCG worker ACQ-2118): Des Plaines, Niles, Norridge and Park Ridge added; every sentence that counts the
   towns takes its number from TOWNS.length. */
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
  const n = fit.length, where = towns.length === TOWNS.length ? `the ${TOWNS.length} towns this guide covers` : join(towns);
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
  out.push({ lines: ["If something is missing, or a place tells you otherwise, reply to the email and it is looked up again. To have our emails deleted, reply DELETE: they are deleted within one working day, and the website's own copy within 30 days of your request. "
    + (req.followUp ? "As you asked, one more message comes in about three days. Nothing else is sent unless you reply." : "Nothing more is sent unless you reply.")] });
  /* The email says who sends it and how it was made. The page /help/ says both itself, so what it shows leaves these out (onPage). */
  out.push({ mail: true, lines: [MADE] });
  out.push({ mail: true, lines: [`${SAID} Full disclosure: ${SITE}/sourcing/#disclosure`] });
  out.push({ mail: true, lines: [DEFAULT_LINE] });
  out.push({ mail: true, sign: ["Joseph Gonzales", "Founder, Evanston Senior Care Guide"] });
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
  const area = towns.length === TOWNS.length ? "and near Evanston" : join(towns);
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
  if (req.care !== "unsure" && BUDGET[req.budget]) for (const w of ["below", "inside", "above"]) {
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
  const kind = req.care === "unsure" ? "" : CARE[req.care], k = kind ? kind + " " : "", band = BUDGET[req.budget];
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
   THE SHORT NOTE  (30 Dec 2026, task ACQ-2051; the rules of the private table row named in the task, taken from
   the prototype in ops/proposals/family-note-prototype on the branch ops/operator-state)
   ============================================================
   The emailed copy of an answer is a short note with the complete answer attached as one document
   (tools/help_list_pdf.mjs makes the document from the codes below). Every fact in the note comes from answer(): the
   note only chooses what to say first. VERSION 2 (30 Dec 2026, task ACQ-2056, the prototype's version 2): 50 to 80
   words before the signature (NOTE_WORDS), in this order: one sentence that acknowledges the situation without
   assuming who the care is for; what the attached list holds, for the kind of care and the towns chosen; with a range
   given, what the posted starting prices say against it (one or two places are named, with their prices, only when
   they are inside the range and none is Westminster Place or a place marked same_operator; otherwise counts); ONE
   question: the invitation to ask for help comparing (OFFER_MAIL; it replaced the questions chosen by timing on 30 Dec
   2026, task ACQ-2070), which promises only a comparison from the same records. After the signature, word
   for word: the reply and DELETE line, one line with three safeguards, the sentence on how the answer was made, the
   disclosure sentence with its link, the default line. It ranks and recommends nothing.
   ============================================================ */
const NUM = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"];
const num = (n) => (n <= 12 ? NUM[n] : String(n));
export const wordCount = (t) => t.trim().split(/\s+/).filter(Boolean).length;
/* The words of the note before the signature (version 2, 30 Dec 2026). */
export const NOTE_WORDS = { min: 50, max: 80 };
const an = (w) => (/^[aeiou]/i.test(w || "") ? "an" : "a");
export const TRUST = "Nothing here is a recommendation, no place pays to be listed, and your request was passed to no community.";
/* THE INVITATION (30 Dec 2026, task ACQ-2070; the owner's own words of that day, kept in the private table). It is an
   offer, made once on each thing a family sees: the emailed note (as its one question, in place of the questions chosen
   by timing), the first page of the list, the answer on /help/, the later message and one line before the form. Nothing
   waits for it and nothing is shown later or less without it. It promises a comparison of the listed places on what the
   person names, from the same records, and nothing more: no ranking, no recommendation, no tour, no introduction. */
export const OFFER = "Would you like help narrowing down your options? Tell us what matters most to your family, and we'll help you compare them.";
export const OFFER_MAIL = OFFER + " Just reply to this email.";
export const OFFER_LIST = "Reply to the email this list came with.";
export const OFFER_ADDRESS = "hello@evanstonseniorcareguide.com";
export const OFFER_SUBJECT = "Help comparing";
export const OFFER_FORM = "After the list, you can ask for help comparing the places. Nothing depends on asking.";
/* The later message, sent once and only to whoever ticked the box: about three days after the request (requests before
   1 Jan 2027 ticked "about two weeks" and keep the day stored with them). It asks one question and wants no answer. */
export const FOLLOW_UP_KIND = { assisted: "an assisted living list", memory: "a memory care list", unsure: "a senior living list" };
export const followUpLead = (care) => `Hi there,\n\nA few days ago you asked for ${FOLLOW_UP_KIND[care] || FOLLOW_UP_KIND.unsure} and said I could write once more.\n\n`
  + "How is the search going? If it would help, I can narrow the list, explain the costs, or put together questions for the places you are considering. "
  + "A few words is enough. If you are all set, there is no need to reply.";
export function followUpText(care) {
  return followUpLead(care) + "\n\nWarmly,\nJoseph Gonzales\nFounder, Evanston Senior Care Guide\n\n" + DEFAULT_LINE + "\n";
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

const ACK = {
  memory: ["Looking into memory care is a lot to take on, so here is the short version.", "Looking into memory care is a lot to take on."],
  assisted: ["Looking into assisted living is a lot to take on, so here is the short version.", "Looking into assisted living is a lot to take on."],
  unsure: ["Not knowing yet which kind of care fits is normal, so here is the short version.", "Not knowing yet which kind of care fits is normal."]
};

/* The choices as codes, one line, so that the document can be made from them (tools/help_list_pdf.mjs). They are the
   choices of the form and nothing else: no address, no reference. */
export const codes = (req) => JSON.stringify({ care: req.care, towns: [...new Set(req.towns)].sort(), when: req.when, budget: req.budget,
  pay: [...(req.pay || [])].sort(), followUp: !!req.followUp });
/* The attached file is named for the kind of care asked about (version 2). */
export const listFile = (today, care) => `Your-${care === "memory" ? "memory-care" : care === "assisted" ? "assisted-living" : "senior-living"}-list-${today}.pdf`;

export function note(places, req, today, made = answer(places, req, today)) {
  const secs = made.secs, n = made.count;
  const towns = [...new Set(req.towns)].sort(), all = towns.length === TOWNS.length;
  const mail = secs.filter((s) => s.mail), fine = mail.filter((s) => s.lines).map((s) => s.lines[0]), sign = mail.find((s) => s.sign).sign;
  const reply = secs.filter((s) => !s.mail && !s.h && s.lines && /reply DELETE/.test(s.lines[0])).map((s) => s.lines[0])[0];
  const rec = (name) => places.find((p) => p.name === name) || {};
  const own = (name) => name === "Westminster Place" || !!rec(name).same_operator;
  const listed = secs.filter((s) => s.places).flatMap((s) => s.places.map((p) => ({ town: s.h, ...p })));
  const sheltered = listed.some((p) => isSheltered(rec(p.name)));
  const m = secs[0].lines[0].match(/The State's record shows (\d+|no) (.+?) there\./), what0 = m ? m[2] : "licensed places";
  const groups = priceGroups(secs), band = !!BUDGET[req.budget];
  const others = TOWNS.filter((t) => !towns.includes(t) && places.some((p) => p.town === t && fits(p, req.care)));
  /* The chosen towns with a listed place, and those without (2 Jan 2027, task ACQ-2116): the subject names only towns
     with a match, and with up to three towns chosen the sentence about the attachment says which has none. */
  const placeTowns = towns.filter((t) => listed.some((p) => p.town === t)), noneIn = n && !all && towns.length <= 3 ? towns.filter((t) => !placeTowns.includes(t)) : [];
  const body = (form) => {
    /* With a town that has none named (ACQ-2116), the count is said of the towns that have a place: "in Deerfield; none is in Bannockburn". */
    const gap = n && noneIn.length && form.none !== 0 ? `; none is in ${join(noneIn)}` : "", at = gap ? placeTowns : towns;
    const where = all ? `the ${TOWNS.length} towns this guide covers` : (at.length <= 2 || (form.towns && at.length <= 4) ? join(at) : `the ${num(at.length)} towns you chose`);
    const s = [ACK[req.care][form.ack ? 0 : 1]];
    if (!n) {
      const kind = what0.replace(/^places/, "place").replace(/^licensed places/, "licensed place");
      s.push(`The State's record shows no ${kind} in ${where}.`);
      s.push(others.length ? `It does show ${others.length === 1 ? "one" : "them"} in ${num(others.length)} of the other towns this guide covers, and the attached page names ${others.length === 1 ? "that town" : "those towns"}.` : "The attached page says what the record does show.");
      /* The offer of another town's list stays, as a statement (release check of ACQ-2070): the invitation is the one question. */
      if (form.again !== 0) s.push(others.length ? `Reply with ${others.length === 1 ? "a yes" : "one of them"} and I'll send that list.` : "Reply with a town outside these and I'll say what the record shows there.");
      s.push(OFFER_MAIL);
      return s;
    }
    const com = n === 1 ? "community" : "communities";
    const what = req.care === "memory" ? `State-licensed ${com} with a memory care program`
      : req.care === "assisted" ? `${com} licensed for assisted living${sheltered ? " or sheltered care" : ""}`
      : `${com} licensed for assisted living${sheltered ? ", sheltered care" : ""} or memory care`;
    s.push(n === 1 ? `The attached page has the one ${what} in ${where}, with its phone number${groups.some((g) => g.where !== "silent") ? ", posted price" : ""} and State record${gap}.`
      : `The attached list has ${n === 2 ? "both" : "all " + n} ${what} in ${where}${form.tap === 0 ? "" : ", with phone numbers you can tap"}${gap}.`);
    const named = (xs) => join(xs.map((x) => `${x.name} (from ${x.from})`)), posts = (k) => (k === 1 ? "posts" : "post");
    if (req.care !== "unsure" && band) {
      const pick = (w) => groups.filter((g) => g.where === w).flatMap((g) => g.items), inside = pick("inside"), below = pick("below"), above = pick("above");
      if (n === 1) s.push(inside.length ? "Its starting price is inside your range." : below.length ? "Its starting price is below your range." : above.length ? "Its starting price is above your range." : `It posts no ${CARE[req.care]} price online${form.ask === 0 ? "" : ", so that is the first thing to ask"}.`);
      else if (inside.length && inside.length <= 2 && form.names && !inside.some((x) => own(x.name))) s.push(`${cap(num(inside.length))} ${posts(inside.length)} a starting price inside your range: ${named(inside)}.`);
      else if (inside.length) s.push(`${cap(num(inside.length))} ${posts(inside.length)} a starting price inside your range.`);
      else if (below.length || above.length) s.push(`None posts a starting price inside your range: ${[below.length ? `${num(below.length)} ${below.length === 1 ? "starts" : "start"} below it` : "", above.length ? `${num(above.length)} ${above.length === 1 ? "starts" : "start"} above it` : ""].filter(Boolean).join(" and ")}.`);
      else s.push(`None posts ${an(CARE[req.care])} ${CARE[req.care]} price online, so that is the first thing to ask.`);
    } else {
      const k = new Set(groups.filter((g) => g.where !== "silent").flatMap((g) => g.items.map((x) => x.name))).size;
      s.push(n === 1 ? (k ? "It posts a starting price." : `It posts no price online${form.ask === 0 ? "" : ", so that is the first thing to ask"}.`)
        : k === n ? "All of them post a starting price." : k ? `${cap(num(k))} of them ${posts(k)} a starting price; the others you will need to ask.` : "None posts a price online, so that is the first thing to ask.");
    }
    s.push(OFFER_MAIL);
    return s;
  };
  /* The fullest form that stays inside the limit. */
  let sent = null, used = null;
  const forms = [{ ack: 1, towns: 1, names: 1 }, { ack: 1, towns: 0, names: 1 }, { ack: 1, towns: 1, names: 0 }, { ack: 1, towns: 0, names: 0 }, { ack: 0, towns: 0, names: 1 }, { ack: 0, towns: 0, names: 0 }, { ack: 0, towns: 0, names: 0, tap: 0 }, { ack: 1, towns: 0, names: 0, tap: 0, again: 0 }, { ack: 0, towns: 0, names: 0, tap: 0, again: 0 },
    /* 2 Jan 2027 (ESCG worker ACQ-2118): with two-word town names (Des Plaines, Park Ridge) a one-place note that names
       the town with none can pass the limit by a word; the last form drops only the clause after "online". */
    { ack: 0, towns: 0, names: 0, tap: 0, again: 0, ask: 0 }];
  /* Every form with the town that has none named first; only when none fits, the same forms without it (ACQ-2116). */
  for (const form of forms.concat(forms.map((f) => ({ ...f, none: 0 })))) {
    const b = body(form);
    if (wordCount("Hello, " + b.join(" ")) <= NOTE_WORDS.max) { sent = b; used = form; break; }
  }
  if (!sent) throw new Error("no form of the note stays inside " + NOTE_WORDS.max + " words");
  const lead = "Hello,\n\n" + sent[0] + "\n\n" + sent.slice(1, -1).join(" ") + "\n\n" + sent[sent.length - 1];
  /* With a match, the subject names only the chosen towns that have a listed place (ACQ-2116); same wording rules. */
  const inSubject = n ? placeTowns : towns;
  const area = all ? "and near Evanston" : inSubject.length <= 3 ? join(inSubject) : `${num(inSubject.length)} towns`;
  const subject = n ? `Your ${CARE[req.care]} list: ${n} ${n === 1 ? "community" : "communities"} in ${area}` : `Your ${CARE[req.care]} request for ${all ? "Evanston and nearby towns" : join(towns)}`;
  const text = lead + "\n\n" + sign.join("\n") + "\n\n" + [reply, TRUST].concat(fine).join("\n\n") + "\n";
  /* The summary the page shows first: the note's own sentences of fact, without the greeting, the first sentence (it
     speaks as a letter) and the question (the page has no one to reply to). With no place in the towns chosen, the
     page's list names no other town, so the summary names them itself (release check of 30 Dec 2026). */
  const summary = sent.slice(1, -1).filter((t) => !/^Reply with /.test(t)).map((t) => t.replace(/^The attached (list|page)/, "The list below")
    .replace(/, and the attached page names (that town|those towns)\.$/, `: ${join(others)}.`));
  return { subject, lead, text, leadWords: wordCount(lead), words: wordCount(text), used, file: listFile(today, req.care), day: today, groups, summary, codes: codes(req),
    sign, fine, reply, trust: TRUST, listed, placeTowns };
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
    const none = (secs[0].lines[0].match(/The State's record shows no .+? there\./) || [secs[0].lines[0]])[0].replace(/ there\.$/, ` in ${all ? `the ${TOWNS.length} towns this guide covers` : join(towns)}.`);
    out.push(`<div class="ha__finding"><strong>${esc(none)}</strong>${others.length ? `<span>Towns where the record does show them, in alphabetical order among the ${TOWNS.length} this guide covers: ${esc(join(others))}.</span>` : ""}</div>`);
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
