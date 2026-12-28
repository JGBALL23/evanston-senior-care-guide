/* Writes the page /senior-living-prices/ from data/help-places.json (assisted living and
   memory care) and data/printed-prices.json (independent living): what each place prints
   about its price on its own site, one rule for all of them.

   Run:  node tools/build_prices.mjs      then python3 build-guides.py, which copies the page.

   Every place has the same lines in the same order: one line for each kind of care it
   offers. A kind without a printed price says so. Towns and places stand in alphabetical
   order. "a month" stands only where the place's page says it. The build says which
   entries have one reader; the page is not published while any has. */
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { TOWNS, sortKey, join, words } from "../netlify/functions/help-answer.mjs";

const PLACES = JSON.parse(readFileSync("data/help-places.json", "utf8"));
const IND = JSON.parse(readFileSync("data/printed-prices.json", "utf8"));
const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;").replace(/'/g, "&rsquo;");
const usd = (n) => "$" + n.toLocaleString("en-US");
const slug = (t) => t.toLowerCase().replace(/^the /, "").replace(/\(.*?\)/g, "").trim().replace(/[^a-z0-9]+/g, "-");

const offersCare = (p) => ({ assisted: !!(p.units.permanent || p.units.floating || p.sheltered), memory: p.program === "Yes" || !!p.memory_elsewhere });
const starting = (x) => `from ${usd(x[0])}${x[2] === "" ? "" : " a month"}${x[1] ? ` (${x[1]})` : ""}`;
function independent(x) {
  if (x.fee) return `entrance fee from ${usd(x.fee)} (${x.note}). It also has a monthly fee, amount not printed`;
  if (x.from) return `from ${usd(x.from)}${x.period ? " " + x.period : ""}${x.note ? ` (${x.note})` : ""}`;
  return x.entrance ? "an entrance fee and a monthly fee, no amount printed" : "no price printed";
}

const all = PLACES.map((p) => {
  const has = offersCare(p), pr = p.price || {}, lines = [];
  if (has.assisted) lines.push(["Assisted living", pr.assisted ? starting(pr.assisted) : "no price printed"]);
  if (has.memory) lines.push(["Memory care", pr.memory ? starting(pr.memory) : "no price printed"]);
  const ind = IND.independent[p.name], offers = (p.campus || []).some((c) => c.includes("independent"));
  if (ind) lines.push(["Independent living", independent(ind)]); else if (offers) lines.push(["Independent living", "no price printed"]);
  if (pr.fee) lines.push(["One-time fee", `${usd(pr.fee)} for assisted living and memory care`]);
  if (pr.other) lines.push(["Without naming the kind", `rates starting at ${usd(pr.other)}`]);
  if (!p.price) lines.push(["Its own site", "none found"]);
  const pages = [...new Set([pr.url, ind && ind.url].filter(Boolean))];
  return { name: p.name, town: p.town, address: p.address, lines, pages, contact: p.contact, month: ["assisted", "memory"].some((k) => pr[k] && pr[k][2] === "") || !!pr.other || !!(ind && ind.from && !ind.period),
    twice: (p.own_site_by || []).length > 1 && (!ind || IND.read_by.length > 1), assisted: has.assisted && (pr.assisted || [0])[0], memory: has.memory && (pr.memory || [0])[0], ind };
}).concat(IND.only_independent.map((p) => ({ name: p.name, town: p.town, address: p.address, contact: p.contact, pages: [p.independent.url],
  lines: [["Independent living", independent(p.independent)]], twice: IND.read_by.length > 1, assisted: false, memory: false, ind: p.independent, month: false })));
all.sort((a, b) => (a.town + "|" + sortKey(a.name) < b.town + "|" + sortKey(b.name) ? -1 : 1));

const read = words(IND.read), range = (xs) => `from ${usd(Math.min(...xs))} to ${usd(Math.max(...xs))}`;
const kind = (k) => { const o = all.filter((p) => p[k] !== false), y = o.map((p) => p[k]).filter(Boolean); return { of: o.length, n: y.length, range: range(y) }; };
const A = kind("assisted"), M = kind("memory");
const rents = all.filter((p) => p.ind && p.ind.from).map((p) => p.ind.from), fees = all.filter((p) => p.ind && p.ind.fee).map((p) => p.ind.fee);
const shared = ["", "One", "Two", "Three", "Four", "Five", "Six"][PLACES.filter((p) => p.price && p.price.memory && /^shared/.test(p.price.memory[1])).length];
const silent = all.filter((p) => !p.lines.some(([, v]) => /\$/.test(v))).length;

const card = (p) => `      <li class="place" id="${slug(p.name)}">
        <h3 class="place__name">${esc(p.name)}</h3>
        <p class="place__addr">${esc(p.address)}, ${p.town}</p>
        <p class="place__fact">${p.lines.map(([k, v]) => `${k}: ${esc(v)}`).join("<br />\n          ")}</p>${p.month ? `\n        <p class="place__src">Its page does not say &ldquo;a month&rdquo;.</p>` : ""}
        <p class="place__acts">${p.pages.map((u, i) => `<a class="place__go" href="${u}" target="_blank" rel="noopener" data-own-site>${p.pages.length > 1 ? (i ? "Its page on independent living" : "Its page on care") : "Its own page"} <span aria-hidden="true">&#8599;</span></a>`).join("\n          ") || "No site of its own was found. Call its number on the State&rsquo;s record."}</p>
      </li>`;
const towns = TOWNS.filter((t) => all.some((p) => p.town === t)), without = TOWNS.filter((t) => !towns.includes(t));

const shell = readFileSync("help/index.html", "utf8");
const TITLE = "Senior Living Prices near Evanston, IL: What Each Place Prints", URL_ = "https://evanstonseniorcareguide.com/senior-living-prices/";
const DESC = `Assisted living, memory care and independent living in Evanston and nearby towns: the starting price or entrance fee each place prints on its own site, read ${read}.`;
const head = shell.slice(0, shell.indexOf('<main class="band" id="main">'))
  .replace(/<title>[^<]*<\/title>/, `<title>${TITLE}</title>`).replace(/(<meta name="description" content=")[^"]*/, `$1${esc(DESC)}`)
  .replace(/(<link rel="canonical" href=")[^"]*/, `$1${URL_}`).replace(/(<meta property="og:url" content=")[^"]*/, `$1${URL_}`)
  .replace(/(<meta property="og:title" content=")[^"]*/, `$1${TITLE}`).replace(/(<meta property="og:description" content=")[^"]*/, `$1${esc(DESC)}`)
  .replace(/ aria-current="page"/g, "");
const foot = shell.slice(shell.indexOf('<footer class="foot">')).replace('<script src="/help.js"></script>\n', "");

const main = `<main class="band" id="main">
  <div class="wrap hub">
    <p class="eyebrow"><a href="/">Evanston Senior Care Guide</a> &middot; Evanston and the North Shore</p>
    <h1 class="h2">What senior living costs near Evanston</h1>
    <p class="hub__dek">Most places print no price for care. This page shows what each licensed assisted living and memory care place in Evanston and 16 nearby towns prints on its own site, and what Evanston&rsquo;s independent living places print. Read on ${read}.</p>
    <p class="hub__key"><strong>Disclosure:</strong> the author of this guide works at Westminster Place. Lake Forest Place and Ten Twenty Grove have the same operator. <a href="/sourcing/#disclosure">Full disclosure</a></p>

  <section class="kind" id="short" aria-labelledby="short-h">
    <h2 class="kind__h" id="short-h">In short</h2>
    <dl class="rec">
      <div><dt>Assisted living</dt><dd>${A.n} of ${A.of} places print a starting price, ${A.range} a month</dd></div>
      <div><dt>Memory care</dt><dd>${M.n} of ${M.of} print one, ${M.range} a month. ${shared} of them print the price of a shared room</dd></div>
      <div><dt>Independent living, rent</dt><dd>${rents.length} places print one, ${range(rents)} a month</dd></div>
      <div><dt>Independent living, entrance fee</dt><dd>${fees.length} places print one, ${range(fees)}, with a monthly fee on top</dd></div>
      <div><dt>For comparison</dt><dd>The Illinois median for assisted living is $6,219 a month (CareScout survey, 2025)</dd></div>
    </dl>
    <p class="kind__intro">${silent} of the ${all.length} places print no amount at all. A price without &ldquo;a month&rdquo; on its own page is taken as monthly in these ranges, and the place&rsquo;s entry says so.</p>
    <p class="place__acts"><a class="place__go" href="/help/">See the places that fit your towns and price range</a></p>
    <p class="kind__intro">Go to a town: ${towns.map((t) => `<a href="#${slug(t)}">${t}</a>`).join(", ")}</p>
  </section>

  <section class="kind" id="starting" aria-labelledby="starting-h">
    <h2 class="kind__h" id="starting-h">What a starting price leaves out</h2>
    <ul class="res__list">
      <li><strong>Care.</strong> Many places charge for help on top of the apartment, by level. Ask for the price with the help needed now, and what the next level costs.</li>
      <li><strong>One-time fees.</strong> Ask what is due before moving in and what comes back.</li>
      <li><strong>The next increase.</strong> Ask when the price last went up, and by how much.</li>
      <li><strong>An entrance fee</strong> compares with another only beside its refund: a higher fee can come back in large part, a lower one not at all.</li>
    </ul>
    <p class="kind__intro">What a written quote should show: <a href="/guides/assisted-living-quote-checklist-illinois/">the quote checklist for Illinois</a>. What the State&rsquo;s median covers: <a href="/guides/assisted-living-cost-illinois/">assisted living cost</a>.</p>
  </section>

${towns.map((t) => `  <section class="kind" id="${slug(t)}" aria-labelledby="${slug(t)}-h">
    <h2 class="kind__h" id="${slug(t)}-h">${t}</h2>
    <ul class="places">
${all.filter((p) => p.town === t).map(card).join("\n")}
    </ul>
  </section>`).join("\n\n")}

  <section class="kind" id="none" aria-labelledby="none-h">
    <h2 class="kind__h" id="none-h">If a place prints nothing</h2>
    <p class="kind__intro">Ask for its rate sheet by email, so that you have it in writing. Three questions are enough for a first answer: What is the full monthly price for the help needed? What is due before moving in? When did the price last go up, and by how much?</p>
    <p class="kind__intro">The State&rsquo;s list shows no licensed assisted living in ${join(without)}.</p>
  </section>

  <section class="res__block">
    <h2 class="res__h">Sources</h2>
    <ul class="res__list">
      <li>Each place&rsquo;s own site: the page linked in its entry, read on ${read}. No referral site was used.</li>
      <li>Which places are licensed, and for what: the Illinois Department of Public Health&rsquo;s facility lookup.</li>
      <li>The Illinois median: CareScout Cost of Care Survey, 2025.</li>
    </ul>
    <p class="visit__fine"><a href="/sourcing/">How these guides are researched, written and checked</a></p>
  </section>
  </div>
</main>
`;
mkdirSync("senior-living-prices", { recursive: true });
writeFileSync("senior-living-prices/index.html", head + main + foot);
const once = all.filter((p) => !p.twice).length;
console.log(`wrote senior-living-prices/index.html: ${all.length} places in ${towns.length} towns; assisted ${A.n}/${A.of} ${A.range}; memory ${M.n}/${M.of} ${M.range}; rents ${rents.length} ${range(rents)}; entrance ${fees.length} ${range(fees)}; silent ${silent}`
  + (once ? `\nNOT FOR PUBLICATION: ${once} of ${all.length} entries have one reader` : ""));
