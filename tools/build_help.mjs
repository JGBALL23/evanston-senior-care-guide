/* Writes the page /help/ (help/index.html) and the function's module of places
   (netlify/functions/help-places.mjs) from data/help-places.json.

   Run:  node tools/build_help.mjs      then python3 build-guides.py, which copies the page.

   data/help-places.json: one entry for every licensed assisted living place in the towns
   the guide covers, with the facts read from the State's facility lookup and from the
   place's own site, the day they were read and who read them ("read_by": the State's
   record; "own_site_by": the contact page and the price). The function stays closed while
   any of them has one reader only. When an entry is older than 31 days the page promises
   an answer by email instead, until the record is read again.

   The example on the page is made by the function's own code from the same entries, for
   Evanston, on the day they were read. The consent sentence comes from the function, so
   the page, the function and the stored record cannot differ. */
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { answer, onPage, readTwice, toHtml, words, join, TOWNS, RULE, SHELTERED, LIMITS, NOT_TOTAL, OFFER_FORM } from "../netlify/functions/help-answer.mjs";
import { CONSENT_STATEMENT, KEEP_DAYS } from "../netlify/functions/find-help.mjs";

const PLACES = JSON.parse(readFileSync("data/help-places.json", "utf8"));
writeFileSync("netlify/functions/help-places.mjs",
  "/* Written by tools/build_help.mjs from data/help-places.json. Do not edit. */\nexport const PLACES = "
  + JSON.stringify(PLACES, null, 1) + ";\n");

const nav = readFileSync("senior-living-evanston/index.html", "utf8").match(/<nav class="nav"[\s\S]*?<\/nav>/)[0]
  .replace(/ aria-current="page"/g, "").replace('<a href="/help/">', '<a href="/help/" aria-current="page">');
const read = PLACES.map((p) => p.read).sort()[0];
const evanston = PLACES.filter((p) => p.town === "Evanston").map((p) => ({ ...p, read_by: ["1", "2"], own_site_by: ["1", "2"], ltc_by: ["1", "2"] }));
const example = answer(evanston, { care: "assisted", towns: ["Evanston"], when: "soon", budget: "5to7", pay: ["own"] }, read);

const withPlaces = TOWNS.filter((t) => PLACES.some((p) => p.town === t)), without = TOWNS.filter((t) => !withPlaces.includes(t));
const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;").replace(/'/g, "&rsquo;");
const radio = (name, opts) => opts.map(([v, t]) =>
  `          <label class="help__opt"><input type="radio" name="${name}" value="${v}" /><span>${t}</span></label>`).join("\n");
const boxes = (name, opts) => opts.map(([v, t]) =>
  `          <label class="help__opt"><input type="checkbox" name="${name}" value="${v}" /><span>${t}</span></label>`).join("\n");
const q = (id, legend, hint, body) => `      <fieldset class="help__q" id="q-${id}">
        <legend>${legend}</legend>${hint ? `\n        <p class="help__hint">${hint}</p>` : ""}
        <div class="help__opts">
${body}
        </div>
        <p class="help__err" id="err-${id}" hidden></p>
      </fieldset>`;

const TITLE = "Help Finding Assisted Living or Memory Care near Evanston, IL";
const DESC = "Say which towns, what kind of care and what monthly range. You see every licensed place that fits, with the State's record and the starting price each place prints. Free.";
const URL_ = "https://evanstonseniorcareguide.com/help/";

const page = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="robots" content="max-image-preview:large" />
<title>${TITLE} | Evanston Senior Care Guide</title>
<meta name="description" content="${esc(DESC)}" />
<meta name="theme-color" content="#001e44" />
<link rel="canonical" href="${URL_}" />
<meta property="og:title" content="${TITLE}" />
<meta property="og:description" content="${esc(DESC)}" />
<meta property="og:type" content="website" />
<meta property="og:url" content="${URL_}" />
<meta property="og:site_name" content="Evanston Senior Care Guide" />
<meta property="og:image" content="https://evanstonseniorcareguide.com/og-card.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Evanston Senior Care Guide" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="https://evanstonseniorcareguide.com/og-card.png" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="apple-touch-icon" sizes="180x180" href="/favicon-180.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,600;1,9..144,300&family=Inter:wght@400;500;600&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="/styles.css" />
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
${nav}
<main class="band" id="main">
  <div class="wrap hub help">
    <!-- 2 Jan 2027: on a phone the first question stands on the first screen. What was said here at length stands where
         it is needed: when the answer comes by email instead, beside the email box; the order of the list, above the button. The questions, their order and the disclosure are as they were. -->
    <p class="eyebrow">Evanston and the North Shore</p>
    <h1 class="h2">Help finding a senior living community</h1>
    <p class="hub__dek">Answer five short questions and give an email address. Every licensed place that fits shows on this page at once. You see each one&rsquo;s phone number, the starting price it prints and the State&rsquo;s record.</p>
    <p class="help__promise"><strong>Free. No name, no phone number, no calls.</strong> Your request is passed to no community. ${OFFER_FORM}</p>
    <p class="hub__key"><strong>Disclosure:</strong> the author of this guide works at Westminster Place. <a href="/sourcing/#disclosure">Full disclosure</a></p>

    <div id="help-closed" class="help__closed" hidden>
      <h2 class="kind__h">Requests are paused right now</h2>
      <p class="kind__intro">Nothing you enter here would be answered, so the form is closed. The records stay open: <a href="/senior-living-evanston/">the places in Evanston</a> and <a href="/guides/licensed-assisted-living-evanston-idph-list/">the State&rsquo;s own list</a>.</p>
    </div>

    <form id="help-form" class="help__form" novalidate>
${q("care", "What kind of care?", "Assisted living helps with daily tasks such as bathing, dressing and medicines. Memory care is usually a secured area with staff trained in dementia care.",
    radio("care", [["assisted", "Assisted living"], ["memory", "Memory care"], ["unsure", "Not sure yet"]]))}
${q("towns", "Which towns?", "Choose any number.",
    boxes("towns", TOWNS.map((t) => [t, t])) + `\n          <button type="button" class="help__all" id="all-towns" aria-pressed="false">All ${TOWNS.length} towns</button>`)}
${q("when", "When might the move be?", "",
    radio("when", [["now", "As soon as possible"], ["soon", "In 1 to 3 months"], ["later", "Later"], ["learning", "No date yet"]]))}
${q("budget", "About how much a month?", "The answer sets the starting prices places print against this.",
    radio("budget", [["u5", "Under $5,000"], ["5to7", "$5,000 to $7,500"], ["7to10", "$7,500 to $10,000"], ["o10", "Over $10,000"], ["unsure", "Not sure"]]))}
${q("pay", "How will it be paid?", "Choose all that apply.",
    boxes("pay", [["own", "Own funds"], ["ltci", "Long-term care insurance"], ["va", "A veterans&rsquo; benefit"], ["medicaid", "Medicaid"], ["unsure", "Not sure"]]))}
      <div class="help__q" id="q-email">
        <label class="help__label" for="help-email">Your email address</label>
        <p class="help__hint" id="hint-email">The answer shows on this page at once, and a short note with the full list attached comes to this address by the end of the next working day. While its records are being read again, the answer comes by email by then instead.</p>
        <input id="help-email" name="email" type="email" autocomplete="email" inputmode="email" maxlength="120" aria-describedby="hint-email err-email" />
        <p class="help__err" id="err-email" hidden></p>
      </div>
      <div class="help__trap" aria-hidden="true"><label>Leave this empty <input type="text" name="website" tabindex="-1" autocomplete="off" /></label></div>
      <label class="plan__check"><input type="checkbox" id="help-later" /><span>You may write to me once more, in about three days, to help me narrow the list. (Optional)</span></label>
      <div id="q-consent">
        <label class="plan__check"><input type="checkbox" id="help-consent" /><span>${esc(CONSENT_STATEMENT)}</span></label>
        <p class="help__err" id="err-consent" hidden></p>
      </div>
      <p class="help__hint help__what">You get every place that fits, in alphabetical order. Nothing is ranked.</p>
      <p><button class="btn btn--primary btn--xl" type="submit" id="help-send">Show me the places</button></p>
      <p class="help__hint">What you enter is used to answer you and for nothing else. It is passed to no community. The site deletes it after ${KEEP_DAYS} days. <a href="/privacy.html#help">How a request is handled</a></p>
      <p class="help__status" id="help-status" role="status" aria-live="polite"></p>
      <noscript><p class="kind__intro">This form needs JavaScript. You can write to <a href="mailto:hello@evanstonseniorcareguide.com?subject=Help%20finding%20a%20community">hello@evanstonseniorcareguide.com</a> instead: name the towns, the kind of care, the timing and the monthly range.</p></noscript>
    </form>

    <section class="help__answer" id="help-answer" tabindex="-1" aria-labelledby="answer-h" hidden>
      <h2 class="kind__h" id="answer-h"></h2>
      <p class="kind__intro" id="answer-when"></p>
      <div class="help__letter" id="answer-body"></div>
      <p class="help__hint" id="answer-foot"></p>
    </section>

    <p class="kind__intro" id="help-share" hidden>Deciding with a brother or sister? <button type="button" class="btn btn--quiet" id="help-share-btn">Send them this page</button> <span id="help-share-note" role="status">It opens your own app or copies a short message. None of your answers are in it, and this site sees nothing.</span></p>

    <section class="kind" aria-labelledby="see-h">
      <h2 class="kind__h" id="see-h">What the answer looks like</h2>
      <p class="kind__intro">This one is for assisted living in Evanston in 1 to 3 months, at $5,000 to $7,500 a month, made on ${words(read)}.</p>
      <details class="more more--wide">
        <summary>Open the example</summary>
        <div class="more-body help__letter">${toHtml(onPage(example.secs), false)}</div>
      </details>
    </section>

    <section class="kind" id="which" aria-labelledby="which-h">
      <h2 class="kind__h" id="which-h">Which places are on the list</h2>
      <p class="kind__intro">${esc(RULE)}</p>
      <p class="kind__intro">One rule decides it, the same for every town: the State&rsquo;s facility lookup shows the license at an address there. Today that is ${PLACES.length} places in ${withPlaces.length} of the ${TOWNS.length} towns. The lookup shows none in ${join(without)}.</p>
      <p class="kind__intro">${esc(SHELTERED)}</p>
    </section>

    <section class="kind" id="limits" aria-labelledby="limits-h">
      <h2 class="kind__h" id="limits-h">What the list cannot tell you</h2>
      <ul class="res__list">
        <li>${esc(LIMITS[0])}</li>
        <li>${esc(NOT_TOTAL)} <a href="/senior-living-prices/">What each place prints, and what a starting price leaves out</a></li>
        <li>${esc(LIMITS[1])}</li>
        <li>${esc(LIMITS[2])}</li>
      </ul>
    </section>

    <section class="kind" aria-labelledby="who-h">
      <h2 class="kind__h" id="who-h">Where the facts come from</h2>
      <p class="kind__intro">Address, phone, license, apartments and inspection dates come from the State&rsquo;s facility lookup. Starting prices come from each place&rsquo;s own site, and each one is shown with the page and the day it was read. Every fact is read twice before it is used. The answer is put together automatically from those records. <a href="/sourcing/">How these guides are researched, written and checked</a></p>
      <p class="kind__intro">No public record shows who has an opening. Each place&rsquo;s own office says that and arranges visits: this guide books nothing.</p>
      <p class="kind__intro">Looking for independent living or a nursing home? <a href="/senior-living-evanston/#independent-living">Independent living in Evanston</a> and <a href="/senior-living-evanston/#nursing-homes">nursing homes in Evanston</a> are listed already. In an emergency, call 911.</p>
    </section>
  </div>
</main>
<footer class="foot">
  <div class="wrap">
    <p class="foot__name">Evanston Senior Care Guide</p>
    <p>Evanston Senior Care Guide is an independent educational resource
      and currently receives no referral fees or commissions.</p>
    <p class="foot__fine">These guides are educational and are not medical,
      legal or financial advice. Confirm anything that matters with the agency,
      plan or provider directly. <a class="foot__link" href="/privacy.html">Privacy
      notice</a> &middot; <a class="foot__link" href="/sourcing/#disclosure">Disclosure</a></p>
  </div>
</footer>

<script src="/nav.js"></script>
<script src="/help.js"></script>
</body>
</html>
`;
mkdirSync("help", { recursive: true });
writeFileSync("help/index.html", page);
const once = PLACES.filter((p) => !readTwice(p)).length;
console.log(`wrote help/index.html (${PLACES.length} places; the example names ${example.count}) and netlify/functions/help-places.mjs`
  + (once ? `\nCLOSED until a second reader has read them: ${once} of ${PLACES.length} entries` : ""));
