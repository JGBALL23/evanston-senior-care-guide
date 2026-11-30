/* test_cost_calculator.mjs: the care cost calculator (ESCG worker, project
   PJ09, 30 Nov 2026). Pins (1) the five yearly figures the page offers to the
   F block of build-guides.py, (2) the arithmetic against worked examples from
   research/care-cost-calculator.md, (3) that calc.js makes no network request
   and stores nothing, and (4) that the figures are in the HTML without
   JavaScript and the controls ship hidden.
   Run: node tools/test_cost_calculator.mjs */
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
let pass = 0, fail = 0;
const check = (name, ok, info) => { if (ok) pass++; else { fail++; console.log("FAIL " + name + (info ? " :: " + info : "")); } };

const py = fs.readFileSync(path.join(ROOT, "build-guides.py"), "utf8");
const fig = (k) => { const m = py.match(new RegExp('"' + k + '": "\\$([0-9,]+)"')); return m ? Number(m[1].replace(/,/g, "")) : NaN; };
const F = { al: fig("al_annual"), nhs: fig("nh_semi_annual"), nhp: fig("nh_private_annual"), home: fig("inhome_annual"), day: fig("adult_day_annual") };
const SURVEY = { al: 74628, nhs: 99645, nhp: 110595, home: 82368, day: 23725 };
Object.keys(SURVEY).forEach((k) => check("F holds the survey's Illinois yearly figure: " + k, F[k] === SURVEY[k], String(F[k])));
check("monthly assisted living figure is the yearly one over 12", fig("al_median") * 12 === F.al);
check("monthly semi-private figure is the yearly one over 12 (rounded)", Math.round(F.nhs / 12) === fig("nh_semi"));
check("monthly private figure is the yearly one over 12 (rounded)", Math.round(F.nhp / 12) === fig("nh_private"));
check("home care yearly figure is $36 x 44 hours x 52 weeks", fig("inhome_hourly") * 44 * 52 === F.home);

const page = fs.readFileSync(path.join(ROOT, "_dist/guides/senior-care-cost-calculator/index.html"), "utf8");
const opts = [...page.matchAll(/<option value="([a-z]+)" data-annual="(\d+)"/g)].map((m) => [m[1], Number(m[2])]);
check("the page offers the five kinds of care", opts.length === 5, JSON.stringify(opts));
opts.forEach(([k, v]) => check("page figure equals F: " + k, v === F[k], String(v)));
Object.keys(SURVEY).forEach((k) => check("yearly figure printed for readers without JavaScript: " + k,
  page.indexOf("$" + SURVEY[k].toLocaleString("en-US") + " a year") !== -1));
check("controls ship hidden; calc.js reveals them", /<div id="costCalc" hidden>/.test(page));
check("the page loads calc.js", page.indexOf('<script src="/calc.js"></script>') !== -1);
check("no form element, so nothing can be submitted", !/<form\b/i.test(page));
check("every result names its source and that it is not an Evanston figure",
  (page.match(/Not an Evanston figure; ask each provider for a written quote\./g) || []).length === 5);

const c = require(path.join(ROOT, "calc.js"));
check("assisted living, 3 years, 0% = $223,884", c.money(c.estimate(F.al, 3, 0).total) === "$223,884");
check("assisted living, 3 years, 3% = $230,668", c.money(c.estimate(F.al, 3, 3).total) === "$230,668");
check("first year is the yearly figure", c.estimate(F.nhs, 5, 4).first === F.nhs);
check("home care at 44 hours is the survey figure", c.yearly("home", F.home, 44, 5) === F.home);
check("home care at 20 hours is $36 x 20 x 52", Math.round(c.yearly("home", F.home, 20, 5)) === 36 * 20 * 52);
check("adult day at 5 days is the survey figure", c.yearly("day", F.day, 44, 5) === F.day);
check("years and increase are clamped", c.clamp("99", 1, 10, 3) === 10 && c.clamp("x", 0, 15, 0) === 0);

const js = fs.readFileSync(path.join(ROOT, "calc.js"), "utf8").replace(/\/\*[\s\S]*?\*\//g, "");
check("calc.js makes no network request and stores nothing",
  !/fetch\(|XMLHttpRequest|sendBeacon|localStorage|sessionStorage|document\.cookie|indexedDB|new Image|\.src\s*=|\/t\//.test(js));
check("published calc.js matches the source",
  fs.readFileSync(path.join(ROOT, "_dist/calc.js"), "utf8") === fs.readFileSync(path.join(ROOT, "calc.js"), "utf8"));

console.log(`\n  ${pass} passed, ${fail} failed   (cost calculator)`);
process.exit(fail ? 1 : 0);
