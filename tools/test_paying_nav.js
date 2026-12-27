/* The payment tool (rebuilt 13 Dec 2026, brief version 2): deterministic,
   no-browser checks of what the visitor SEES. Run: node tools/test_paying_nav.js

   tools/test_pay_plan.js holds the rules on the plan object (pay-plan.js
   over pay-plan-data.js). This file holds them on the rendered screens and
   plan (paying-nav.js), on the figures file the build writes, on the four
   places that describe the tool, and on privacy in the source:
   - every question screen: no money word, no text or number input, "Not
     sure" or "Rather not say" offered, why it is asked;
   - every plan, for all 14,336 answer combinations: the six parts present
     for every listed resource, at most eight resources and three calls,
     no promise, no financial planning outside the one caution, no tour
     link, no Westminster Place, every figure an F value or on the linked
     guide, every site link to a page that exists in _dist, every outside
     link https on an allowed host, the disclosure and "nothing decides"
     lines, the worksheet marked optional;
   - the families of the brief, rendered;
   - privacy: no storage, no cookie, nothing written to the address, and the
     only requests are the two unchanged beacons, whose one parameter is the
     arrival channel ?s=, read the way app.js reads it (13 Dec 2026);
   - the descriptions of the tool in index.html, app.js and build-guides.py
     describe the new tool, and "Nothing is decided and no financial details
     are asked for." stands word for word.
   Replaces the old five-card navigator's checks; the PR lists each one. */
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const ROOT = path.join(__dirname, "..");
const DATA = require(path.join(ROOT, "pay-plan-data.js"));
const { buildPlan } = require(path.join(ROOT, "pay-plan.js"));
const NAV = require(path.join(ROOT, "paying-nav.js"));
const FIGS = require(path.join(ROOT, "pay-plan-figures.js"));

let pass = 0, fail = 0;
const fails = [];
function ok(cond, msg) { if (cond) pass++; else { fail++; const k = msg.replace(/ \{.*/, ""); if (!fails.includes(k) && fails.length < 40) fails.push(k); } }
const read = (f) => fs.readFileSync(path.join(ROOT, f), "utf8");

/* F from build-guides.py, and the figures file the build writes from it. */
const py = read("build-guides.py");
const fBlock = py.slice(py.indexOf("\nF = {"), py.indexOf("\n}", py.indexOf("\nF = {")));
const F = {};
for (const m of fBlock.matchAll(/^\s+"([A-Za-z0-9_]+)":\s*"([^"]+)"/gm)) F[m[1]] = m[2];
for (const k of Object.keys(FIGS)) ok(FIGS[k] === F[k], "pay-plan-figures.js " + k + " equals F");
const used = new Set([...(read("pay-plan-data.js") + read("pay-plan.js")).matchAll(/\{F:([A-Za-z0-9_]+)\}/g)].map((m) => m[1]).filter((k) => k in F));
for (const k of used) ok(k in FIGS, "figures file carries " + k);
for (const f of ["pay-plan-data.js", "pay-plan.js", "pay-plan-figures.js", "paying-nav.js"])
  ok(fs.existsSync(path.join(ROOT, "_dist", f)) && read(f) === read(path.join("_dist", f)), "_dist/" + f + " is the same as the root copy");

const HOSTS = (() => {
  const src = read("check-guides.js");
  const block = src.slice(src.indexOf("const PRIMARY_HOSTS = ["), src.indexOf("];", src.indexOf("const PRIMARY_HOSTS = [")));
  return [...block.matchAll(/^\s*"([a-z0-9.-]+)",/gm)].map((m) => m[1]);
})();
function hostOk(u) {
  try { const h = new URL(u).hostname; return u.startsWith("https://") && HOSTS.some((d) => h === d || h.endsWith("." + d)); }
  catch (e) { return false; }
}
function siteOk(href) {
  const p = href.split("#")[0].split("?")[0];
  if (p === "/" || p === "") return true;
  return fs.existsSync(path.join(ROOT, "_dist", p, "index.html")) || fs.existsSync(path.join(ROOT, "_dist", p));
}
const strip = (html) => html.replace(/<[^>]+>/g, " ").replace(/&ldquo;|&rdquo;/g, '"').replace(/&amp;/g, "&").replace(/&[a-z#0-9]+;/g, " ").replace(/\s+/g, " ");

const MONEY = /income|saving|asset|debt|afford|own (a|the) (home|house|car)|owns? a car|\$|dollar|amount|how much|pension|money/i;
const PROMISE = /you qualify|you are eligible|you('| wi)ll (save|get|receive)|is covered|will pay\b|guarantee|available to you|you will be accepted/i;
const PLANNING = /\b(sell|selling|borrow|cash in|cash out|surrender|spend(ing)? down|give away|cut back|reverse mortgage|annuit)/i;
const TOUR = /tour|#tour|\?tour=|westminster|data-tour/i;
/* The site's US-spelling rule (check-guides.js) cannot see text drawn in
   the browser, so the same list is held here on every rendered screen. */
/* Extended 13 Dec 2026 (supervising review M7: "subsidised" was missed):
   -ise verbs of the z family, -isation, enrol and analyse as well. */
const BRIT = /\b(centres?|organis\w*|counsell\w*|ageing|programmes?|colours?|favour\w*|neighbour\w*|licences?|enrol|enrols|enrolment|cheques?|judgement|recognis\w*|authoris\w*|summaris\w*|behaviour\w*|\w+isations?|analys(?:e|es|ed|ing)|(?:itemis|penalis|specialis|socialis|subsidis|realis|minimis|maximis|prioritis|apologis|finalis|utilis|emphasis|categoris|criticis|standardis|customis|optimis|memoris|legalis|centralis|familiaris|characteris|modernis|normalis|personalis|mobilis|stabilis)(?:e|es|ed|ing))\b/i;
const FIG = /\$[0-9]{1,3}(,[0-9]{3})*(\.[0-9]+)?|[0-9]+(\.[0-9]+)?%/g;
const FVALS = new Set(Object.values(F));
const guideFigs = new Map(DATA.resources.map((r) => [r.id, new Set(r.guide_figures || [])]));

/* 1. The question screens. */
for (let s = 0; s < DATA.questions.length; s++) {
  for (const care of [null, "assisted"]) {
    const html = NAV.renderQuestion(DATA, s, { care, married: null, service: null, has: [] });
    const q = DATA.questions[s];
    ok(!/<input|<textarea|<select|contenteditable/i.test(html), "question " + q.id + ": nothing typed, no input element");
    ok(!MONEY.test(strip(html).replace(/Nothing here asks about money\./, "")), "question " + q.id + ": no money word on the screen");
    ok(html.includes("Question " + (s + 1) + " of 4"), "question " + q.id + ": says which of four");
    ok(html.includes("Why we ask: "), "question " + q.id + ": says why it is asked");
    ok(/data-pay-value="(unsure|rather_not)"/.test(html), "question " + q.id + ": a neutral answer is offered");
    ok((html.match(/class="paynav__choice[ "]/g) || []).length === q.choices.length, "question " + q.id + ": every choice is a button");
    ok(!TOUR.test(html), "question " + q.id + ": no tour link");
    ok(!BRIT.test(strip(html)), "question " + q.id + ": US spelling");
    ok(s === 0 || (care ? html.includes("data-pay-change") : !html.includes("data-pay-change")), "question " + q.id + ": the carried care type can be changed");
  }
}
ok(DATA.questions.length === 4, "four questions");

/* 2. Every combination of answers, rendered. */
const choice = (id) => DATA.questions.find((q) => q.id === id).choices.map((c) => c.id);
const hasIds = choice("has");
const subsets = [];
for (let mask = 0; mask < (1 << hasIds.length); mask++) subsets.push(hasIds.filter((_, i) => mask & (1 << i)));
let combos = 0;
const hrefs = new Set();
for (const care of choice("care")) for (const married of choice("married")) for (const service of choice("service")) for (const has of subsets) {
  const ans = { care, married, service, has };
  const tag = JSON.stringify(ans);
  /* Built with the figures file the browser gets, not with F itself, so
     a key the build leaves out fails here as it would for a visitor. */
  let plan;
  try { plan = buildPlan(DATA, FIGS, ans); } catch (e) { ok(false, "plan builds with pay-plan-figures.js " + tag + ": " + e.message); continue; }
  const html = NAV.renderPlan(DATA, plan);
  combos++;
  const text = strip(html);
  const res = html.split('<details class="more paynav__res"').slice(1);
  ok(res.length <= DATA.caps.main_list, "at most eight resources on the main list " + tag);
  ok(res.length === plan.groups.flatMap((g) => g.resources).length, "every listed resource is drawn " + tag);
  for (const r of res) for (const [k] of NAV.PART_LABELS) ok(new RegExp('data-part="' + k + '"><h5>[^<]+</h5><p>[^<]{10,}').test(r), "six parts: " + k + " " + tag);
  ok((html.match(/class="paynav__call[ "]/g) || []).length === plan.calls.length && plan.calls.length <= DATA.caps.calls && plan.calls.length >= 1, "one to three calls " + tag);
  ok((html.match(/<details class="more paynav__res" open/g) || []).length <= DATA.caps.open_first, "at most four open " + tag);
  ok(!/<input|<textarea|<select/i.test(html), "no input on the plan " + tag);
  ok(!PROMISE.test(text), "no promise " + tag + " " + (text.match(PROMISE) || [""])[0]);
  ok(!TOUR.test(html), "no tour link and no Westminster Place " + tag);
  ok(!BRIT.test(text), "US spelling on the plan " + tag + " " + (text.match(BRIT) || [""])[0]);
  const cautionsAt = html.indexOf('data-block="cautions"');
  const noCaution = strip(html.slice(0, cautionsAt) + html.slice(html.indexOf("</section>", cautionsAt)));
  ok(!PLANNING.test(noCaution), "no financial planning outside the caution " + tag + " " + (noCaution.match(PLANNING) || [""])[0]);
  for (const r of plan.groups.flatMap((g) => g.resources)) {
    const figs = JSON.stringify(r.parts).match(FIG) || [];
    for (const f of figs) ok(FVALS.has(f) || guideFigs.get(r.id).has(f) || f === "$0", "figure " + f + " in " + r.id);
  }
  ok(!/\{F:/.test(html), "every figure filled " + tag);
  ok(text.includes("independent educational resource") && text.includes("Nothing here decides eligibility"), "disclosure and 'nothing decides' lines " + tag);
  ok(/Your own numbers, on paper \(optional\)/.test(text), "worksheet marked optional " + tag);
  ok(text.includes("Start with a free call"), "the free call comes first " + tag);
  ok(html.indexOf('data-block="calls"') < html.indexOf('data-block="options"'), "calls before options " + tag);
  for (const m of html.matchAll(/href="([^"]+)"/g)) hrefs.add(m[1]);
}
ok(combos === 7 * 4 * 4 * 128, "every combination rendered (" + combos + ")");
for (const h of hrefs) {
  if (h.startsWith("tel:")) ok(/^tel:[0-9]{10,11}$/.test(h), "phone link " + h);
  else if (h.startsWith("/")) ok(siteOk(h), "site link exists in _dist: " + h);
  else ok(hostOk(h), "outside link https on an allowed host: " + h);
}

/* 3. The families, rendered (brief, "The families"). */
const famHtml = (ans) => NAV.renderPlan(DATA, buildPlan(DATA, FIGS, ans));
const fam = (ans) => strip(famHtml(ans));
const A = fam({ care: "assisted", married: "single", service: "no", has: ["medicare"] });
ok(/Supportive Living/.test(A) && /Medicare Savings Program/.test(A) && /Extra Help/.test(A), "family A sees Supportive Living, the Medicare Savings Program and Extra Help");
ok(/Illinois Senior HelpLine/.test(A.slice(A.indexOf("Start with a free call"), A.indexOf("Start with a free call") + 200)), "family A: the Senior HelpLine is the first call");
ok(!/private pay(ment)? (first|is the)/i.test(A), "family A: private payment is never recommended");
const C = fam({ care: "nursing", married: "spouse_home", service: "no", has: ["medicare", "medicaid"] });
ok(C.includes(F.csra_2026) && C.includes(F.csmna_2026), "family C sees the protections for the wife at home with their figures");
const D = fam({ care: "assisted", married: "single", service: "spouse", has: ["medicare"] });
ok(/Aid and Attendance/.test(D) && D.includes(F.va_networth_limit), "family D sees the survivor's pension and VA's net worth line");
const E = fam({ care: "home", married: "single", service: "self", has: ["va_health", "medicare"] });
ok(/Community Care Program/.test(E) && /Veteran/.test(E), "family E sees VA help at home and the Community Care Program");
const G = famHtml({ care: "assisted", married: "both_need", service: "no", has: ["medicare", "ltci"] });
ok((G.match(/data-res="([a-z_]+)"/) || [])[1] === "ltc_policy", "family G leads with the policy");
const I = fam({ care: "unsure", married: "rather_not", service: "unsure", has: ["unsure"] });
ok(!/You chose|You ticked|You said/.test(I), "family I: nothing marked as fitting");
const J = fam({ care: "rehab", married: "single", service: "no", has: ["medicare"] });
ok(J.includes(F.snf_coins), "family J sees what Medicare pays for rehabilitation, with its figure");

/* 4. Privacy and independence, in the source of the tool. */
const src = ["paying-nav.js", "pay-plan.js", "pay-plan-data.js", "pay-plan-figures.js"].map(read).join("\n");
ok(!/localStorage|sessionStorage|indexedDB|document\.cookie|caches\./.test(src), "no storage of any kind, no cookie");
ok(!/history\.(push|replace)State|location\.search\s*=|location\.href\s*=|location\.assign|location\.replace/.test(src), "nothing written to the address (only the #paying-nav hash, as before)");
ok(!/XMLHttpRequest|sendBeacon|new Image|WebSocket|EventSource/.test(src), "no other way to send anything");
const fetches = [...read("paying-nav.js").matchAll(/fetch\(([^,)]+)/g)].map((m) => m[1].trim());
ok(fetches.length === 1 && fetches[0] === "path", "one fetch, for the beacons only");
ok(JSON.stringify(NAV.BEACONS) === JSON.stringify({ "pay-nav-started": "/t/pay-nav-started.txt", "pay-nav-completed": "/t/pay-nav-completed.txt" }), "the two beacons are unchanged, with no parameters");
for (const b of Object.values(NAV.BEACONS)) ok(fs.existsSync(path.join(ROOT, "_dist", b)), "beacon file exists: " + b);
/* Tracking fix, built 13 Dec 2026, in force with the notice of 27 Dec 2026:
   both beacons carry the arrival
   channel as ?s=, the same token app.js sends with landed, completed and
   planSubmit, so the tool's starts can be read per post and email tag. */
const fakeWin = (search, referrer) => ({ location: { search, hostname: "evanstonseniorcareguide.com" }, document: { referrer: referrer || "" } });
ok(NAV.beaconUrl("pay-nav-started", fakeWin("?ref=fb-evsk-0107-pay", "")) === "/t/pay-nav-started.txt?s=fb-evsk-0107-pay", "a tagged arrival's start beacon carries its tag");
ok(NAV.beaconUrl("pay-nav-completed", fakeWin("?ref=fb-evsk-0107-pay", "")) === "/t/pay-nav-completed.txt?s=fb-evsk-0107-pay", "a tagged arrival's completed beacon carries its tag");
ok(NAV.beaconUrl("pay-nav-started", fakeWin("", "")) === "/t/pay-nav-started.txt?s=direct", "a direct arrival's start beacon carries s=direct");
ok(NAV.beaconUrl("pay-nav-started", fakeWin("?utm_source=News Letter!", "")) === "/t/pay-nav-started.txt?s=newsletter", "utm_source wins and is sanitised as in app.js");
ok(NAV.beaconUrl("pay-nav-started", fakeWin("", "https://www.facebook.com/some/post")) === "/t/pay-nav-started.txt?s=facebook", "an outside referrer gives its host label only, never the URL");
ok(NAV.beaconUrl("pay-nav-started", fakeWin("", "https://evanstonseniorcareguide.com/guides/")) === "/t/pay-nav-started.txt?s=direct", "a same-site referrer is direct");
ok(NAV.beaconUrl("pay-nav-started", fakeWin("?ref=" + "a".repeat(40), "")).endsWith("?s=" + "a".repeat(24)), "the tag is capped at 24 characters");
ok(NAV.beaconUrl("pay-nav-started", null) === "/t/pay-nav-started.txt?s=direct", "no window: s=direct, no error");
ok(NAV.beaconUrl("bogus", fakeWin("", "")) === null, "only the two beacons exist");
ok(/const path = beaconUrl\(name, root\);/.test(read("paying-nav.js")), "beacon() fetches the tagged URL");
{ const app = read("app.js"); const nav = read("paying-nav.js");
  const body = (s, from) => s.slice(s.indexOf("const params = new URLSearchParams", s.indexOf(from)), s.indexOf("return clean || \"direct\";", s.indexOf(from)));
  const norm = (s) => s.replace("w.document && w.document.referrer", "document.referrer").replace("new URL(w.document.referrer)", "new URL(document.referrer)").replace(/\bw\./g, "window.").replace(/\s+/g, " ").trim();
  ok(norm(body(nav, "function channel(w)")) === norm(body(app, "function channel()")), "the tool reads the channel the same way app.js does"); }
ok(!/tour|westminster/i.test(read("paying-nav.js").replace(/\/\*[\s\S]*?\*\//g, "")), "no tour link or Westminster Place in the tool's code");

/* 5. The assessment's entry button still carries its care type. */
ok(NAV.normalizeCare("assisted") === "assisted" && NAV.normalizeCare("memory") === "memory" && NAV.normalizeCare("skilled") === "nursing" && NAV.normalizeCare("rehab") === "rehab", "the assessment's care types map onto question one");
ok(NAV.normalizeCare("independent") === null && NAV.normalizeCare("no_need") === null && NAV.normalizeCare("unsure") === null && NAV.normalizeCare("bogus") === null, "anything else starts at question one with nothing assumed");
ok(/data-pay-nav-care="/.test(read("app.js")) && /href="#paying-nav"/.test(read("app.js")), "the entry button and its address are unchanged");

/* 6. The four places that describe the tool. */
const index = read("index.html");
ok(/Nothing is decided and\s+no financial details are asked for\./.test(index), "the home page keeps 'Nothing is decided and no financial details are asked for.'");
ok(!/five main ways|three short questions|three-question/i.test(index + read("app.js") + py.slice(py.indexOf("def pay_nav_line"), py.indexOf("def pay_nav_line") + 900)), "no description of the old tool is left");
ok(/Four short questions, none about money/.test(index) && /Four short questions, none about money/.test(read("app.js")) && /four short questions, none/.test(py), "the three descriptions describe the new tool");
ok(/<script src="pay-plan-figures\.js"><\/script>\s*<script src="pay-plan-data\.js"><\/script>\s*<script src="pay-plan\.js"><\/script>\s*<script src="paying-nav\.js"><\/script>/.test(index), "the home page loads the figures, the data and the builder before the tool");
ok(/href="\/\?pay=guide#paying-nav"/.test(read("_dist/guides/illinois-supportive-living-program/index.html")), "the guides' link address is unchanged");

console.log(fail ? fails.join("\n") : "");
console.log(`${pass} passed, ${fail} failed   (payment tool screens, ${combos} answer combinations)`);
process.exit(fail ? 1 : 0);
