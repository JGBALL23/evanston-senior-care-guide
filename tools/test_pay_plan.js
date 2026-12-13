/* Unit tests for the pay plan (pay-plan-data.js and pay-plan.js).
   Run: node tools/test_pay_plan.js
   Walks every combination of the four answers and holds the brief's rules
   (ops/proposals/pay-plan-brief-2026-12-12.md, "Rules that do not bend"):
   no financial question, no financial planning, no promise, the caps, no
   tour link, the six parts, every figure from F or the linked guide, every
   link to a live guide or an allowed host. Then the families A to L. */
"use strict";
const fs = require("fs");
const path = require("path");
const ROOT = path.join(__dirname, "..");
const DATA = require(path.join(ROOT, "pay-plan-data.js"));
const { buildPlan } = require(path.join(ROOT, "pay-plan.js"));

let pass = 0, fail = 0;
const fails = [];
function ok(cond, msg) { if (cond) pass++; else { fail++; const k = msg.replace(/ \{.*/, ""); if (!fails.includes(k) && fails.length < 40) fails.push(k); } }

/* F, read from build-guides.py (string values only, plus the derived
   monthly Aid and Attendance figure). */
const py = fs.readFileSync(path.join(ROOT, "build-guides.py"), "utf8");
const fBlock = py.slice(py.indexOf("\nF = {"), py.indexOf("\n}", py.indexOf("\nF = {")));
const F = {};
for (const m of fBlock.matchAll(/^\s+"([A-Za-z0-9_]+)":\s*"([^"]+)"/gm)) F[m[1]] = m[2];
ok(Object.keys(F).length > 30, "F block read from build-guides.py");

const HOSTS = (() => {
  const src = fs.readFileSync(path.join(ROOT, "check-guides.js"), "utf8");
  const block = src.slice(src.indexOf("const PRIMARY_HOSTS = ["), src.indexOf("];", src.indexOf("const PRIMARY_HOSTS = [")));
  return [...block.matchAll(/^\s*"([a-z0-9.-]+)",/gm)].map((m) => m[1]);
})();
function hostOk(u) {
  try { const h = new URL(u).hostname; return u.startsWith("https://") && HOSTS.some((d) => h === d || h.endsWith("." + d)); }
  catch (e) { return false; }
}
function guideOk(g) { return fs.existsSync(path.join(ROOT, "_dist", g, "index.html")); }

/* 1. The questions ask nothing about money and take nothing typed. */
const MONEY = /income|saving|asset|debt|afford|own (a|the) (home|house|car)|owns? a car|\$|dollar|amount|how much|pension|money/i;
for (const q of DATA.questions) {
  ok(!MONEY.test(q.ask) && !MONEY.test(q.why_asked), "no money in question " + q.id);
  for (const c of q.choices) ok(!MONEY.test(c.label), "no money in choice " + q.id + "/" + c.id);
  ok(!("input" in q) && !("type" in q && /text|number/.test(q.type)), "nothing typed in " + q.id);
}
ok(DATA.questions.length === 4, "four questions");

/* 2. Every resource has the six parts, a door that exists, a live guide. */
const doorIds = new Set(DATA.doors.map((d) => d.id));
for (const r of DATA.resources) {
  for (const k of ["what", "helps", "worth", "qualifies", "start"]) ok(typeof r.parts[k] === "string" && r.parts[k].length > 20, "part " + k + " of " + r.id);
  ok(Array.isArray(r.fit) && r.fit.length > 0, "fit (why it may fit you) of " + r.id);
  ok(doorIds.has(r.door), "door of " + r.id);
  ok(guideOk(r.guide), "guide of " + r.id + " exists: " + r.guide);
  ok(r.official === null || hostOk(r.official), "official host of " + r.id + ": " + r.official);
  ok(r.tag in DATA.tags, "tag of " + r.id);
}
for (const d of DATA.doors) ok(!d.official || hostOk(d.official), "door host " + d.id);
for (const a of DATA.also) { ok(!a.guide || guideOk(a.guide), "also guide " + a.id); ok(!a.official || hostOk(a.official), "also host " + a.id); }
for (const c of DATA.cautions.concat(DATA.will_not_pay)) ok(!c.guide || guideOk(c.guide), "guide of " + c.id);

/* 3. Every combination of answers. */
const choice = (id) => DATA.questions.find((q) => q.id === id).choices.map((c) => c.id);
const hasIds = choice("has");
const subsets = [];
for (let mask = 0; mask < (1 << hasIds.length); mask++) subsets.push(hasIds.filter((_, i) => mask & (1 << i)));

const PROMISE = /you qualify|you are eligible|you('| wi)ll (save|get|receive)|is covered|will pay|guarantee|available to you|you will be accepted/i;
const PLANNING = /\b(sell|selling|borrow|cash in|cash out|surrender|spend(ing)? down|give away|cut back|reverse mortgage|annuit)/i;
const TOUR = /tour|\?tour=|#tour|westminster/i;
const FIG = /\$[0-9]{1,3}(,[0-9]{3})*(\.[0-9]+)?|[0-9]+(\.[0-9]+)?%/g;
const FVALS = new Set(Object.values(F));
const guideFigs = new Map(DATA.resources.map((r) => [r.id, new Set(r.guide_figures)]));
let combos = 0;

for (const care of choice("care")) for (const married of choice("married")) for (const service of choice("service")) for (const has of subsets) {
  const ans = { care, married, service, has };
  const tag = JSON.stringify(ans);
  let plan;
  try { plan = buildPlan(DATA, F, ans); } catch (e) { ok(false, "builds " + tag + ": " + e.message); continue; }
  combos++;
  const all = plan.groups.flatMap((g) => g.resources);
  ok(all.length <= DATA.caps.main_list, "cap main list " + tag);
  ok(plan.calls.length >= 1 && plan.calls.length <= DATA.caps.calls, "1 to 3 calls " + tag);
  ok(all.filter((r) => r.open).length <= DATA.caps.open_first, "open cap " + tag);
  const asideIds = new Set(plan.set_aside.map((s) => s.id));
  ok(!all.some((r) => asideIds.has(r.id)), "set aside never on main list " + tag);
  const text = JSON.stringify(plan);
  ok(!/\{F:/.test(text), "all figures filled " + tag);
  ok(!PROMISE.test(text), "no promise " + tag + " " + (text.match(PROMISE) || [""])[0]);
  ok(!TOUR.test(text), "no tour link " + tag);
  /* planning words only inside the one caution */
  const noCaution = JSON.stringify(Object.assign({}, plan, { cautions: [] }));
  ok(!PLANNING.test(noCaution), "no financial planning " + tag + " " + (noCaution.match(PLANNING) || [""])[0]);
  for (const r of all) {
    const figs = JSON.stringify(r.parts).match(FIG) || [];
    for (const f of figs) ok(FVALS.has(f) || guideFigs.get(r.id).has(f) || f === "$0", "figure " + f + " in " + r.id + " is F or on its guide");
    ok(/^You |^Worth checking/.test(r.fit), "fit line " + r.id);
  }
  if (care !== "unsure") ok(!!plan.context, "cost context for " + care);
  /* Family walk of 13 Dec 2026 (ops/reviews/pay-plan-families.md). */
  ok(!all.some((r) => r.id === "hospice"), "hospice is never a main option " + tag);
  ok(!all.some((r) => r.id === "guide_model") || care === "memory", "GUIDE on the main list only for memory care " + tag);
  ok(!plan.calls.some((c) => c.id === "tce"), "free tax help is not one of the calls " + tag);
  if (care === "rehab" && all.some((r) => r.door === "discharge")) ok(plan.calls[0].id === "discharge", "after a hospital stay the discharge planner is the first call " + tag);
  const ticked = has.filter((h) => h !== "unsure");
  ok(all.filter((r) => r.group === "already").every((r) => !(DATA.resources.find((x) => x.id === r.id).show || {}).has || DATA.resources.find((x) => x.id === r.id).show.has.some((h) => ticked.includes(h))), "'already' lists only what was ticked " + tag);
  ok(/^\d+ options? to check\. \d calls?\.$/.test(plan.headline), "headline shape " + tag);
  /* Supervising review, round 2 (13 Dec 2026). R1: the VA fee caution only
     where service was not answered "No". */
  ok(plan.cautions.some((c) => c.id === "va_fee") === (service !== "no"), "R1 VA caution only when service is not 'No' " + tag);
  /* R2: the questions to ask before signing are not something a call checks. */
  ok(!plan.calls.some((c) => (c.checks || []).includes("Questions to ask before signing") || (c.ask_for || []).some((x) => x.about.includes("Questions to ask before signing"))), "R2 'Questions to ask before signing' is in no call " + tag);
  /* R6: a dollar figure in an also row is an F value, a figure of the
     resource the row stands for, or listed for that row with its official
     page and the words that print it. */
  for (const a of plan.also) {
    const src = DATA.also.find((x) => x.id === a.id);
    const listed = new Set(((src && src.figures) || []).map((x) => x.figure));
    const resFigs = guideFigs.get(a.id) || new Set();
    for (const f of (a.text.match(/\$[0-9]{1,3}(,[0-9]{3})*(\.[0-9]+)?/g) || []))
      ok(FVALS.has(f) || listed.has(f) || resFigs.has(f) || f === "$0", "R6 figure " + f + " in also row " + a.id + " is F, its resource's or listed with its page");
  }
}
/* R6: every listed also-row figure names an approved official page and the
   words that print it. */
for (const a of DATA.also) for (const x of a.figures || []) {
  ok(a.text.includes(x.figure), "R6 listed figure " + x.figure + " appears in also row " + a.id);
  ok(!!x.page && hostOk(x.page), "R6 figure " + x.figure + " of " + a.id + " names an approved official page");
  ok(typeof x.words === "string" && x.words.includes(x.figure), "R6 figure " + x.figure + " of " + a.id + " carries the page's words");
}
ok(combos === 7 * 4 * 4 * 128, "every combination built (" + combos + ")");

/* 4. The families (brief, "The families"). */
const ids = (p) => p.groups.flatMap((g) => g.resources.map((r) => r.id));
const also = (p) => p.also.map((a) => a.id);
function fam(name, ans, want, notWant) {
  const p = buildPlan(DATA, F, ans);
  for (const w of want) ok(ids(p).includes(w) || also(p).includes(w), "family " + name + " sees " + w + " (got " + ids(p).join(",") + ")");
  for (const n of notWant || []) ok(!ids(p).includes(n), "family " + name + " not " + n);
  return p;
}
const A = fam("A", { care: "assisted", married: "single", service: "no", has: ["medicare"] }, ["supportive_living", "msp", "extra_help"], ["va_pension_aa", "medicaid_nh_spouse"]);
ok(A.first_call && A.first_call.id === "helpline", "family A first call is the Senior HelpLine");
fam("C", { care: "nursing", married: "spouse_home", service: "no", has: ["medicare", "medicaid"] }, ["medicaid_nh_spouse", "medicare_snf"]);
fam("D", { care: "assisted", married: "single", service: "spouse", has: ["medicare"] }, ["va_pension_aa", "supportive_living"], ["va_caregiver", "il_veterans_home"]);
fam("E", { care: "home", married: "single", service: "self", has: ["va_health", "medicare"] }, ["va_health_home", "va_caregiver", "ccp"]);
fam("F", { care: "home", married: "single", service: "no", has: ["medicare"] }, ["ccp", "msp", "extra_help"]);
const G = fam("G", { care: "assisted", married: "both_need", service: "no", has: ["medicare", "ltci"] }, ["ltc_policy"]);
ok(ids(G)[0] === "ltc_policy", "family G leads with the policy");
fam("H", { care: "memory", married: "single", service: "no", has: ["medicare", "life"] }, ["life_benefit", "guide_model", "hospice"]);
ok(new Set(A.calls.map((c) => c.phone)).size === A.calls.length, "one call per telephone number");
const I = buildPlan(DATA, F, { care: "unsure", married: "rather_not", service: "unsure", has: ["unsure"] });
ok(I.first_call.id === "helpline", "family I: the free call first");
ok(I.groups.flatMap((g) => g.resources).every((r) => /^Worth checking/.test(r.fit)), "family I: nothing marked as fitting");
fam("J", { care: "rehab", married: "single", service: "no", has: ["medicare"] }, ["medicare_snf", "medicare_home_health"]);
fam("K", { care: "home", married: "single", service: "no", has: ["medicaid"] }, ["medicaid_caseworker", "ccp"]);
fam("L", { care: "adult_day", married: "single", service: "no", has: ["medicare"] }, ["adult_day", "caregiver_support"]);
const empty = buildPlan(DATA, F, {});
ok(empty.calls.length >= 1, "no answers at all still gives a call");

/* 5. Supervising review, round 1 (13 Dec 2026, ops/reviews/pay-plan-supervisor-1.md). */
for (const r of DATA.resources) {
  ok(typeof r.name === "string" && r.name.length > 3 && r.name.length <= 48 && !/\.$/.test(r.name), "M1 short name for " + r.id);
  ok(typeof r.gist === "string" && r.gist.length > 10 && r.gist.length <= 110, "M1 gist of at most 110 characters for " + r.id);
}
ok(DATA.caps.open_first === 1 && DATA.caps.also === 6 && DATA.caps.not_sure_main === 5, "M2/M10 caps: one open, six also rows, five when not sure");
const BRIT_DATA = /\b(\w*(?:subsid|organ|recogn|real|minim|maxim|priorit|special|social|item|penal|author|summar|apolog|final|util|emphas|categor|critic|standard|custom|optim|memor|legal|central|familiar|character|modern|normal|personal|mobil|stabil)is(?:e|es|ed|ing)|\w+isations?|programmes?|centres?|counsell\w*|enrol|enrols|enrolment|licences?|analys(?:e|es|ed|ing))\b/i;
const dataText = JSON.stringify(DATA);
ok(!BRIT_DATA.test(dataText), "M7 US spelling in the whole content model " + (dataText.match(BRIT_DATA) || [""])[0]);
ok(!/only through an enrolled person/.test(dataText), "M6 no wrong 'only' about the paid family helper");
ok(!/pointed to the Home Services Program row/.test(fs.readFileSync(path.join(ROOT, "pay-plan-data.js"), "utf8")), "M8 no pointer to a row that does not exist");
for (const care of choice("care")) for (const married of choice("married")) for (const service of choice("service")) for (const has of subsets) {
  const ans = { care, married, service, has };
  const tag = JSON.stringify(ans);
  const p = buildPlan(DATA, F, ans);
  const all = p.groups.flatMap((g) => g.resources);
  ok(all.filter((r) => r.open).length <= 1 && (!all.length || all[0].open), "M2 only the first option opens " + tag);
  ok(p.also.length <= 6, "M2 six also rows at most " + tag);
  ok(new Set(p.calls.map((c) => c.phone).filter(Boolean)).size === p.calls.filter((c) => c.phone).length, "M3 one call per telephone number " + tag);
  const named = new Set(all.map((r) => /^(Your|A) /.test(r.name) ? r.name.charAt(0).toLowerCase() + r.name.slice(1) : r.name));
  for (const c of p.calls) ok(c.checks.every((n) => named.has(n)), "M3 a call checks only options on this plan " + tag);
  const callable = all.filter((r) => !DATA.calls.not_a_call.includes(r.call));
  if (callable.length && care !== "rehab") {
    const lead = callable.find((r) => !DATA.resources.find((x) => x.id === r.id).own_first);
    const firstDoorCall = lead && p.calls.find((c) => c.checks.some((n) => n.toLowerCase() === lead.name.toLowerCase()));
    ok(!firstDoorCall || p.calls[0] === firstDoorCall || (lead && lead.call === "discharge"), "M3 the call behind the first option comes first " + tag);
  }
  if (care === "unsure") {
    ok(all.length <= 5 && p.narrow === "Answer the first question to narrow this list.", "M10 not sure: five options at most and the narrowing line " + tag);
  } else ok(!p.narrow, "M10 the narrowing line only when not sure " + tag);
  if (p.will_not_pay.some((w) => w.id === "hospice_room_board")) ok(p.also.some((a) => a.id === "hospice") || all.some((r) => r.id === "hospice"), "S3 hospice room and board only with the hospice row " + tag);
  if (care !== "memory" && care !== "nursing") ok(!p.also.some((a) => a.id === "hospice"), "S3 hospice row only for memory care and a nursing home " + tag);
  ok(!p.also.some((a) => a.id === "benefits_check") || care === "home" || care === "adult_day" || care === "unsure", "S5 Benefit Access only for help at home and adult day " + tag);
  ok(!!p.dispute === ["assisted", "memory", "nursing", "rehab"].includes(care), "S7 the dispute row for care homes and rehabilitation " + tag);
}
const Cn = buildPlan(DATA, F, { care: "nursing", married: "spouse_home", service: "no", has: ["medicare", "medicaid"] });
ok(Cn.calls[0].name.startsWith("Illinois Senior HelpLine") && Cn.calls[0].ask_for.some((a) => /legal aid/.test(a.who) && a.about.includes("Medicaid, protecting a husband or wife at home")), "M3 family C: the HelpLine first, asking legal aid about the protections at home");
ok(/Supportive Living/.test(Cn.calls[0].say), "M4 family C: the script for a care home");
const Gn = buildPlan(DATA, F, { care: "assisted", married: "both_need", service: "no", has: ["medicare", "ltci"] });
ok(/^First, use what the person already has: your long-term-care policy\. Call the insurer/.test(Gn.first_use || ""), "M3(d) family G begins with the policy");
const En = buildPlan(DATA, F, { care: "home", married: "single", service: "self", has: ["va_health", "medicare"] });
ok(/Community Care Program assessment/.test(En.calls.find((c) => c.id === "helpline" || c.ask_for.length).say), "M4 help at home: the Community Care Program script");
const Vh = buildPlan(DATA, F, { care: "nursing", married: "single", service: "self", has: ["medicare"] });
ok(Vh.together.some((t) => /Aid and Attendance allowance pays an additional charge/.test(t.text)), "M9 the Veterans' Home and Aid and Attendance pair");

console.log(fail ? fails.join("\n") : "");
console.log(`${pass} passed, ${fail} failed   (pay plan, ${combos} answer combinations)`);
process.exit(fail ? 1 : 0);
