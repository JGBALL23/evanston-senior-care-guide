/* Writes the page /senior-living-prices/ from data/help-places.json (assisted living and
   memory care) and data/printed-prices.json (independent living): the starting price each
   place prints on its own site, one rule for all of them.

   Run:  node tools/build_prices.mjs      then python3 build-guides.py, which copies the page.

   WHICH PLACES. Every place of data/help-places.json (the rule stands there and on the
   page), with one line for each kind of living it offers, and the Evanston places of the
   guide's own list of independent living that hold no care license. A kind without a
   printed price says so. Towns and places stand in alphabetical order. Every entry says
   on which day and on which page its price was read. "a month" stands only where the
   place's page says it. The page calls every figure a starting price and says what the
   total adds. The build says which entries have one reader; the page is not published
   while any has (PRICES_READ_TWICE in check-guides.js). */
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { TOWNS, sortKey, join, words, fits, isSheltered, RULE, SHELTERED, NOT_TOTAL } from "../netlify/functions/help-answer.mjs";

const PLACES = JSON.parse(readFileSync("data/help-places.json", "utf8"));
const IND = JSON.parse(readFileSync("data/printed-prices.json", "utf8"));
/* 30 Dec 2026 (ESCG worker ACQ-2027, release check of #591, ops/reviews/town-record-pages-591-release.md, fault 3): each
   town's section links the page of every licensed place in that town where one is built (tools/build_towns.py from
   data/town-records.json; Evanston's from tools/build_hub.py), so the town pages are reachable from the list of towns. */
const TOWN_PAGE = new Set(["Evanston", ...JSON.parse(readFileSync("data/town-records.json", "utf8")).places.map((p) => p.town)]);
const townHref = (t) => "/senior-living-" + t.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") + "/";
const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;").replace(/'/g, "&rsquo;");
const usd = (n) => "$" + n.toLocaleString("en-US");
const slug = (t) => t.toLowerCase().replace(/^the /, "").replace(/\(.*?\)/g, "").trim().replace(/[^a-z0-9]+/g, "-");

const starting = (x) => `from ${usd(x[0])}${x[2] === "" ? "" : " a month"}${x[1] ? ` (${x[1]})` : ""}`;
function independent(x) {
  if (x.fee) return `entrance fee from ${usd(x.fee)} (${x.note}). It also has a monthly fee, amount not printed`;
  if (x.from) return `from ${usd(x.from)}${x.period ? " " + x.period : ""}${x.note ? ` (${x.note})` : ""}`;
  return x.entrance ? "an entrance fee and a monthly fee, no amount printed" : "no price printed";
}

const NO_FIGURE = "Westminster Place", NO_FIGURE_SAYS = "this page shows no figure for it (see the disclosure above). Its own site is the place to read its prices";
const all = PLACES.map((p) => {
  const has = { assisted: fits(p, "assisted"), memory: fits(p, "memory") }, pr = p.price || {}, lines = [];
  if (has.assisted) lines.push(["Assisted living", pr.assisted ? starting(pr.assisted) : "no price printed"]);
  if (has.memory) lines.push(["Memory care", pr.memory ? starting(pr.memory) : "no price printed"]);
  const ind = IND.independent[p.name], offers = (p.campus || []).some((c) => c.includes("independent"));
  if (ind) lines.push(["Independent living", independent(ind)]); else if (offers) lines.push(["Independent living", "no price printed"]);
  if (pr.fee) lines.push(["Community service fee", `${usd(pr.fee)} for assisted living and memory care`]);
  if (pr.other) lines.push(["Without naming the kind", `rates starting at ${usd(pr.other)}`]);
  if (!p.price) lines.push(["Its own site", "none found"]);
  /* 29 Dec 2026: the guide shows no Westminster Place price (ops/operator/disclosure-policy.md, section 3, "Never";
     the record pages' rule in tools/build_records.py). Its independent living line says so in the record page's words
     and its card links its own pages; the ranges and the count of places that print nothing leave it out. */
  if (p.name === NO_FIGURE) lines.forEach((l) => { if (l[0] === "Independent living") l[1] = NO_FIGURE_SAYS; });
  const pages = [...new Set([pr.url, ind && ind.url].filter(Boolean))];
  return { name: p.name, town: p.town, address: p.address, lines, pages, read: pr.read || p.read, license: isSheltered(p) ? "sheltered care" : "assisted living",
    month: ["assisted", "memory"].some((k) => pr[k] && pr[k][2] === "") || !!pr.other || !!(ind && ind.from && !ind.period),
    twice: (p.own_site_by || []).length > 1 && (!ind || IND.read_by.length > 1), assisted: has.assisted && (pr.assisted || [0])[0], memory: has.memory && (pr.memory || [0])[0], ind };
}).concat(IND.only_independent.map((p) => ({ name: p.name, town: p.town, address: p.address, pages: [p.independent.url], read: IND.read, license: "",
  lines: [["Independent living", independent(p.independent)]], twice: IND.read_by.length > 1, assisted: false, memory: false, ind: p.independent, month: false })));
all.sort((a, b) => (a.town + "|" + sortKey(a.name) < b.town + "|" + sortKey(b.name) ? -1 : 1));


/* 2 Jan 2027 (ESCG worker ACQ-2118): the entries were read on more than one day; the page names each day. */
const read = join([...new Set(all.map((p) => p.read))].sort().map(words)), range = (xs) => `from ${usd(Math.min(...xs))} to ${usd(Math.max(...xs))}`;
const kind = (k) => { const o = all.filter((p) => p[k] !== false), y = o.map((p) => p[k]).filter(Boolean); return { of: o.length, n: y.length, range: range(y) }; };
const A = kind("assisted"), M = kind("memory");
const shown = (p) => p.name !== NO_FIGURE;
const rents = all.filter((p) => shown(p) && p.ind && p.ind.from).map((p) => p.ind.from), fees = all.filter((p) => shown(p) && p.ind && p.ind.fee).map((p) => p.ind.fee);
const shared = ["No", "One", "Two", "Three", "Four", "Five", "Six"][PLACES.filter((p) => p.price && p.price.memory && /^shared/.test(p.price.memory[1])).length];
const silent = all.filter((p) => shown(p) && !p.lines.some(([, v]) => /\$/.test(v))).length;

/* 28 Dec 2026, reader check of #590 (ops/reviews/record-prices-590.md): a link label says the page holds a price only
   where it prints one, by the same rule as the record pages (tools/build_records.py). */
const carePrice = (p) => p.lines.some(([k, v]) => k !== "Independent living" && /\$/.test(v));
const indPrice = (p) => !!(p.ind && (p.ind.fee || p.ind.from));
const label = (p, i) => p.pages.length === 1 ? (carePrice(p) || indPrice(p) ? "The page it was read on" : "Its own site")
  : i ? (indPrice(p) ? "The page with its independent living price" : "The page on its independent living")
  : (carePrice(p) ? "The page with its care prices" : "Its own site");
const card = (p) => `      <li class="place" id="${slug(p.name)}">
        <h3 class="place__name">${esc(p.name)}</h3>
        <p class="place__addr">${esc(p.address)}, ${p.town}</p>
        <p class="place__fact">${p.lines.map(([k, v]) => `${k}: ${esc(v)}`).join("<br />\n          ")}</p>
        <p class="place__src">${p.pages.length ? `Starting prices as its own site prints them, read ${words(p.read)}.` : `Looked for on ${words(p.read)}.`}${p.month ? " Its page does not say &ldquo;a month&rdquo;." : ""}${p.license === "sheltered care" ? " Its State license is for sheltered care." : ""}</p>
        <p class="place__acts">${p.pages.map((u, i) => `<a class="place__go" href="${u}" target="_blank" rel="noopener" data-own-site>${label(p, i)} <span aria-hidden="true">&#8599;</span></a>`).join("\n          ") || "No site of its own was found. Its phone number is on the State&rsquo;s record."}</p>
      </li>`;
const towns = TOWNS.filter((t) => all.some((p) => p.town === t)), without = TOWNS.filter((t) => !towns.includes(t));

const shell = readFileSync("help/index.html", "utf8");
const TITLE = "Senior Living Prices near Evanston, IL: What Each Place Prints", URL_ = "https://evanstonseniorcareguide.com/senior-living-prices/";
const DESC = `Assisted living, memory care and independent living in Evanston and nearby towns: the starting price or entrance fee each place prints on its own site, read ${read}, and what a starting price leaves out.`;
const head = shell.slice(0, shell.indexOf('<main class="band" id="main">'))
  .replace(/<title>[^<]*<\/title>/, `<title>${TITLE}</title>`).replace(/(<meta name="description" content=")[^"]*/, `$1${esc(DESC)}`)
  .replace(/(<link rel="canonical" href=")[^"]*/, `$1${URL_}`).replace(/(<meta property="og:url" content=")[^"]*/, `$1${URL_}`)
  .replace(/(<meta property="og:title" content=")[^"]*/, `$1${TITLE}`).replace(/(<meta property="og:description" content=")[^"]*/, `$1${esc(DESC)}`)
  .replace(/ aria-current="page"/g, "")
  /* 28 Dec 2026 (work order P2): structured data with only what the page shows: each place's name, its address as
     its entry prints it and the day of the read. No price, rating or offer.
     check-guides.js compares every value with the page's visible text. */
  .replace("</head>", `<script type="application/ld+json">\n${JSON.stringify({
    "@context": "https://schema.org", "@type": "WebPage", name: TITLE, url: URL_, inLanguage: "en-US", dateModified: IND.read,
    mainEntity: { "@type": "ItemList", itemListOrder: "https://schema.org/ItemListOrderAscending", numberOfItems: all.length,
      itemListElement: all.map((p, i) => ({ "@type": "ListItem", position: i + 1, item: { "@type": "Place", name: p.name,
        address: { "@type": "PostalAddress", streetAddress: p.address, addressLocality: p.town } } })) } }, null, 2)}\n</script>\n</head>`);
const foot = shell.slice(shell.indexOf('<footer class="foot">')).replace('<script src="/help.js"></script>\n', "");

const main = `<main class="band" id="main">
  <div class="wrap hub">
    <p class="eyebrow"><a href="/">Evanston Senior Care Guide</a> &middot; Evanston, the North Shore and nearby towns</p>
    <h1 class="h2">What senior living costs near Evanston</h1>
    <p class="hub__dek">The starting price each place prints on its own site, with the day it was read and the page it stands on. ${esc(NOT_TOTAL)} Read on ${read}.</p>
    <p class="hub__key"><strong>Disclosure:</strong> the author of this guide works at Westminster Place. Lake Forest Place and Ten Twenty Grove have the same operator. <a href="/sourcing/#disclosure">Full disclosure</a></p>

  <section class="kind" id="short" aria-labelledby="short-h">
    <h2 class="kind__h" id="short-h">Starting prices in short</h2>
    <dl class="rec">
      <div><dt>Assisted living</dt><dd>${A.n} of ${A.of} places print a starting price, ${A.range} a month</dd></div>
      <div><dt>Memory care</dt><dd>${M.n} of ${M.of} print one, ${M.range} a month. ${shared} of them print the price of a shared room. <a href="/memory-care-near-evanston/">Memory care near Evanston, by town</a></dd></div>
      <div><dt>Independent living, rent</dt><dd>${rents.length} places print one, ${range(rents)} a month</dd></div>
      <div><dt>Independent living, entrance fee</dt><dd>${fees.length} places print one besides Westminster Place, ${range(fees)} (The Mather and Vi at The Glen print theirs as 2026 prices), with a monthly fee on top</dd></div>
      <div><dt>For comparison</dt><dd>The Illinois median for assisted living is $6,219 a month (CareScout survey, 2025)</dd></div>
    </dl>
    <p class="kind__intro">${silent} of the other ${all.length - 1} places print no amount at all. This page shows no figure for Westminster Place (see the disclosure above), and the independent living figures and this count leave it out. A price without &ldquo;a month&rdquo; on its own page is taken as monthly in these ranges, and the place&rsquo;s entry says so.</p>
    <p class="place__acts"><a class="place__go" href="/help/">See the places that fit your towns and price range</a></p>
    <p class="kind__intro">Go to a town: ${towns.map((t) => `<a href="#${slug(t)}">${t}</a>`).join(", ")}</p>
  </section>

  <section class="kind" id="total" aria-labelledby="total-h">
    <h2 class="kind__h" id="total-h">From a starting price to the total cost</h2>
    <p class="kind__intro">No place prints what one person will pay in total. That depends on the apartment and on the help the person needs, and each place sets it after its own assessment. What usually comes on top of a starting price:</p>
    <ul class="res__list">
      <li><strong>Care.</strong> Many places charge for help by level, on top of the apartment. Ask for the price with the help needed now, and what the next level costs.</li>
      <li><strong>A larger apartment, or a second person.</strong> The printed price is usually for the smallest apartment and one person.</li>
      <li><strong>One-time fees.</strong> Ask what is due before moving in and what comes back.</li>
      <li><strong>The next increase.</strong> Ask when the price last went up, and by how much.</li>
      <li><strong>An entrance fee</strong> compares with another only beside its refund: a higher fee can come back in large part, a lower one not at all.</li>
    </ul>
    <p class="kind__intro">Ask each place for the total in writing. What a written quote should show: <a href="/guides/assisted-living-quote-checklist-illinois/">the quote checklist for Illinois</a>. What the State&rsquo;s median covers: <a href="/guides/assisted-living-cost-illinois/">assisted living cost</a>.</p>
  </section>

${towns.map((t) => `  <section class="kind" id="${slug(t)}" aria-labelledby="${slug(t)}-h">
    <h2 class="kind__h" id="${slug(t)}-h">${t}</h2>
    <ul class="places">
${all.filter((p) => p.town === t).map(card).join("\n")}
    </ul>${TOWN_PAGE.has(t) ? `
    <p class="place__acts"><a class="place__go" href="${townHref(t)}">The license and inspections of every licensed place in ${t}</a></p>` : ""}
  </section>`).join("\n\n")}

  <section class="kind" id="which" aria-labelledby="which-h">
    <h2 class="kind__h" id="which-h">Which places are on this page</h2>
    <p class="kind__intro">${esc(RULE)} ${esc(SHELTERED)}</p>
    <p class="kind__intro">Independent living needs no State license, so no public list of it exists. For Evanston this guide keeps <a href="/senior-living-evanston/#independent-living">its own list</a>, and the places on it are here. For the other towns, independent living is shown only where a licensed place offers it, so this page is not complete for independent living there.</p>
    <p class="kind__intro">The State&rsquo;s lookup shows no licensed place in ${join(without)}.</p>
  </section>

  <section class="kind" id="limits" aria-labelledby="limits-h">
    <h2 class="kind__h" id="limits-h">What this page cannot tell you</h2>
    <ul class="res__list">
      <li>The total cost for one person, or whether a place has an opening. Only the place can say, and its written quote counts.</li>
      <li>Whether a printed price still holds. Each one stands here as it was printed on the day it was read, and places change prices without notice.</li>
      <li>Which place is better. Nothing here is ranked or recommended, and no place pays to be listed.</li>
    </ul>
    <p class="kind__intro">If a place prints nothing, ask for its rate sheet by email, so that you have it in writing.</p>
  </section>

  <section class="res__block">
    <h2 class="res__h">Sources</h2>
    <ul class="res__list">
      <li>Each place&rsquo;s own site: the page linked in its entry, read on the day its entry gives. No referral site was used.</li>
      <li>Which places are licensed, for what, and at which address: the Illinois Department of Public Health&rsquo;s facility lookup. A place&rsquo;s own site may print its campus address instead. For the three Evanston places with independent living only, which the State does not license, the address is the one on their own site.</li>
      <li>The Illinois median: CareScout Cost of Care Survey, 2025.</li>
    </ul>
    <p class="visit__fine"><a href="/downloads/senior-living-prices-near-evanston.pdf" download="Senior-Living-Prices-near-Evanston.pdf">The assisted living and memory care prices of this page on one printable sheet (PDF)</a></p>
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
