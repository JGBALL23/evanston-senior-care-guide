/* Two pages for a family that is searching now, from data/help-places.json alone:
   - /memory-care-near-evanston/: every licensed place near Evanston that offers memory care, by town, with the
     starting price it prints, the apartments its State record counts for memory care and a link to its record page;
   - /senior-living-skokie/: the State licenses no assisted living in Skokie, and the licensed places in the towns
     that border it.
   One rule for every place, alphabetical, nothing ranked. Prices and their wording as on /senior-living-prices/.

   Run:  node tools/build_find_pages.mjs      then python3 build-guides.py, which copies the pages. */
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { sortKey, words, join, fits, isSheltered, RULE, SHELTERED, NOT_TOTAL } from "../netlify/functions/help-answer.mjs";

const PLACES = JSON.parse(readFileSync("data/help-places.json", "utf8"));
const TOWN = JSON.parse(readFileSync("data/town-records.json", "utf8")).places, EV = JSON.parse(readFileSync("data/evanston-records.json", "utf8")).places;
const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;").replace(/'/g, "&rsquo;");
const usd = (n) => "$" + n.toLocaleString("en-US"), slug = (t) => t.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
const starting = (x) => `from ${usd(x[0])}${x[2] === "" ? "" : " a month"}${x[1] ? ` (${x[1]})` : ""}`;
const NO_FIGURE = "Westminster Place", NO_FIGURE_SAYS = "this page shows no figure for it (see the disclosure above)";
const SAME = PLACES.filter((p) => p.same_operator).map((p) => p.name);
const DISCLOSURE = (names) => `<p class="hub__key"><strong>Disclosure:</strong> the author of this guide works at Westminster Place.${SAME.filter((n) => names.includes(n)).map((n) => ` ${esc(n)} has the same operator.`).join("")} <a href="/sourcing/#disclosure">Full disclosure</a></p>`;
const recordHref = (p) => { const e = EV.find((x) => p.town === "Evanston" && x.slug === slug(p.name)), t = TOWN.find((x) => x.name === p.name);
  return e ? `/senior-living-evanston/${e.slug}/` : t ? `/senior-living-${slug(t.town)}/${t.slug}/` : ""; };
const price = (p, k) => p.name === NO_FIGURE ? NO_FIGURE_SAYS : p.price && p.price[k] ? starting(p.price[k])
  : p.price && p.price.other ? `no price printed for it; rates starting at ${usd(p.price.other)} without naming the kind` : "no price printed";
const card = (p, kinds) => {
  const rows = kinds.filter((k) => fits(p, k)).map((k) => [k === "memory" ? "Memory care" : "Assisted living", price(p, k)]);
  if (kinds.length === 1 && p.units && p.units.alzheimers) rows.push(["Memory care units on its State record", String(p.units.alzheimers)]);
  rows.push(["Phone", p.phone]);
  const own = (p.price && p.price.url) || p.contact, rec = recordHref(p);
  return `      <li class="place" id="${slug(p.name.replace(/^The /, "").replace(/\(.*?\)/g, ""))}">
        <h3 class="place__name">${esc(p.name)}</h3>
        <p class="place__addr">${esc(p.address)}, ${p.town}</p>
        <dl class="rec">
${rows.map(([k, v]) => `          <div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join("\n")}
        </dl>${isSheltered(p) ? `
        <p class="place__src">Its State license is for sheltered care.</p>` : ""}
        <p class="place__acts">${rec ? `<a class="place__go" href="${rec}">Its license and inspection record</a>
          ` : ""}<a class="place__go" href="${own}" target="_blank" rel="noopener" data-own-site>Its own site <span aria-hidden="true">&#8599;</span></a></p>
      </li>`;
};
const byTown = (list, kinds) => [...new Set(list.map((p) => p.town))].sort().map((t) => `  <section class="kind" id="${slug(t)}" aria-labelledby="${slug(t)}-h">
    <h2 class="kind__h" id="${slug(t)}-h">${t}</h2>
    <ul class="places">
${list.filter((p) => p.town === t).sort((a, b) => (sortKey(a.name) < sortKey(b.name) ? -1 : 1)).map((p) => card(p, kinds)).join("\n")}
    </ul>
  </section>`).join("\n\n");
const reads = [...new Set(PLACES.map((p) => p.read))].sort(), read = join(reads.map(words)); /* every day an entry was read (2 Jan 2027, ESCG worker ACQ-2118) */

const shell = readFileSync("help/index.html", "utf8");
function write(dir, title, desc, main) {
  const url = `https://evanstonseniorcareguide.com/${dir}/`;
  const ld = { "@context": "https://schema.org", "@type": "WebPage", name: title, description: desc, url, inLanguage: "en-US", isAccessibleForFree: true,
    publishingPrinciples: "https://evanstonseniorcareguide.com/sourcing/" };
  const head = shell.slice(0, shell.indexOf('<main class="band" id="main">'))
    .replace(/<title>[^<]*<\/title>/, `<title>${title} | Evanston Senior Care Guide</title>`).replace(/(<meta name="description" content=")[^"]*/, `$1${esc(desc)}`)
    .replace(/(<link rel="canonical" href=")[^"]*/, `$1${url}`).replace(/(<meta property="og:url" content=")[^"]*/, `$1${url}`)
    .replace(/(<meta property="og:title" content=")[^"]*/, `$1${title}`).replace(/(<meta property="og:description" content=")[^"]*/, `$1${esc(desc)}`)
    .replace(/ aria-current="page"/g, "")
    .replace("</head>", `<script type="application/ld+json">\n${JSON.stringify(ld, null, 2)}\n</script>\n</head>`);
  const foot = shell.slice(shell.indexOf('<footer class="foot">')).replace('<script src="/help.js"></script>\n', "");
  mkdirSync(dir, { recursive: true });
  writeFileSync(`${dir}/index.html`, head + `<main class="band" id="main">\n  <div class="wrap hub">\n${main}\n  </div>\n</main>\n` + foot);
  console.log(`wrote ${dir}/index.html`);
}
const SOURCES = (extra = "") => `  <section class="res__block">
    <h2 class="res__h">Sources</h2>
    <ul class="res__list">
      <li><a href="https://llcs.dph.illinois.gov/s/facility-lookup" target="_blank" rel="noopener">Illinois Department of Public Health, Facility Lookup</a>: which places are licensed, for what and at which address, read ${read}.${extra}</li>
      <li>Each place&rsquo;s own site, linked in its entry, read on the same day as its record. No referral site was used. <a href="/senior-living-prices/">What each place prints about its price</a></li>
    </ul>
    <p class="visit__fine">${esc(RULE)} ${esc(SHELTERED)}</p>
    <p class="visit__fine">Records and prices change; the place&rsquo;s written quote and the State&rsquo;s lookup are always the current ones. Nothing here is ranked or recommended, and no place pays to be listed. If something is wrong or out of date, write to <a href="mailto:hello@evanstonseniorcareguide.com">hello@evanstonseniorcareguide.com</a>. Educational information, not medical, legal or financial advice.</p>
  </section>`;

/* ---- memory care ---- */
const M = PLACES.filter((p) => fits(p, "memory")), ms = M.filter((p) => p.name !== NO_FIGURE && p.price && p.price.memory).map((p) => p.price.memory[0]);
const sharedM = M.filter((p) => p.price && p.price.memory && /^shared/.test(p.price.memory[1])).length, N = ["no", "one", "two", "three", "four", "five"][sharedM];
write("memory-care-near-evanston", `Memory Care near Evanston, IL: ${M.length} Places and Their Starting Prices`,
  `Every licensed place near Evanston that offers memory care, by town: the starting price each prints (from ${usd(Math.min(...ms))} to ${usd(Math.max(...ms))} a month), its phone number and its State record.`,
  `    <p class="eyebrow"><a href="/">Evanston Senior Care Guide</a> &middot; <a href="/help/">Help finding a community</a></p>
    <h1 class="h2">Memory care near Evanston: every licensed place and its starting price</h1>
    <p class="hub__dek">${M.length} places in Evanston and on the North Shore offer memory care under a State license. ${ms.length} of them print a starting price, from ${usd(Math.min(...ms))} to ${usd(Math.max(...ms))} a month. Read on ${read}.</p>
    ${DISCLOSURE(M.map((p) => p.name))}

  <section class="kind" id="short" aria-labelledby="short-h">
    <h2 class="kind__h" id="short-h">Want the short list for your parent?</h2>
    <p class="kind__intro">Choose the towns and a monthly range. You see every licensed place that fits, with its phone number, its starting price and its State record. Free, no name and no phone number.</p>
    <p class="place__acts"><a class="btn btn--primary" href="/help/">See the places that fit</a></p>
    <p class="kind__intro">Or go to a town: ${[...new Set(M.map((p) => p.town))].sort().map((t) => `<a href="#${slug(t)}">${t}</a>`).join(", ")}</p>
  </section>

  <section class="kind" id="ask" aria-labelledby="ask-h">
    <h2 class="kind__h" id="ask-h">What to ask each place on the phone</h2>
    <ul class="res__list">
      <li><strong>&ldquo;What is the total for one month with the care my parent needs now?&rdquo;</strong> ${esc(NOT_TOTAL)}${sharedM ? ` ${N[0].toUpperCase() + N.slice(1)} of the prices below ${sharedM === 1 ? "is" : "are"} for a shared room.` : ""}</li>
      <li><strong>&ldquo;Who is awake here at 2 a.m., and for how many residents?&rdquo;</strong> <a href="/guides/assisted-living-staffing-night-illinois/">What Illinois requires at night</a></li>
      <li><strong>&ldquo;What would make you ask my parent to move out?&rdquo;</strong> <a href="/guides/illinois-assisted-living-involuntary-move-out/">When a community can end a stay</a></li>
      <li><strong>&ldquo;How much dementia training does your staff get?&rdquo;</strong> <a href="/guides/illinois-memory-care-assisted-living/">What Illinois requires of memory care</a></li>
    </ul>
    <p class="kind__intro">Not sure it is time? <a href="/#assessment">Which care fits? 6 questions</a>, about two minutes, no email. How to pay: <a href="/guides/pay-for-memory-care-illinois/">paying for memory care in Illinois</a>.</p>
  </section>

${byTown(M, ["memory"])}

${SOURCES()}`);

/* ---- Skokie ---- */
const NEXT = ["Evanston", "Glenview", "Lincolnwood", "Morton Grove", "Niles", "Wilmette"], S = PLACES.filter((p) => NEXT.includes(p.town));
if (PLACES.some((p) => p.town === "Skokie")) throw new Error("data/help-places.json has a place in Skokie: this page says there is none");
const as = S.filter((p) => p.name !== NO_FIGURE && fits(p, "assisted") && p.price && p.price.assisted).map((p) => p.price.assisted[0]);
write("senior-living-skokie", `Assisted Living in Skokie, IL: None Licensed in Town, ${S.length} Close By`,
  `The State's lookup shows no licensed assisted living with a Skokie address. The ${S.length} licensed places in the towns next to Skokie, with the starting price each prints and its phone number.`,
  `    <p class="eyebrow"><a href="/">Evanston Senior Care Guide</a> &middot; <a href="/help/">Help finding a community</a></p>
    <h1 class="h2">Assisted living in Skokie: what the State&rsquo;s record shows, and the ${S.length} places close by</h1>
    <p class="hub__dek">The State&rsquo;s lookup shows no licensed assisted living with a Skokie address. Families in Skokie look in the towns around it: ${S.length} licensed places stand in ${join(NEXT)}. ${as.length} of them print a starting price for assisted living, from ${usd(Math.min(...as))} to ${usd(Math.max(...as))} a month. Read on ${read}.</p>
    ${DISCLOSURE(S.map((p) => p.name))}

  <section class="kind" id="short" aria-labelledby="short-h">
    <h2 class="kind__h" id="short-h">Want the short list for your parent?</h2>
    <p class="kind__intro">Choose the towns and a monthly range. You see every licensed place that fits, with its phone number, its starting price and its State record. Free, no name and no phone number.</p>
    <p class="place__acts"><a class="btn btn--primary" href="/help/">See the places that fit</a></p>
  </section>

  <section class="kind" id="in-skokie" aria-labelledby="in-skokie-h">
    <h2 class="kind__h" id="in-skokie-h">What there is in Skokie itself</h2>
    <ul class="res__list">
      <li><strong>Nursing homes.</strong> They are licensed separately and are not listed here. Medicare&rsquo;s <a href="https://www.medicare.gov/care-compare/" target="_blank" rel="noopener">Care Compare</a> shows each one with its inspections and staffing. <a href="/guides/levels-of-senior-care-explained/">How assisted living and a nursing home differ</a></li>
      <li><strong>Help to stay at home.</strong> The Village and the township have people to call. <a href="/guides/skokie-who-to-call/">Who to call in Skokie about an older parent</a></li>
      <li><strong>A building that calls itself assisted living.</strong> Ask for its State license. <a href="/guides/check-illinois-inspection-records/">How to check a care community&rsquo;s record</a></li>
    </ul>
    <p class="kind__intro">The State&rsquo;s lookup also shows licensed assisted living in Chicago. This guide does not list those places yet.</p>
  </section>

${byTown(S, ["assisted", "memory"])}

${SOURCES(" The full Cook County list was read again on January 1, 2027: no place with a Skokie address.")}`);
