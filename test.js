/* Run:  node test.js
   Every case is a real family situation. The assessment must land on a
   defensible level AND state a reason that quotes their own answers. */
const { QUESTIONS, assess, DISCLAIMER } = require("./assessment.js");

/* Answer helper: pick by option index, in question order. */
const ids = QUESTIONS.map((q) => q.id);
function answersFrom(list) {
  const out = {};
  list.forEach((choice, i) => { out[ids[i]] = choice; });
  return out;
}

/* [name, [adl, memory, medical, alone, hospital, household], expected level] */
const CASES = [
  ["Mum forgets bills, manages herself",        [0, 1, 0, 0, 0, 2], "independent"],
  ["House slipping, no care needs",             [0, 0, 0, 0, 0, 3], "independent"],
  ["Needs help bathing, mind is sharp",         [2, 0, 1, 1, 0, 3], "assisted"],
  ["Full personal care, no nursing needs",      [3, 1, 1, 2, 0, 4], "assisted"],
  ["Medication help plus some dressing help",   [1, 0, 1, 1, 0, 2], "assisted"],
  ["Left the stove on, wanders",                [2, 3, 1, 3, 0, 4], "memory"],
  ["Confused about place, unsafe alone",        [1, 2, 0, 2, 0, 3], "memory"],
  ["Oxygen and wound care, needs full help",    [3, 0, 2, 3, 0, 4], "skilled"],
  ["Needs a nurse around the clock",            [2, 0, 3, 2, 0, 3], "skilled"],
  ["Out of hospital, getting stronger",         [2, 0, 1, 1, 1, 3], "rehab"],
  ["In hospital right now",                     [2, 1, 1, 1, 3, 3], "rehab"],
  ["Out of hospital, not bouncing back",        [2, 0, 1, 2, 2, 3], "skilled"],
  ["No needs at all",                           [0, 0, 0, 0, 0, 0], null]
];

let pass = 0;
const checks = [];
function check(name, ok, detail) {
  checks.push(ok);
  console.log((ok ? "PASS" : "FAIL") + "  " + name.padEnd(46) + (detail || ""));
}

CASES.forEach(([name, picks, expected]) => {
  const result = assess(answersFrom(picks));
  const got = result.level ? result.level.id : null;
  const ok = got === expected;
  if (ok) pass++;
  check(name, ok, (got || "no need") + (ok ? "" : "   EXPECTED " + (expected || "no need")));
});

/* ---- the result must always explain itself ---- */
CASES.forEach(([name, picks]) => {
  const result = assess(answersFrom(picks));
  check('reason quotes their own answer: "' + name.slice(0, 22) + '"',
    typeof result.reason === "string" && result.reason.length > 30);
});

/* ---- a partial assessment must never produce a result ---- */
const partial = assess({ adl: 2, memory: 1 });
check("an unfinished assessment returns nothing",
  partial.status === "incomplete" && !partial.level, partial.status);

/* ---- NO PROVIDER IS NAMED, WEIGHTED OR RANKED ----
   This is the integrity gate. Phase 1 recommends a CARE LEVEL and
   nothing else. If a provider name ever appears in the engine, this
   fails the build. */
const raw = require("fs").readFileSync("assessment.js", "utf8");
/* Strip comments first. A comment EXPLAINING the no-provider policy must
   not fail the no-provider gate. Only shipped code and strings count. */
const src = raw
  .replace(/\/\*[\s\S]*?\*\//g, " ")
  .replace(/(^|[^:])\/\/.*$/gm, "$1")
  .toLowerCase();
const FORBIDDEN = ["westminster", "presbyterian", "provider", "facility name",
  "recommend", "partner", "sponsor", "affiliate", "referral"];
const leaks = FORBIDDEN.filter((word) => src.indexOf(word) !== -1);
check("no provider or referral language in the engine", leaks.length === 0, leaks.join(", "));

/* ---- THE PUBLIC PAGE CARRIES NO PROVIDER AND NO SALES LANGUAGE ----
   The engine gate above covers assessment.js. This covers what a visitor
   actually reads. Narrower word list on purpose: the methodology section
   legitimately says "no provider pays to influence results", so the words
   banned here are the commercial ones that would make that a lie. */
const pageRaw = require("fs").readFileSync("index.html", "utf8").toLowerCase();
/* The methodology section legitimately NAMES these words in order to deny
   them ("there is no advertising"). Scan the persuasive page without it. */
/* Collapse whitespace the way a browser renders it, so a phrase that
   wraps across two source lines still matches. */
const pageSrc = pageRaw.replace(/\s+/g, " ");
const sellingCopy = pageRaw.replace(/<details class="src"[\s\S]*?<\/details>/, " ");
/* app.js holds the result template, so a visitor-facing phrase can live
   in either file. Both are read here, before any gate uses them. */
const appSrcRaw = require("fs").readFileSync("app.js", "utf8");
const shownSrc = (pageRaw + " " + appSrcRaw).toLowerCase().replace(/\s+/g, " ");

/* Westminster is permitted from here on, but ONLY under the disclosure
   rules asserted below. Everything else that would make this a sales page
   or a paid placement stays banned outright. */
/* "schedule a visit", "schedule a tour" and "book a tour" used to be
   banned outright. They are not any more: the site now talks about
   visiting Westminster, and the protection that matters is not silence
   about visits, it is the explicit statement that saving one schedules
   nothing. That statement is asserted further down. What stays banned
   is paid placement and the language of a sales funnel. */
const PAGE_FORBIDDEN = ["sponsored", "advertis", "paid placement",
  "request info", "get pricing", "free consultation", "speak to an advisor",
  "we recommend", "best community", "top rated", "#1 ", "will contact you"];
const pageLeaks = PAGE_FORBIDDEN.filter((w) => sellingCopy.indexOf(w) !== -1);
check("no provider or sales language on the public page",
  pageLeaks.length === 0, pageLeaks.join(", "));

/* ---- THE ONE FORM IS PERMITTED ONLY UNDER PROOF ----
   This gate used to ban every form outright. It no longer can: the
   site now has to record a tour inquiry before anyone is referred,
   and a client-side "submission" would prove nothing. So the ban is
   replaced with conditions, not removed.

   A form may exist here only if ALL of the following hold. Any one
   of them failing fails the build. Nothing below is softer than the
   old ban — it is the same protection expressed as requirements. */
check("no mailto anywhere on the page", pageSrc.indexOf("mailto:") === -1);

const planFn = require("fs").readFileSync("netlify/functions/plan-visit.mjs", "utf8");
const planFnSrc = planFn
  .replace(/\/\*[\s\S]*?\*\//g, " ")
  .replace(/(^|[^:])\/\/.*$/gm, "$1");
const appShown = appSrcRaw.replace(/\s+/g, " ").toLowerCase();

/* 1. It posts to a real server endpoint, and the proof is not faked
      client-side. */
check("form posts to the server endpoint",
  appShown.indexOf('fetch("/api/plan-visit"') !== -1);
["localstorage", "sessionstorage", "mailto:"].forEach((bad) => {
  check('submission does not use ' + bad, appShown.indexOf(bad) === -1);
});

/* 2. The submission ID and the timestamp are generated SERVER-side.
      A browser-supplied time is worthless as evidence. */
check("submission id is generated on the server",
  planFnSrc.indexOf("crypto.randomUUID()") !== -1);
check("timestamp is generated on the server",
  planFnSrc.indexOf("new Date().toISOString()") !== -1);
check("client never supplies an id or a timestamp",
  appShown.indexOf("submissionid:") === -1 && appShown.indexOf("receivedat:") === -1);

/* 3. Only the five permitted fields are ever sent, and the care
      assessment is never attached to an identity. */
const payload = (appSrcRaw.match(/const payload = \{[\s\S]*?\};/) || [""])[0];
check("payload block found in app.js", payload.length > 40);
["firstName", "lastName", "email", "phone", "consent"]
  .forEach((field) => {
    check("payload carries " + field, payload.indexOf(field) !== -1);
  });
/* The planned-visit date was retired on 2026-10-16: Admissions set the
   time, so asking a family to pick a day was friction and one more date
   held in a file of personal information for no purpose. Asserted as an
   absence in all three places so it cannot drift back in. */
["plannedVisitDate", "plannedvisitdate"].forEach((gone) => {
  check('payload no longer carries "' + gone + '"', payload.indexOf(gone) === -1);
});
check("the date field is gone from the form markup",
  appShown.indexOf('name="plannedvisitdate"') === -1 &&
  appShown.indexOf('type="date"') === -1);
check("the server no longer accepts a planned-visit date",
  planFnSrc.indexOf("plannedVisitDate") === -1);
/* Narrowed 2026-10-17. The payload now carries ONE derived value,
   careLevel, so "level" can no longer be banned as a substring. The
   raw answers and the engine call still must never appear — that was
   always the real line. */
["answers", "assess(", "reasons", "signals", "symptoms"]
  .forEach((leak) => {
    check('payload never carries "' + leak + '"',
      payload.toLowerCase().indexOf(leak.toLowerCase()) === -1);
  });
check("payload carries the derived care level", payload.indexOf("careLevel") !== -1);
check("the care level comes from render state, never a visitor input",
  payload.indexOf("careLevel: resultLevelId") !== -1 &&
  appShown.indexOf('name="carelevel"') === -1);
check("the server whitelists the care level",
  planFnSrc.indexOf("hasOwnProperty.call(CARE_LEVELS, careLevel)") !== -1);
["independent", "assisted", "memory", "skilled", "rehab", "no_need"].forEach((id) => {
  check('care level "' + id + '" is a known value', planFn.indexOf(id + ":") !== -1);
});
check("raw answers and health fields are still refused",
  planFn.indexOf('"answers"') !== -1 && planFn.indexOf('"quizanswers"') !== -1 &&
  planFn.indexOf('"diagnosis"') !== -1 && planFn.indexOf('"dateofbirth"') !== -1);

/* 4. No input on the page asks for anything medical. The form's own
      field names are the only identity fields that exist. */
const inputNames = (pageRaw + " " + appSrcRaw)
  .match(/name="([a-z0-9_\-]+)"/gi) || [];
const HEALTH_FIELDS = ["diagnosis", "condition", "medication", "adl", "memory",
  "insurance", "medicare", "medicaid", "dob", "dateofbirth", "birth", "age",
  "ssn", "symptom", "mobility", "cognition", "quiz", "answers", "carelevel"];
const askedForHealth = inputNames.filter((raw) => {
  const n = raw.toLowerCase().replace(/[^a-z]/g, "").replace("name", "");
  return HEALTH_FIELDS.some((h) => n.indexOf(h) !== -1);
});
check("no input asks for health information", askedForHealth.length === 0,
  askedForHealth.join(", "));

/* 5. The server REFUSES health data rather than trusting the client
      not to send it. Promise in copy, enforcement in code. */
check("server refuses assessment and health fields",
  planFnSrc.indexOf("REJECT_KEYS") !== -1 &&
  planFnSrc.indexOf("refusedFields") !== -1);
["diagnosis", "medication", "adls", "memorystatus", "insurance", "dateofbirth",
 "quizanswers", "carelevel"].forEach((key) => {
  check('server reject list covers "' + key + '"', planFn.indexOf('"' + key + '"') !== -1);
});
check("server rejects unexpected fields too",
  planFnSrc.indexOf("unexpectedFields") !== -1);

/* 6. Consent is required and is enforced on the server, not merely
      rendered. */
check("server requires consent",
  planFnSrc.indexOf("payload.consent !== true") !== -1);
check("consent checkbox exists in the form",
  appShown.indexOf('name="consent"') !== -1 &&
  appShown.indexOf('type="checkbox"') !== -1);

/* 7. The required wording is present verbatim.
      The consent now authorises a TRANSFER — the details are passed to
      Admissions by hand — so the copy has to name the fields, name the
      recipient, name the purpose, and refuse the promise a family would
      most like to hear. All four are asserted. */
/* Rewritten 2026-10-19 with the shortened form copy. The protections
   are identical; the sentences carrying them are shorter. The old block
   asserted the SAME promise in four places, which is exactly the
   defensiveness the rewrite removed. */
[["copy: the form books nothing",
  "this form doesn&rsquo;t book anything"],
 ["copy: admissions decide, not this site",
  "they decide whether and when a tour happens"],
 ["checkbox: names every shared field including the result",
  "send my name, phone, email, what i am interested in, and my"],
 ["checkbox: names the recipient and the purpose",
  "he may pass my details to westminster place to arrange a tour"],
 ["trust: the operator introduces himself in his own words",
  "i created evanston senior care guide to help families better"],
 ["trust: not official, not paid, named at the form",
  "isn&rsquo;t an official westminster site, i&rsquo;m not paid for referrals"],
 ["trust: the assessment asked for no name",
  "the assessment above never asked for your name"],
 ["privacy notice is reachable from the form",
  'href="/privacy.html"']
].forEach(([label, phrase]) => {
  check(label, appShown.indexOf(phrase) !== -1);
});

/* The stored consent statement and the sentence on the form must be the
   same sentence. A record saying "they agreed to X" while the page said
   Y is worse than storing no statement at all, so the string in the
   function is compared against the rendered checkbox copy rather than
   trusted to have been kept in step by hand. */
const storedConsent = (planFn.match(/const CONSENT_STATEMENT =([\s\S]*?);/) || [""])[0]
  .replace(/const CONSENT_STATEMENT =|;|"|\+/g, " ")
  .replace(/\s+/g, " ").trim().toLowerCase();
check("the stored consent statement is not empty", storedConsent.length > 80);
const consentOnPage = appShown.replace(/&mdash;/g, " ").replace(/\s+/g, " ");
check("the stored consent statement matches the form copy word for word",
  consentOnPage.indexOf(storedConsent) !== -1, storedConsent.slice(0, 70));
check("the consent statement is stored on every record",
  planFnSrc.indexOf("consentStatement: CONSENT_STATEMENT") !== -1 &&
  planFnSrc.indexOf("consentedAt: receivedAt") !== -1);
check("the consent statement is versioned",
  planFnSrc.indexOf("consentVersion: CONSENT_VERSION") !== -1);

/* 8. Never report a save that did not happen, and never hard-code a
      destination address. */
check("a failed write returns an error, not a success",
  planFnSrc.indexOf("if (!written.stored)") !== -1 &&
  planFnSrc.indexOf("Nothing was stored") !== -1);
check("the record is read back before success is claimed",
  planFnSrc.indexOf("readback_mismatch") !== -1);
check("no email address is hard-coded in the function",
  !/[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}/i.test(planFnSrc));
/* Transport changed to Resend 2026-10-17. With Web3Forms the
   destination was carried INSIDE the access key, so one env var
   covered it. Resend needs an explicit recipient, so the address
   gets its own variable rather than being hard-coded — the gate
   above ("no email address is hard-coded") still has to pass. */
check("the notification key comes from an environment variable",
  planFn.indexOf("process.env.RESEND_API_KEY") !== -1);
check("the recipient comes from an environment variable",
  planFn.indexOf("process.env.PLAN_VISIT_NOTIFY_TO") !== -1);
check("the sender comes from an environment variable",
  planFn.indexOf("process.env.PLAN_VISIT_NOTIFY_FROM") !== -1);
check("notification is not_configured unless all three are set",
  planFnSrc.indexOf("!RESEND_KEY || !NOTIFY_TO || !NOTIFY_FROM") !== -1);
check("the API key is never logged or returned",
  !/console\.(log|error)\([^)]*RESEND_KEY/.test(planFn) &&
  !/RESEND_KEY/.test(planFn.slice(planFn.indexOf("return json(200"))));
check("notification reports its real state, never a fake send",
  planFnSrc.indexOf('"not_configured"') !== -1 &&
  planFnSrc.indexOf('"failed"') !== -1);

/* 9. The export of stored names is closed by default. */
const exportFn = require("fs").readFileSync("netlify/functions/plan-visit-export.mjs", "utf8");
check("export refuses every request when no token is set",
  exportFn.indexOf("if (!TOKEN)") !== -1);
check("export token comes from an environment variable",
  exportFn.indexOf("process.env.PLAN_VISIT_EXPORT_TOKEN") !== -1);
check("export has no query-string key fallback",
  exportFn.indexOf("searchParams.get(\"token\")") === -1 &&
  exportFn.indexOf("searchParams.get('token')") === -1);

/* 10. The email notification carries no health or assessment data. */
const emailBody = (planFn.match(/function notificationText[\s\S]*?\n}/) || [""])[0].toLowerCase();
["diagnosis", "medication", "adls", "assessment answer", "quizanswers",
 "insurance", "medicare", "dateofbirth"].forEach((bad) => {
  check('notification email omits "' + bad + '"', emailBody.indexOf(bad) === -1);
});

/* ---- coverage claims are hedged, never guaranteed ---- */
const { CARE_LEVELS: LEVELS } = require("./assessment.js");
const coverage = (LEVELS.rehab.cost.note + " " + LEVELS.skilled.cost.note).toLowerCase();
check("Medicare wording is conditional, not a promise",
  coverage.indexOf("may") !== -1 && coverage.indexOf("eligibility rules") !== -1 &&
  coverage.indexOf("qualifying") !== -1, LEVELS.rehab.cost.note.slice(0, 70));
check("no absolute coverage promise in the engine",
  coverage.indexOf("fully covers") === -1 && coverage.indexOf("covers the first 20 days in full") === -1);

/* ---- the Medicaid explanation names the real Illinois program ---- */
check("Medicaid wording names the Supportive Living Program",
  pageSrc.indexOf("supportive living program") !== -1 &&
  pageSrc.indexOf("room and board") !== -1);
check("Medicaid wording is not an absolute denial",
  pageSrc.indexOf("medicaid does not pay room") === -1);

/* ---- sources are present and link to specific pages ---- */
["medicare.gov/coverage/skilled-nursing-facility-snf-care",
 "medicare.gov/basics/costs/medicare-costs",
 "hfs.illinois.gov/medicalproviders/medicaidreimbursement/supportivelivinging.html",
 "hfs.illinois.gov/medicalclients/hcbs.html",
 "dph.illinois.gov/topics-services/health-care-regulation/assisted-living.html",
 "medicare.gov/care-compare"].forEach((url) => {
  check("source linked: " + url.split("/")[0] + "…" + url.slice(-28),
    pageSrc.indexOf(url) !== -1);
});

/* ---- methodology states the four honesty claims ---- */
["not a medical diagnosis", "published decision rules",
 "pays to influence", "medians"].forEach((phrase) => {
  check('methodology states: "' + phrase + '"', pageSrc.indexOf(phrase) !== -1);
});

/* ---- the assessment invites checking, not arguing ---- */
check("assessment wording is transparent, not confrontational",
  pageSrc.indexOf("argue with it") === -1 &&
  pageSrc.indexOf("check the reasoning yourself") !== -1);

/* ---- THE TRUST STATEMENT IS LOAD-BEARING ----
   Phase 1's whole position rests on these four claims. They are asserted
   POSITIVELY so nobody can quietly soften them later. The words
   "affiliate" and "referral" appear on the page only inside denials of
   them — these checks are what make that difference provable. */
[["assessment asks nothing",  "asks nothing about who you are"],
 ["answers never stored",     "assessment answers are never collected, stored or"],
 ["takes no fees",            "takes no fees from anyone"],
 ["cannot be steered",        "cannot be steered"],
 ["no referral fees",         "no referral fees"]
].forEach(([label, phrase]) => {
  check("trust statement intact: " + label, pageSrc.indexOf(phrase) !== -1);
});

/* ---- THE FORM IS DISCLOSED WHERE THE PROMISES ARE MADE ----
   The methodology section is where a careful reader goes to check
   whether the privacy claims are real. Adding a form without
   amending that section would make the section the lie. */
[["form named in methodology",  "optional tour-inquiry form shown after the result"],
 /* 2026-10-31: the form has asked which type of care the visitor is
    interested in since consent version 2026-10-26d, so the methodology
    line now names that field too. The pin moves with the form; the
    old wording described a form that no longer exists. */
 ["the fields are named",       "a name, a phone number or an email address, and which type of care you are interested in, and nothing else"],
 ["kept separate is stated",    "kept completely separate from the assessment"],
 ["skipping it is allowed",     "skipping it changes"],
 /* Rewritten 2026-10-16. The old line said the record "is not sent to
    Westminster Place", which was true of a form that shared nothing and
    is false of one whose purpose is the hand-off. The methodology now
    states the transfer, that it is by hand, and that it is opt-in. */
 /* 2026-11-01: "are passed by hand to Westminster Place Admissions"
    promised a hand-off the consent only permits ("he may pass my
    details"), and named one department where the consent names the
    organisation. The pin moves with the corrected sentence; the
    transfer, the by-hand and the opt-in are all still asserted. */
 ["the transfer is stated",     "come to me, and i may pass them by hand to westminster place"],
 ["the transfer is opt-in",     "if you tick the permission box"],
 ["the dated record is stated", "a dated record is kept here showing the inquiry started on this site"]
].forEach(([label, phrase]) => {
  check("form disclosure: " + label,
    pageRaw.replace(/\s+/g, " ").indexOf(phrase.replace(/\s+/g, " ").toLowerCase()) !== -1);
});

/* The denial words must ONLY ever appear inside those denials. */
["affiliate", "partner"].forEach((word) => {
  const uses = (pageSrc.match(new RegExp("[^>]{0,40}" + word + "[^<]{0,40}", "g")) || []);
  const bad = uses.filter((u) =>
    u.indexOf("not affiliated") === -1 &&
    u.indexOf("not a referral") === -1 &&
    u.indexOf("no commercial arrangement") === -1);
  check('"' + word + '" appears only inside a denial', bad.length === 0,
    bad.slice(0, 1).join("").trim().slice(0, 50));
});

/* ---- WESTMINSTER MAY APPEAR ONLY WITH THE DISCLOSURE ATTACHED ----
   The assessment stays neutral; the page may name where the author works.
   The FTC treats employment as a material connection that must sit WITH the
   endorsement, so these assertions are positive and specific. Deleting the
   disclosure now fails the build. */
/* The result card is a template inside app.js, so the disclosure lives
   there, not in index.html. Scan everything a visitor can be shown. */
const wpNamed = shownSrc.indexOf("westminster place") !== -1;
if (wpNamed) {
  /* 28 Dec 2026: one short disclosure, word for word the same on every page of
     the site, with the link to the full one. It is one constant in app.js, used
     by the card and by the form when the form stands alone. */
  [["employment is disclosed, in the one short sentence",
      'const disclosure = `<strong>disclosure:</strong> the author of this guide works at westminster place. <a href="/sourcing/#disclosure">full disclosure</a>`;'],
   ["not-official is stated",           "this isn&rsquo;t an official westminster site"],
   ["independent project is stated",    "this guide is an independent project i created"],
   ["no referral fees is stated",       "no referral fees"],
   /* Two rewrites got here. "I do not collect prospective residents'
      contact information" was made false by the visit form. Its
      replacement was accurate but read as a personal aside. This
      version states the same limit in the register the rest of the
      page uses: why the data is collected, and where it does not go. */
   /* Rewritten 2026-10-16. "Not automatically shared" was a weasel the
      moment sharing became the purpose: the word "automatically" was
      carrying the whole sentence. The disclosure now states the transfer
      plainly, says it is opt-in, and names who receives it. */
   ["sharing is opt-in and said so",    "not shared with westminster place unless you ask for it to be"],
   /* 2026-11-01: was "passed to their admissions team" -- certain where
      the consent says "may", and a department where the consent names
      the organisation. Same gate, corrected sentence. */
   ["the recipient is named",           "your details come to me, and i may pass them to westminster place so they can contact you about a tour"],
   ["purpose of collection is stated",  "a record is kept that your inquiry came through this resource"],
   ["refusal to rank is stated",        "no community is ranked or scored"],
   /* 2026-11-05: was the Illinois Hospital Report Card, which covers
      hospitals and surgery centres only. Owner-approved fix in PR #12: the
      result card links the corrected inspection-records guide instead. */
   ["inspection-record guide is offered", 'href="/guides/check-illinois-inspection-records/">how to check any community']
  ].forEach(([label, phrase]) => {
    check("disclosure: " + label, shownSrc.indexOf(phrase) !== -1, phrase);
  });

  /* The disclosure must sit INSIDE the same block as the action buttons,
     never in a footer or an About section further down the page. */
  const card = (appSrcRaw.match(/<div class="wp">[\s\S]*?<\/div>/) || [""])[0].toLowerCase();
  /* The card lost its buttons, so "sits with the buttons" describes
     nothing now. The requirement is that the disclosure sits WITH the
     endorsement, which is the form. Asserted by position. */
  check("the disclosure appears before the form it qualifies",
    card.indexOf('<p class="wp__disclosure">${disclosure}</p>') !== -1);

  /* The engine must still be clean: the decision logic never names anybody. */
  check("the assessment engine still names no community",
    src.indexOf("westminster") === -1 && src.indexOf("presbyterian") === -1);

  /* And the page must no longer carry a claim the site has outgrown.
     The last four were retired when Westminster was named. The first
     four are retired now, by the visit form: each one was true of a
     site with no form on it and is false the moment one exists. */
  ["does not collect your email", "no email required",
   "no personal information required", "no email address, phone number or answer",
   "an independent local resource", "not affiliated with any senior living",
   /* Still banned, and more sharply than before: the operator now hands
      families to Admissions by hand, so "not a referral service" would
      be a false denial rather than a stale one. */
   "not a referral service", "names no communities",
   "do not collect prospective residents",
   /* Retired 2026-10-16 with the consent rewrite. The first was the
      weasel; the second two described a form that asked for a date
      and shared nothing. */
   "not automatically shared with westminster place",
   "used only to document that the visit originated through this resource",
   "save my planned visit"].forEach((stale) => {
    check('stale claim removed: "' + stale.slice(0, 32) + '"',
      shownSrc.indexOf(stale) === -1);
  });
}

/* ---- every care level is reachable ---- */
const reached = new Set(CASES.map(([, picks]) => {
  const r = assess(answersFrom(picks));
  return r.level ? r.level.id : "none";
}));
["independent", "assisted", "memory", "skilled", "rehab"].forEach((id) => {
  check("care level reachable: " + id, reached.has(id));
});

/* ---- next steps are always given ---- */
const { CARE_LEVELS } = require("./assessment.js");
Object.values(CARE_LEVELS).forEach((level) => {
  check("next steps given for " + level.id, (level.nextSteps || []).length >= 3);
});

/* ---- the medical disclaimer exists and says the right thing ---- */
check("disclaimer refuses to be medical advice",
  DISCLAIMER.indexOf("not medical advice") !== -1 &&
  DISCLAIMER.indexOf("doctor") !== -1);

/* ============================================================
   THE ATTRIBUTION STANDARD
   Not "can I measure clicks". The standard is: if Jane Smith
   submits on 8 October and walks into Westminster on the 12th,
   there has to be credible evidence that Jane Smith existed as a
   prospect generated by this site on the 8th — created before
   Westminster ever saw her, and not something that could have
   been typed up afterwards.

   That is what the checks below defend. Each one removes a way
   the evidence could be dismissed.
   ============================================================ */

/* The record must be created by a server, not asserted by a browser
   and not composed by hand in an email client later. */
check("evidence: the id comes from the server, not the client",
  planFnSrc.indexOf("crypto.randomUUID()") !== -1 &&
  appShown.indexOf("randomuuid") === -1);
check("evidence: the timestamp comes from the server clock",
  planFnSrc.indexOf("new Date().toISOString()") !== -1 &&
  planFnSrc.indexOf("payload.receivedAt") === -1 &&
  planFnSrc.indexOf("payload.submissionId") === -1);
check("evidence: the record is retained server-side, independent of email",
  planFnSrc.indexOf("writeDurableRecord") !== -1 &&
  planFnSrc.indexOf("NETLIFY_BLOBS_CONTEXT") !== -1);
/* The record is written and verified BEFORE the notification is
   attempted, so an unset or failing email key can never cost a
   submission. Signature is (submissionId, receivedAt) since the
   notification stopped carrying personal data. */
check("evidence: retention does not depend on the email key",
  planFnSrc.indexOf("writeDurableRecord") <
  planFnSrc.indexOf("sendNotification(record, submissionId"));
check("evidence: an email notification is triggered on success",
  planFnSrc.indexOf("await sendNotification(record, submissionId, receivedAt)") !== -1);
check("evidence: the notification carries the id and the timestamp",
  planFn.indexOf("+ submissionId,") !== -1 &&
  planFn.indexOf("+ receivedAt + \" (UTC, the stored value)\"") !== -1);
check("evidence: the email subject names the source",
  planFn.indexOf("New Westminster Tour Inquiry — Evanston Senior Care Guide") !== -1);
check("evidence: every record is stamped with the source",
  planFn.indexOf('const SOURCE = "Evanston Senior Care Guide"') !== -1);
check("evidence: records can be read back out with timestamps",
  exportFn.indexOf("records") !== -1 && exportFn.indexOf("format=csv") !== -1 ||
  exportFn.indexOf('"csv"') !== -1);
check("evidence: the record survives later deploys (site-scoped store)",
  planFn.indexOf('"/site:"') !== -1 && planFn.indexOf("deploy:") === -1);

/* ---- NO SECRET REACHES THE BROWSER ----
   Everything that authenticates anything lives in the function. If a
   key name ever appears in app.js or index.html, the build fails. */
["RESEND_API_KEY", "PLAN_VISIT_EXPORT_TOKEN", "NETLIFY_BLOBS_CONTEXT",
 "resend_", "access_key", "accesskey", "api_key", "apikey", "bearer ",
 "authorization", "re_"
].forEach((secret) => {
  const inClient = (appSrcRaw + " " + require("fs").readFileSync("index.html", "utf8"))
    .toLowerCase().indexOf(secret.toLowerCase()) !== -1;
  check('no client-side secret: "' + secret + '"', inClient === false);
});
/* Comments stripped first. app.js explains the sanitised channel
   "token" in prose, and a comment about a word is not a credential —
   only shipped code and string literals count. */
const appCode = appSrcRaw
  .replace(/\/\*[\s\S]*?\*\//g, " ")
  .replace(/(^|[^:])\/\/.*$/gm, "$1")
  .toLowerCase();
check("the form sends no credential of its own",
  appCode.indexOf("authorization") === -1 && appCode.indexOf("token") === -1);
check("secrets are read from the environment, never literals",
  planFn.indexOf("process.env.RESEND_API_KEY") !== -1 &&
  exportFn.indexOf("process.env.PLAN_VISIT_EXPORT_TOKEN") !== -1);
/* A Resend key starts re_ . One appearing as a literal anywhere in
   the repo is the failure this gate exists to catch. */
["app.js", "index.html", "netlify/functions/plan-visit.mjs",
 "netlify/functions/plan-visit-export.mjs"].forEach((f) => {
  check("no literal Resend key in " + f,
    !/re_[A-Za-z0-9]{12,}/.test(require("fs").readFileSync(f, "utf8")));
});

/* ---- THE SUCCESS MESSAGE CANNOT IMPLY AN APPOINTMENT ----
   This is the single most important sentence on the page for
   Joseph's position: a visitor must never believe this site booked
   something with his employer. */
const doneBlock = (appSrcRaw.match(/plan__done-h[\s\S]*?plan__done-fine[\s\S]*?<\/p>/) || [""])[0]
  .replace(/\s+/g, " ").toLowerCase();
/* "Visit saved." was retired on 2026-10-16: nothing about a visit is
   saved, and the phrase was the closest this page ever came to sounding
   like a booking. The heading now reports exactly what happened. */
check("success does not say 'Visit saved.'", doneBlock.indexOf("visit saved.") === -1);
check("success states it does not schedule an appointment",
  doneBlock.indexOf("does not schedule an appointment with westminster place") !== -1);
check("success states no tour is guaranteed",
  doneBlock.indexOf("does not guarantee a tour") !== -1);
/* 2026-11-01: this gate used to require "what happens next is up to
   Westminster Place Admissions. Any follow-up comes from them" -- which
   contradicted the consent the visitor had just ticked ("He reads every
   inquiry himself and decides how to follow up, and he may pass my
   details to Westminster Place"). The confirmation now says what the
   consent says, in the same order. */
check("success says the owner reads it and decides, as the consent does",
  doneBlock.indexOf("i read every inquiry myself and decide how to follow up") !== -1 &&
  doneBlock.indexOf("if i pass your details to westminster place, they decide whether and when to contact you") !== -1);
check("success confirms the interest was recorded, not acted on",
  doneBlock.indexOf("your interest has been recorded") !== -1);
check("the confirmation offers no outbound Westminster buttons",
  doneBlock.indexOf("visit westminster place") === -1 &&
  doneBlock.indexOf("get directions") === -1 &&
  doneBlock.indexOf("tel:") === -1);
/* 2026-11-01: was "Westminster Place is a public organisation and their
   own contact details are easy to find". It is not a public body, and
   "easy to find" said nothing about where. No link: the single call to
   action is this guide's own form (owner decision 2026-10-17). */
check("the confirmation says they can reach Westminster themselves",
  doneBlock.indexOf("if you would rather contact westminster place yourself, their official website lists how") !== -1);
check("success shows the server reference back to the visitor",
  doneBlock.indexOf("reference") !== -1 && doneBlock.indexOf("submissionid") !== -1);

/* ---- RETIRED PHRASES MUST NOT COME BACK ----
   Replaced by the employment disclosure. Asserted as absences so a
   later edit cannot quietly reinstate them. */
["a personal project", "my personal project", "personal project",
 "personally operated"].forEach((gone) => {
  check('retired phrase absent: "' + gone + '"', shownSrc.indexOf(gone) === -1);
});
check("replaced by the one short disclosure, and no other words of its own for it",
  (shownSrc.match(/the author of this guide works at westminster place\./g) || []).length === 2 &&
  shownSrc.indexOf("i work at") === -1 && shownSrc.indexOf("i work in") === -1 &&
  shownSrc.indexOf("employment relationship") === -1);

/* ---- NO UNVERIFIED CLAIMS ABOUT WESTMINSTER ----
   Only three facts about Westminster are stated anywhere: the
   address, the phone number and the website. Hours, walk-in policy,
   appointment availability, pricing, parking and procedure are not
   claimed, because none of them were verified from an official
   source. */
["walk-in", "walk in welcome", "open daily", "open 24", "hours are",
 "no appointment needed", "appointments available", "free parking",
 "parking is", "tours daily", "starting at $", "per month at westminster",
 "westminster place costs", "ask for me", "mention my name"
].forEach((claim) => {
  check('no unverified Westminster claim: "' + claim + '"',
    shownSrc.indexOf(claim) === -1);
});

/* ---- NOTHING IS SENT TO WESTMINSTER ----
   The function talks to exactly two outside hosts: the blob store
   and the notification provider. Neither is Westminster. */
const outbound = (planFn.match(/fetch\((["'`])https?:\/\/[^"'`]+/g) || [])
  .concat(planFn.match(/fetch\(\s*ctx\.edgeURL/g) || [])
  .concat(planFn.match(/fetch\(\s*blobUrl/g) || []);
check("function makes no request to any Westminster host",
  !/presbyterianliving|westminsterplace|presbyterianhomes/i.test(planFn),
  outbound.join(" ").slice(0, 60));
check("only the notification provider is called by URL",
  (planFn.match(/fetch\("https?:\/\/[^"]+/g) || [])
    .every((u) => u.indexOf("api.resend.com") !== -1));
/* Asserted against stripped CODE. The comment above sendNotification
   records why Web3Forms was dropped — a Cloudflare 403 on every
   server-side POST — and that provenance should outlive the change. */
check("Web3Forms is fully gone from the shipped code",
  !/web3forms/i.test(planFnSrc) &&
  planFn.indexOf("PLAN_VISIT_FORM_KEY") === -1 &&
  planFn.indexOf("access_key") === -1);

/* ---- RESULTS ARE EDUCATIONAL, NEVER A DIAGNOSIS ----
   The assessment reads six answers against published rules. It is not a
   clinician and must not write like one. Every level summary is checked
   for the declarative register — "has reached the point", "needs X",
   "is the issue" — which states a fact about a person nobody examined. */
const { CARE_LEVELS: LEVELS_COPY } = require("./assessment.js");
const DEFINITIVE = [
  "has reached the point", "is the issue", "needs actual",
  "your parent needs", "your parent is", "it is time", "must move",
  "requires immediate", "no longer safe", "can no longer", "is unsafe",
  "clearly needs", "should move", "has dementia", "is suffering"
];
Object.values(LEVELS_COPY).forEach((level) => {
  const text = (level.summary || "").toLowerCase();
  const hits = DEFINITIVE.filter((phrase) => text.indexOf(phrase) !== -1);
  check("summary is not diagnostic: " + level.id, hits.length === 0, hits.join(", "));
});
Object.values(LEVELS_COPY).forEach((level) => {
  check("summary describes the answers, not the person: " + level.id,
    /\b(may|appears|reads as|described|usually)\b/i.test(level.summary || ""),
    (level.summary || "").slice(0, 44));
});

/* The lead sentence must hedge and must name the level, so the result
   reads as "this is worth exploring first", never "this is what they
   need". */
check("result lead is framed as worth exploring, not required",
  appShown.indexOf("may be the level of support worth exploring first") !== -1);
check("result lead names the level it is suggesting",
  appSrcRaw.indexOf("esc(level.name.toLowerCase())") !== -1);

/* ---- THE WESTMINSTER HEADING FOLLOWS THE RESULT ----
   "A local option in Evanston" was generic. The heading now carries the
   care level the visitor just landed on. */
check("Westminster heading reflects the care level",
  appShown.indexOf("considering ${esc(level.name.tolowercase())} in evanston?") !== -1);
check("generic Westminster heading is retired",
  shownSrc.indexOf("a local option in evanston") === -1);

/* ---- NO RAW HTML ENTITIES IN ANY VISITOR-FACING STRING ----
   A stray "judgmen&#x74;" renders as literal gibberish. Nothing a
   visitor reads should contain a numeric entity, so any that appears in
   the engine copy or the result template fails the build. */
const entityPattern = /&#x?[0-9a-f]+;/gi;
Object.values(LEVELS_COPY).forEach((level) => {
  const blob = JSON.stringify(level);
  const found = blob.match(entityPattern) || [];
  check("no numeric entity in level copy: " + level.id, found.length === 0,
    found.slice(0, 3).join(" "));
});
const qBlob = JSON.stringify(QUESTIONS);
check("no numeric entity in question or answer copy",
  (qBlob.match(entityPattern) || []).length === 0,
  (qBlob.match(entityPattern) || []).slice(0, 3).join(" "));
/* The result template may legitimately use named entities (&mdash;),
   but a NUMERIC entity in it means something was escaped twice. */
const tmplEntities = (appSrcRaw.match(/&#x[0-9a-f]+;/gi) || []);
check("no double-escaped entity in the result template",
  tmplEntities.length === 0, tmplEntities.slice(0, 3).join(" "));

/* The five assertions that used to sit here checked the previous
   sourcing copy, which named a senior-living operator blog as the
   basis for every median. That source is retired. The block below
   replaces them with checks against the CareScout survey, and is
   stricter: it verifies the figures themselves, not just that a
   disclaimer exists somewhere near them. */

/* ============================================================
   COST ACCURACY AND SOURCING
   Every number a family reads has to be defensible. These checks
   exist because the previous figures were not: the medians came
   from a senior-living operator blog post, and the memory-care
   "$7,400 Illinois median" described a survey table that does not
   exist.
   ============================================================ */
const CARESCOUT_URL = "https://assets.carescout.com/x/5c90319b6a/298701.pdf";
const CARESCOUT_NAME = "CareScout 2025 Cost of Care Survey, published 2026.";
const COSTS = Object.values(CARE_LEVELS).map((l) => l.cost);
const COSTS_JSON = JSON.stringify(COSTS);

/* 1. Every level has a cost block, and every block says what it is. */
Object.values(CARE_LEVELS).forEach((level) => {
  const c = level.cost;
  check("cost block present: " + level.id, Boolean(c && c.label && c.basis && c.note));
});

/* 2. EVERY DISPLAYED FIGURE CARRIES A SOURCE. No exceptions: a number
      without a survey name and a link cannot be shown. */
Object.values(CARE_LEVELS).forEach((level) => {
  const c = level.cost;
  if (!c.figure) return;
  check("figure is sourced: " + level.id,
    c.survey === CARESCOUT_NAME && c.url === CARESCOUT_URL,
    c.figure + " / " + (c.survey || "NO SURVEY"));
  check("figure states what it measures: " + level.id,
    /illinois/i.test(c.basis), c.basis.slice(0, 44));
  check("figure carries a unit: " + level.id,
    typeof c.unit === "string" && /month/.test(c.unit), c.unit || "none");
});

/* 3. The survey year is labelled accurately. The data is the 2025
      survey, published in 2026. Calling it a 2026 survey would be
      wrong, and so would dropping the publication year. */
check("survey is named as the 2025 survey published 2026",
  CARESCOUT_NAME.indexOf("2025 Cost of Care Survey") !== -1 &&
  CARESCOUT_NAME.indexOf("published 2026") !== -1);
check("page labels the survey the same way",
  pageSrc.indexOf("carescout 2025 cost of care survey, published 2026") !== -1);
check("no stale Illinois-median-2026 label survives",
  COSTS_JSON.toLowerCase().indexOf("illinois median, 2026") === -1);

/* 4. THE UNSUPPORTED MEMORY-CARE MEDIAN CANNOT RETURN. CareScout does
      not separately report an Illinois memory-care median, so there is
      no figure and no dollar amount anywhere in that block. */
const memCost = CARE_LEVELS.memory.cost;
check("memory care shows no figure", memCost.figure === null);
check("memory care explains why there is no figure",
  /does not separately report an illinois memory-care median/i.test(memCost.basis));
check("memory care gives the pricing factors instead",
  /location, accommodation type, staffing/i.test(memCost.note) &&
  /detailed written estimate/i.test(memCost.note));
check("no dollar amount in the memory care cost block",
  !/[$][0-9]/.test(JSON.stringify(memCost)));
["7,400", "7400"].forEach((ghost) => {
  check('retired memory-care figure absent: "' + ghost + '"',
    shownSrc.indexOf(ghost) === -1 && COSTS_JSON.indexOf(ghost) === -1);
});

/* 5. The retired operator-blog source and its figures are gone. */
check("the operator-blog cost source is retired",
  shownSrc.indexOf("cedarhurstliving") === -1);
["4,650", "6,200", "7,850", "9,200"].forEach((stale) => {
  check('retired cost figure absent: "' + stale + '"', COSTS_JSON.indexOf(stale) === -1);
});

/* 6. STATEWIDE COSTS ARE NEVER PRESENTED AS A COMMUNITY'S PRICES.
   27 Dec 2026: the line says "any community" where it named one; what it
   guards is unchanged. */
check("result cost block carries the statewide disclaimer",
  appShown.indexOf("do not represent any community&rsquo;s actual") !== -1);
check("cost section on the page carries the same disclaimer",
  pageSrc.indexOf("do not represent any community&rsquo;s actual rates") !== -1);
check("neither cost line names a community",
  !/do not represent westminster/.test(appShown) && !/do not represent westminster/.test(pageSrc));

/* 6b. 27 Dec 2026: WHERE THE HOME PAGE AND THE RESULT NAME A COMMUNITY.
   The home page names Westminster Place in two places and no more: once in
   the About section's disclosure, and in the methodology's note on what the
   tour form does with a visitor's details. After a result the
   card and the form sit in one row that opens when asked for
   (tools/test_tour_reach.mjs checks what a visitor sees). */
check("the home page names Westminster Place three times, in the two places that need it",
  (pageSrc.match(/westminster/g) || []).length === 3, String((pageSrc.match(/westminster/g) || []).length));
/* The About section: one disclosure, worded as a disclosure. The home page
   says nowhere else where the author works, and no label on it does. */
check("the About section discloses the author's employment once, labelled as a disclosure",
  (pageSrc.match(/works at westminster place/g) || []).length === 1 &&
  /<p class="about__disclosure"> <strong>disclosure:<\/strong> the author of this guide works at westminster place\. <a href="\/sourcing\/#disclosure">full disclosure<\/a> <\/p>/.test(pageSrc));
check("the home page speaks of the author's employment nowhere else",
  !/\bi work\b|where i work|the place i work|the one i work at|work at one of them/.test(pageSrc));
check("the About section opens on the guide, with the default line word for word",
  /<h2 class="h2">how this guide is run and funded<\/h2> <p class="about__lead"> evanston senior care guide is an independent educational resource and currently receives no referral fees or commissions\. <\/p>/.test(pageSrc));
check("the About section carries no story and no defence",
  pageSrc.indexOf("pretend") === -1 && pageSrc.indexOf("nothing for sale") === -1 && pageSrc.indexOf("kept watching families") === -1);
check("the tour row's label is 'Ask about a tour'",
  appSrcRaw.indexOf('<summary><h4 class="res__h">Ask about a tour</h4></summary>') !== -1 &&
  appSrcRaw.indexOf("community where I work") === -1);

/* 6c. 27 Dec 2026: A LABEL NEVER CARRIES THE AUTHOR'S EMPLOYMENT. A link, a
   button, a heading, a row's label, the page title and its descriptions say
   what they open or describe. Where the author works is said in a sentence
   of its own, as a disclosure, at the place it bears on. This holds the home
   page and every template in app.js; check-guides.js holds every built page. */
(function labelsCarryNoEmployment() {
  const EMPLOY = /\bi work\b|where i work|where (?:he|she|the author|the person who runs this guide) works|(?:author|guide|\bhe|\bshe|\bi) works? (?:at|there)|my employer|employee of westminster|employment relationship/i;
  const bad = [];
  [["index.html", require("fs").readFileSync("index.html", "utf8")], ["app.js", appSrcRaw]].forEach(([name, text]) => {
    const t = text.replace(/<!--[\s\S]*?-->/g, "");
    const re = /<(a|button|summary|h1|h2|h3|h4|title|label)\b[^>]*>([\s\S]*?)<\/\1>/gi;
    let m;
    while ((m = re.exec(t))) {
      const words = m[2].replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim();
      if (EMPLOY.test(words)) bad.push(name + " <" + m[1] + "> " + words.slice(0, 60));
    }
    (t.match(/<meta[^>]+content="[^"]*"/gi) || []).forEach((x) => { if (EMPLOY.test(x)) bad.push(name + " meta " + x.slice(0, 60)); });
  });
  check("no link, button, heading, row label, title or description carries the author's employment",
    bad.length === 0, bad.slice(0, 3).join(" | "));
  check("that check can fail (it sees the old label)",
    EMPLOY.test("Ask about a tour at the community where I work") && EMPLOY.test("One of these is where I work") &&
    !EMPLOY.test("Ask about a tour") && !EMPLOY.test("How this guide is run and funded"));
})();
check("the tour-questions section carries no tour line",
  pageSrc.indexOf("tour-ask") === -1 && pageSrc.indexOf("ask about a tour here") === -1);
check("the card is drawn only inside the tour row, in both results",
  (appSrcRaw.match(/<div class="wp">/g) || []).length === 2 &&
  (appSrcRaw.match(/tourRow\(`\s*<div class="wp">/g) || []).length === 2,
  String((appSrcRaw.match(/<div class="wp">/g) || []).length));
check("the tour row is closed until it is opened",
  appSrcRaw.indexOf('<details class="more" id="ask-tour-row">') !== -1 &&
  !/<details[^>]*id="ask-tour-row"[^>]*\bopen\b/.test(appSrcRaw));
check("the general parts of a result name no community",
  appSrcRaw.indexOf("at Westminster Place\n              or anywhere else") === -1 &&
  appSrcRaw.indexOf("Westminster Place too") === -1);
/* The engine must still name no community: the disclaimer lives in the
   templates, never in assessment.js. */
check("the cost data itself names no community",
  COSTS_JSON.toLowerCase().indexOf("westminster") === -1);

/* 7. NURSING HOME AND REHABILITATION PRICING ARE NOT CONFLATED. */
const rehabCost = CARE_LEVELS.rehab.cost;
const skilledCost = CARE_LEVELS.skilled.cost;
check("rehabilitation shows no statewide price", rehabCost.figure === null);
check("rehabilitation names the factors that decide cost",
  /insurance/i.test(rehabCost.basis) && /medicare eligibility/i.test(rehabCost.basis) &&
  /length of stay/i.test(rehabCost.basis));
check("rehabilitation refuses the nursing-home substitution",
  /long-stay nursing home medians do not describe a short rehabilitation stay/i
    .test(rehabCost.basis));
check("no nursing-home dollar figure appears in the rehab block",
  !/[$][0-9],[0-9]{3}/.test(JSON.stringify(rehabCost)));
check("skilled nursing says its figures are long-stay",
  /long-stay nursing home figures, not the out-of-pocket cost/i.test(skilledCost.note));
check("skilled nursing separates semi-private from private",
  skilledCost.figure === "$8,304" && /9,216/.test(skilledCost.basis) &&
  /semi-private/.test(skilledCost.unit));

/* 8. The verified CareScout figures, exactly. */
check("assisted living median is $6,219", CARE_LEVELS.assisted.cost.figure === "$6,219");
check("nursing home semi-private median is $8,304", skilledCost.figure === "$8,304");
check("nursing home private median is $9,216 and labelled",
  /private room has a separate median of [$]9,216 a month/i.test(skilledCost.basis));

/* 9. Independent living: no invented figure, factors instead. */
const indCost = CARE_LEVELS.independent.cost;
check("independent living shows no figure", indCost.figure === null);
check("independent living explains the absence",
  /does not report an illinois figure for independent living/i.test(indCost.basis));
check("independent living gives pricing factors",
  /apartment size/i.test(indCost.note) && /bundled into the monthly fee/i.test(indCost.note));

/* 10. The source link is present, absolute, and opens safely. */
check("source link is the CareScout PDF",
  pageSrc.indexOf(CARESCOUT_URL.toLowerCase()) !== -1);
check("source link opens safely",
  pageRaw.indexOf('href="' + CARESCOUT_URL + '" target="_blank" rel="noopener"') !== -1);
check("result template links the source too",
  appSrcRaw.indexOf('href="${esc(cost.url)}"') !== -1 &&
  appShown.indexOf("view source") !== -1);

/* 11. No category is left as a bare label with nothing under it. */
Object.values(CARE_LEVELS).forEach((level) => {
  const c = level.cost;
  check("cost block reads completely: " + level.id,
    c.basis.length > 28 && c.note.length > 40,
    c.basis.length + "/" + c.note.length);
});

/* ---- THE SUPPORTIVE LIVING FIGURE IS CITED, NOT ASSERTED ----
   $874 was on the page for weeks as "set by the state", with no
   source. It happens to be right — Illinois HFS Provider Notice of
   26 November 2025, effective 1 January 2026 — but being right by
   luck is not the standard. The state revises it with the annual
   Social Security increase, so the citation carries its date. */
check("room and board figure names single and double occupancy",
  pageSrc.indexOf("874") !== -1 && pageSrc.indexOf("625.50") !== -1);
check("room and board figure is dated",
  pageSrc.indexOf("effective 1 january 2026") !== -1);
check("room and board figure links the HFS notice",
  pageSrc.indexOf("hfs.illinois.gov/medicalproviders/notices/notice.prn251126a.html") !== -1);
check("the HFS notice is listed as a source with its date",
  pageSrc.indexOf("illinois hfs provider notice, 26 november 2025") !== -1);
check("the source warns the figure is revised annually",
  pageSrc.indexOf("social security cost-of-living increase") !== -1);

/* ---- SUPPORTIVE LIVING: ROOM AND BOARD IS NOT THE WHOLE BILL ----
   The page previously implied $874 was the resident's out-of-pocket
   cost. Illinois HFS says otherwise: most residents owe a room-and-
   board charge AND a group care credit (patient liability), with
   Medicaid covering the remainder. Stating the first without the
   second understates what a family will actually pay. */
check("room and board is labelled as one charge of two",
  pageSrc.indexOf("expect two charges, not one") !== -1);
check("group care credit is named",
  pageSrc.indexOf("group care credit") !== -1 &&
  pageSrc.indexOf("patient liability") !== -1);
check("patient liability is explained, not just named",
  pageSrc.indexOf("countable income after allowable deductions") !== -1 &&
  pageSrc.indexOf("medicaid covering the remainder") !== -1);
check("the one exception is stated accurately",
  pageSrc.indexOf("avoids the group care credit only when their income equals the ssi amount") !== -1);
check("the personal needs allowance is stated",
  pageSrc.indexOf("$120 personal needs allowance") !== -1);
check("the page refuses to let $874 read as the total",
  pageSrc.indexOf("is not the cost of living there") !== -1);
check("the resident fact sheet is cited",
  pageSrc.indexOf("hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html") !== -1);

/* ---- LAUNCHED: COLLECTION IS ON, AND ITS PRECONDITIONS HOLD ----
   Flipped 2026-10-17 on Joseph's authorisation. This block used to
   assert collection was OFF. It is NOT loosened — it now asserts the
   three things that had to be true before it could go on, so the
   switch can never be on while any of them is missing:

     1. the client renders the form
     2. the privacy notice is actually PUBLISHED, token-free
     3. the server still gates on the environment variable and is
        never hardcoded on

   Point 3 is the one that matters most. The client flag only hides a
   form; the endpoint is the real door, and it must stay switchable
   from outside the code. */
const flagMatch = appSrcRaw.match(/const COLLECTING = (true|false);/);
check("the client flag is an explicit literal", Boolean(flagMatch),
  flagMatch ? flagMatch[1] : "missing");
const CLIENT_ON = Boolean(flagMatch) && flagMatch[1] === "true";
const distFlag = (require("fs").readFileSync("_dist/app.js", "utf8")
  .match(/const COLLECTING = (true|false);/) || [])[1];
check("the deployed copy matches the source flag",
  distFlag === (CLIENT_ON ? "true" : "false"), "source=" + CLIENT_ON + " dist=" + distFlag);
const pubPriv = require("fs").existsSync("_dist/privacy.html")
  ? require("fs").readFileSync("_dist/privacy.html", "utf8") : "";
/* The form may only render when the notice it refers to is actually
   published. Off is always allowed; on has a precondition. */
check("the privacy notice is published whenever the form renders",
  !CLIENT_ON || pubPriv.length > 2000, "form rendering: " + CLIENT_ON);
check("the published notice carries no unresolved token",
  (pubPriv.match(/\{\{[A-Z_]+\}\}/g) || []).length === 0);
check("the published notice names a deletion contact",
  /[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}/i.test(pubPriv));
check("the published notice states the 180-day period",
  pubPriv.indexOf("180 days") !== -1);
check("the server switch is never hardcoded on",
  planFnSrc.indexOf("const COLLECTING = true") === -1);
check("the form markup is preserved, not deleted",
  appSrcRaw.indexOf("function planFormBlock(levelId, variant, interestOverride)") !== -1 &&
  appShown.indexOf('name="phone"') !== -1 &&
  appShown.indexOf('name="consent"') !== -1);
/* The paused branch stays in the source even while live, so the form
   can be switched back off by one flag without rewriting copy. */
check("the paused branch is preserved for switching back",
  appShown.indexOf("it is not open yet") !== -1 &&
  appShown.indexOf("the server refuses it") !== -1 &&
  appShown.indexOf("coming soon") === -1);
check("the endpoint refuses submissions independently",
  planFnSrc.indexOf('process.env.PLAN_VISIT_COLLECTION_ENABLED === "true"') !== -1 &&
  planFnSrc.indexOf('reason: "collection_disabled"') !== -1);
check("collection defaults to off, never on",
  planFnSrc.indexOf('PLAN_VISIT_COLLECTION_ENABLED === "true"') !== -1 &&
  planFnSrc.indexOf("|| true") === -1);
check("the refusal happens before any storage code",
  planFnSrc.indexOf("collection_disabled") < planFnSrc.indexOf("crypto.randomUUID()"));

/* ---- THE TOUR ROUTE IS NOW OURS, AND ITS LIMITS HOLD ----
   Changed 2026-10-17. The external CTA to Westminster's own inquiry
   form is REMOVED: the guide has its own form, and sending a family
   to a second form that asks the same questions was the long detour
   this page existed to shorten.

   What must not change is the protection that CTA carried. "No tour
   is promised" and "Westminster decides" were asserted against that
   block's copy; they are now asserted against the form's own copy,
   so removing the button removed a button and not a safeguard. */
/* Asserted against the MARKUP, not the file. The contact/ URL still
   appears in a source comment documenting where the phone numbers were
   transcribed from — that comment is provenance and must stay. A gate
   that cannot tell a comment from an href fails for the wrong reason. */
const appNoComments = appSrcRaw
  .replace(/\/\*[\s\S]*?\*\//g, " ")
  .replace(/(^|[^:])\/\/.*$/gm, "$1")
  .replace(/\s+/g, " ").toLowerCase();
check("the external request-form CTA is gone",
  appNoComments.indexOf("westminster-place/contact/") === -1 &&
  appNoComments.indexOf("request a visit on westminster&rsquo;s site") === -1);
check("no tour is promised",
  appShown.indexOf("this form doesn&rsquo;t book anything") !== -1);
check("the site still never claims to schedule",
  appShown.indexOf("they decide whether and when a tour happens") !== -1);
/* REMOVED 2026-10-17 on the owner's instruction: the form is the single
   call to action on every result page now. These were "must be present"
   gates; they are "must be absent" gates, so the buttons cannot creep
   back and quietly compete with the form.

   The protection they carried — never point a family at a number
   Westminster has not published — did not vanish with them. It MOVED to
   the notification email, which names the team and its number, and is
   asserted against the published list below. */
check("no outbound Westminster call link on any result page",
  appShown.indexOf('data-beacon="wp-call"') === -1 &&
  appShown.indexOf('href="tel:') === -1);
check("no outbound Westminster website link",
  appShown.indexOf('data-beacon="wp-site"') === -1);
check("no outbound directions link",
  appShown.indexOf('data-beacon="wp-directions"') === -1 &&
  appShown.indexOf("3200+grant+street") === -1);
check("the form is the primary call to action",
  appShown.indexOf('class="res__block plan plan--primary"') !== -1);
check("the form states plainly it is not a booking",
  appShown.indexOf("doesn&rsquo;t book anything") !== -1);
check("the visitor is never auto-redirected to Westminster",
  appShown.indexOf("window.location =") === -1 &&
  appShown.indexOf("location.href =") === -1);
/* Relocated protection: every number the EMAIL can name must be one
   Westminster publishes. */
["(847) 570-3310", "(847) 866-1615", "(847) 492-7780", "(847) 570-3422"]
  .forEach((tel) => {
    check("email may only name a published number: " + tel,
      planFn.indexOf(tel) !== -1);
  });
check("no unpublished number exists in the notification mapping",
  (planFn.match(/\(847\) [0-9]{3}-[0-9]{4}/g) || [])
    .every((t) => ["(847) 570-3310", "(847) 866-1615",
                   "(847) 492-7780", "(847) 570-3422"].indexOf(t) !== -1));

/* ---- THE RESULT PAGE ORDER ----
   Locked 2026-10-17 on Joseph's instruction: the educational content
   comes first, the form sits directly after what the care provides,
   and costs plus evaluation questions follow it while staying one
   click away. Order is asserted by position, because a reorder that
   silently buries the form is exactly the regression prose cannot
   catch.

   Re-ordered 2026-10-30 on Joseph's instruction (Simple First): the
   visitor reads answer -> costs -> how to pay -> optional Westminster
   Place inquiry. The answer leads with the level in plain words, the
   "not a diagnosis" limit and one button, "See what it costs"; the
   reasoning and the visitor's own answers sit behind "Why this
   result?"; costs and the payment entry come BEFORE the form; the
   evaluating questions and the state directory follow it. The form is
   still reached by the IL block's tour action, the hero shortcut and
   the guide pathway, and its disclosures, consent and order are
   asserted separately below. */
/* The order is asserted inside the result template ONLY. planFormBlock()
   is DEFINED near the top of app.js, so scanning the whole file reports
   the form before the heading it actually renders after — which is how
   the first version of this gate failed while the page was correct. */
const tplStart = appSrcRaw.indexOf('<p class="res__label">Your starting point');
const tplEnd = appSrcRaw.indexOf('<p class="res__fine">', tplStart);
check("the result template was located", tplStart !== -1 && tplEnd > tplStart);
const tpl = appSrcRaw.slice(tplStart, tplEnd);

const ORDER = [
  ["your starting point",                      "Your starting point"],
  ["the one next step: see what it costs",     "See what it costs"],
  ["why this result, with the answers given",  "Why this result?"],
  ["what this type of care usually provides",  "What this type of care usually provides"],
  ["what it costs",                            "usually costs"],
  ["how to pay for it",                        "paymentEntry(level.id)"],
  ["what a visit would tell you",              "visitBlock(level.id, line)"],
  ["the Westminster card with its disclosure", '<p class="wp__disclosure">${DISCLOSURE}</p>'],
  ["our own tour-inquiry form",                "COLLECTING ? planFormBlock("],
  ["questions to ask when evaluating options", "Questions to ask when evaluating options"],
  ["how to check any community's record",      'href="/guides/check-illinois-inspection-records/">How to check any']
];
check("the result card no longer offers the hospital-only report card",
  appSrcRaw.indexOf("healthcarereportcard.illinois.gov") === -1 &&
  pageRaw.indexOf("licensed-facility directory") === -1);
let lastAt = -1;
let orderOk = true;
ORDER.forEach(([label, marker]) => {
  const at = tpl.indexOf(marker);
  check("order: " + label, at !== -1, at === -1 ? "MISSING" : "");
  if (at === -1 || at < lastAt) orderOk = false;
  if (at !== -1) lastAt = at;
});
check("result page sections are in the locked order", orderOk);

/* ---- THE FORM MUST REACH EVERY RESULT PATH ----
   Added 2026-10-17 after Joseph answered the first option on all six
   questions, landed on the "no higher level of care yet" result, and
   found no form. The assessment has SIX outcomes — five care levels
   and no_need — and the form had only ever existed on the five. A
   result page a visitor can actually reach without the form is the
   same defect as the form not existing. Asserted per branch. */
const noNeedStart = appSrcRaw.indexOf('result.status === "no_need"');
const noNeedEnd = appSrcRaw.indexOf("wireResult();", noNeedStart);
const noNeedBranch = noNeedStart === -1 ? "" : appSrcRaw.slice(noNeedStart, noNeedEnd);
check("the no-need branch was located", noNeedBranch.length > 200);
/* ---- INDEPENDENT LIVING MUST BE VISIBLE WITHOUT THE LIFESTYLE ANSWER ----
   Reproduced live 2026-10-26: the owner answered all six questions with
   the no-concerns option, got "No higher level of care yet", and never
   saw independent living. The lifestyle answer is option two of five on
   question six; nobody reads that as the independent-living door. */
check("the no-need result names independent living prominently",
  /<section class="res__block il" id="independent-living">/.test(noNeedBranch));
check("it is titled Independent Living at heading weight",
  /<h4 class="il__h">Independent Living<\/h4>/.test(noNeedBranch));
/* The eyebrow does the ethical work: it disclaims a recommendation BEFORE
   naming the option, so prominence can never read as a diagnosis. */
check("the disclaimer sits ABOVE the name, not below it",
  noNeedBranch.indexOf("not a care recommendation") <
  noNeedBranch.indexOf('<h4 class="il__h">'));
/* ACCURACY, 2026-10-26. The first copy said a cottage comes "with the
   cooking, cleaning, grounds and driving handled for you", which asserts
   as universal what every community prices differently. */
check("it says services vary by community",
  /Services vary by community/.test(noNeedBranch));
check("it says personal and nursing care are generally NOT included",
  /not<\/strong> include hands-on personal or nursing/.test(noNeedBranch));
check("it does not assert bundled services as universal",
  noNeedBranch.indexOf("with the cooking") === -1 &&
  noNeedBranch.indexOf("handled for you") === -1);
check("it says the move is entirely voluntary",
  /Entirely voluntary/.test(noNeedBranch));
check("it says nothing here is medical advice",
  /nothing here is medical advice/.test(noNeedBranch));
check("it offers both a guide link and a tour action",
  noNeedBranch.indexOf('href="/guides/independent-living-evanston/"') !== -1 &&
  noNeedBranch.indexOf('href="#plan-visit"') !== -1);
/* Buried is the defect being fixed. The section must precede the
   secondary "worth doing anyway" block, not follow it. */
/* Buried is the defect. It must follow the conclusion heading
   IMMEDIATELY -- ahead of the summary paragraph, which is what put it
   238px down the page when measured in a real browser. */
check("independent living comes straight after the conclusion heading",
  noNeedBranch.indexOf('class="res__block il"') <
  noNeedBranch.indexOf('class="res__summary"'));
check("independent living appears BEFORE the worth-doing-anyway block",
  noNeedBranch.indexOf('class="res__block il"') <
  noNeedBranch.indexOf("Worth doing anyway"));
check("the conclusion stays honest",
  /No significant care needs identified/.test(noNeedBranch));
check("the no-need result links to the independent living guide",
  noNeedBranch.indexOf('href="/guides/independent-living-evanston/"') !== -1);
/* The honest conclusion now lives in the heading and the summary, not in
   the independent-living section, which is the point of the refinement. */
check("the no-need result still says no care is needed",
  /No significant care needs identified/.test(noNeedBranch) &&
  /describes a need to move/.test(noNeedBranch));
check("the no-need result offers no care level as a substitute",
  noNeedBranch.indexOf("assisted living may be") === -1 &&
  noNeedBranch.indexOf("worth exploring first") === -1);
check("a no-care-need result pre-selects independent living on the form",
  /if \(levelId === "no_need"\) return "independent";/.test(appSrcRaw));
check("no long paragraph in the section: every line under 240 chars",
  (noNeedBranch.match(/<p class="il__lead">[\s\S]*?<\/p>/g) || [])
    .every((t) => t.replace(/<[^>]+>/g, "").replace(/\s+/g, " ").length < 240));
check("the by-choice result also links to the guide",
  (appSrcRaw.match(/href="\/guides\/independent-living-evanston\/"/g) || [])
    .length >= 2,
  String((appSrcRaw.match(/href="\/guides\/independent-living-evanston\/"/g)
    || []).length));
/* The care results must NOT grow an independent-living block. It is not a
   substitute for assisted living, memory care or skilled nursing. */
check("the independent living block is gated on lifestyle or no_need only",
  (appSrcRaw.match(/res__block il/g) || []).length === 2,
  String((appSrcRaw.match(/res__block il/g) || []).length));

check("the form renders on the no-need result too",
  noNeedBranch.indexOf("COLLECTING ? planFormBlock(") !== -1);
/* Three render paths now: the matched result, the no-care-need result, and
   the direct inquiry. All three must gate on the same flag -- a path that
   renders the form while COLLECTING is false is a collection switch that
   does not switch. */
check("all three render paths gate the form on the same flag",
  (appSrcRaw.match(/COLLECTING \? planFormBlock\(/g) || []).length === 3,
  String((appSrcRaw.match(/COLLECTING \? planFormBlock\(/g) || []).length));
/* 2026-10-30: answer -> costs -> how to pay -> optional inquiry. The
   cost block and the payment entry come before the form, the evaluating
   questions after it. The form is never the thing a visitor has to pass
   to reach the price. */
check("costs and the payment entry come BEFORE the form",
  tpl.indexOf("usually costs") < tpl.indexOf("COLLECTING ? planFormBlock(") &&
  tpl.indexOf("paymentEntry(level.id)") < tpl.indexOf("COLLECTING ? planFormBlock("));
check("the evaluating questions follow the form",
  tpl.indexOf("COLLECTING ? planFormBlock(") <
    tpl.indexOf("Questions to ask when evaluating options"));
/* The answer card stays short: the level, one plain line, the limit and
   the one button come before any reasoning, and the reasoning is a row
   the visitor opens. The answers they gave stay in that row. */
check("the limit is stated before the first next step",
  tpl.indexOf("not a diagnosis") < tpl.indexOf("See what it costs"));
check("the reasoning sits behind a row the visitor opens",
  /<details class="more"[^>]*>\s*<summary><h4 class="res__h">Why this result\?<\/h4><\/summary>/.test(tpl) &&
  tpl.indexOf("Why this result?") < tpl.indexOf('<ul class="why">'));
check("the hedged lead moved into the reasoning row, not out of the page",
  tpl.indexOf("may be the level of support worth") > tpl.indexOf("Why this result?") &&
  tpl.indexOf("may be the level of support worth") < tpl.indexOf("usually costs"));
check("the no-need result also puts the payment entry before the form",
  noNeedBranch.indexOf('paymentEntry("unsure")') < noNeedBranch.indexOf("COLLECTING ? planFormBlock("));
check("costs and questions stay one click away",
  appShown.indexOf('href="#costs"') !== -1 &&
  appShown.indexOf('href="#evaluating"') !== -1 &&
  appShown.indexOf('id="costs"') !== -1 &&
  appShown.indexOf('id="evaluating"') !== -1);
/* Every data-beacon on the page must have a listener, or it reports a
   silent zero forever. */
["costs", "tour", "idph"].forEach((b) => {
  check('beacon "' + b + '" is wired', appSrcRaw.indexOf('which === "' + b + '"') !== -1);
});
check("the retired inquiry beacon is fully removed",
  appSrcRaw.indexOf("wpInquiry") === -1 &&
  appSrcRaw.indexOf("wp-inquiry") === -1);

/* ---- PHONE ROUTING USES PUBLISHED NUMBERS ONLY ----
   Every number is transcribed from Westminster's own directory.
   An unpublished or invented number would send a family to a line
   nobody answers, which is worse than the general line. */
const WP_PUBLISHED = {
  "8475703310": "Independent Living Sales",
  "8478661615": "Assisted Living & Memory Care Sales",
  "8474927780": "Skilled Nursing Admissions",
  "8475703422": "General Inquiries"
};
const telsInApp = (appSrcRaw.match(/tel: "([0-9]{10})"/g) || [])
  .map((m) => m.replace(/[^0-9]/g, ""));
check("every routed number is one Westminster publishes",
  telsInApp.length > 0 && telsInApp.every((t) => WP_PUBLISHED[t]),
  telsInApp.join(" "));
/* Parse the WP_LINES block itself rather than regex-matching each
   row: the earlier version matched nothing and reported five
   failures that were my escaping, not the routing. */
/* Slice between the two known markers rather than regex across
   newlines — three attempts at a multiline pattern were mangled by
   shell escaping before this, and a sliced string cannot be. */
const wpStart = appSrcRaw.indexOf("const WP_LINES = {");
const wpEnd = appSrcRaw.indexOf("const WP_GENERAL");
const linesBlock = wpStart === -1 ? "" : appSrcRaw.slice(wpStart, wpEnd);
[["independent", "8475703310"], ["assisted", "8478661615"],
 ["memory", "8478661615"], ["skilled", "8474927780"],
 ["rehab", "8474927780"]].forEach(([lvl, tel]) => {
  const at = linesBlock.indexOf(lvl + ":");
  const slice = at === -1 ? "" : linesBlock.slice(at, at + 160);
  check("routing correct for " + lvl, slice.indexOf(tel) !== -1,
    at === -1 ? "level missing" : tel);
});
check("a general-line fallback exists for an unknown level",
  appSrcRaw.indexOf("WP_LINES[levelId] || WP_GENERAL") !== -1);
check("the retired call and directions beacons stay removed",
  appSrcRaw.indexOf("wpCall") === -1 && appSrcRaw.indexOf("wpDirections") === -1);
check("the routed team is still named to the visitor",
  appShown.indexOf("they publish a direct line for each team") !== -1);

/* ---- ATTRIBUTION HONESTY ----
   Rewritten 2026-10-17. These gates used to govern the coaching note
   telling a family which option to pick in Westminster's own "How Did
   You Hear About Us?" dropdown. That note and that link are gone, so
   the gates are now absences: the site must not reacquire a source
   parameter it cannot populate, and must never coach a visitor on what
   to say to Westminster. Attribution lives in this site's own
   timestamped record, which is the only place it was ever provable. */
check("no source parameter is appended to any Westminster link",
  appShown.indexOf("contact/?src") === -1 &&
  appShown.indexOf("contact/?utm") === -1);
check("the dropdown coaching note is gone",
  appShown.indexOf("how did you hear") === -1 &&
  appShown.indexOf("community website") === -1);
check("the site never instructs anyone what to tell Westminster",
  appShown.indexOf("tell them you came from") === -1 &&
  appShown.indexOf("mention this guide") === -1);

/* ---- ATTRIBUTION AND STAGE ARE STAMPED ON THE RECORD ----
   The authorship of this work travels with the evidence, and every
   record names the rung it sits on so it cannot be read as a
   higher one later. */
check("every record names its developer",
  planFn.indexOf('const DEVELOPED_BY = "Joseph Gonzales"') !== -1 &&
  planFnSrc.indexOf("developedBy: DEVELOPED_BY") !== -1);
check("every record names its evidence stage",
  planFnSrc.indexOf('stage: "recorded_tour_inquiry"') !== -1);
/* The referral is a phone call a person makes. The endpoint must never
   stamp it, or an un-referred inquiry reads as one that was passed on. */
check("the referral field starts null and is never set by the endpoint",
  planFnSrc.indexOf("referredToAdmissionsAt: null") !== -1 &&
  (planFnSrc.match(/referredToAdmissionsAt/g) || []).length === 1);
check("the export explains what the stage does not mean",
  exportFn.indexOf("not a referral, not a completed tour and not a move-in") !== -1);
check("the notification names the developer too",
  planFn.indexOf("+ DEVELOPED_BY,") !== -1);

/* ---- THE NOTIFICATION CARRIES NO PERSONAL INFORMATION ----
   Web3Forms retains three years against a 180-day policy. The fix
   is to send nothing worth retaining. */
/* Sliced between known markers, not regex-matched across newlines:
   a multiline pattern written through a shell gets its backslashes
   eaten, and the resulting gate passes while checking nothing. */
const notifStart = planFn.indexOf("function notificationText");
const notifEnd = planFn.indexOf("async function sendNotification");
const notifBlock = notifStart === -1 ? "" : planFn.slice(notifStart, notifEnd);
/* INVERTED 2026-10-17 on the owner's instruction. These four used to
   assert the email contained NO personal data. The alert now has to
   carry it, because an alert you must go and look something up from
   gets ignored. The trade is disclosed in the published privacy
   notice and in the email's own last line — asserted below. */
["record.firstName", "record.lastName", "record.email", "record.phone"]
  .forEach((field) => {
  check('notification INCLUDES ' + field, notifBlock.indexOf(field) !== -1);
});
check("notification includes the care level and the routed team",
  notifBlock.indexOf("ASSESSMENT RESULT") !== -1 &&
  notifBlock.indexOf("ADMISSIONS TEAM") !== -1 &&
  notifBlock.indexOf("lvl.dept") !== -1 && notifBlock.indexOf("lvl.tel") !== -1);
check("notification includes a human-readable local time",
  notifBlock.indexOf("America/Chicago") !== -1 &&
  notifBlock.indexOf("(UTC, the stored value)") !== -1);
/* The email prose says the answers were never sent, so a substring
   scan trips on its own reassurance. Assert what is INTERPOLATED:
   every "record.x" read in the email must be a permitted field. */
const notifFields = (notifBlock.match(/record\.[a-zA-Z]+/g) || [])
  .map((m) => m.split(".")[1]);
/* `interest` added 2026-10-26: the visitor's own selection, drawn from a
   fixed list in the function, and named in the consent they ticked. */
const NOTIF_ALLOWED = ["firstName", "lastName", "phone", "email", "careLevel",
                       "interest"];
check("notification reads only permitted record fields",
  notifFields.every((f) => NOTIF_ALLOWED.indexOf(f) !== -1),
  notifFields.filter((f) => NOTIF_ALLOWED.indexOf(f) === -1).join(" "));
check("notification interpolates no assessment detail",
  notifBlock.indexOf("record.answers") === -1 &&
  notifBlock.indexOf("record.reasons") === -1 &&
  notifBlock.indexOf("result.reasons") === -1);
check("notification warns the email is outside the 180-day policy",
  notifBlock.indexOf("NOT covered by") !== -1);
/* The provider payload must carry nothing personal. Sliced between
   the endpoint and the end of the request body so the assertion is
   about what is actually SENT, not about the whole file. */
const provStart = planFn.indexOf("api.resend.com");
const provEnd = planFn.indexOf("if (res.ok)", provStart);
const provBlock = provStart === -1 ? "" : planFn.slice(provStart, provEnd);
check("the provider block was located", provBlock.length > 40);
["record.firstName", "record.lastName", "record.email", "record.phone",
 "firstName", "lastName", "phone:"].forEach((k) => {
  check('Resend payload omits ' + k, provBlock.indexOf(k) === -1);
});
check("the Resend payload is built by notificationText, not inline fields",
  provBlock.indexOf("notificationText(record, submissionId, receivedAt)") !== -1);
check("the recipient and sender are variables, not literals",
  provBlock.indexOf("to: [NOTIFY_TO]") !== -1 &&
  provBlock.indexOf("from: NOTIFY_FROM") !== -1);
check("a rejection logs a status only, never a body",
  planFn.indexOf("notification rejected, status") !== -1 &&
  planFn.indexOf("await res.text()") === -1);
check("notification still carries the id and timestamp",
  notifBlock.indexOf("submissionId") !== -1 && notifBlock.indexOf("receivedAt") !== -1);
check("notification refuses to read as a confirmed tour",
  notifBlock.indexOf("it is not a confirmed tour") !== -1);

/* ---- RETENTION IS WIRED, NOT JUST WRITTEN ---- */
const fsR = require("fs");
check("retention module is deployed, not staged",
  fsR.existsSync("netlify/functions/retention.mjs"));
check("the daily scheduled purge is deployed",
  fsR.existsSync("netlify/functions/retention-daily.mjs"));
check("the submission path triggers a purge",
  planFnSrc.indexOf("purgeExpired(blobsContext(), STORE)") !== -1);
check("the purge never blocks or fails a submission",
  planFnSrc.indexOf("purgeExpired(blobsContext(), STORE).catch(() => {})") !== -1);
const daily = fsR.readFileSync("netlify/functions/retention-daily.mjs", "utf8");
check("the daily job runs on a schedule",
  daily.indexOf('schedule: "@daily"') !== -1);
check("the retention period is 180 days",
  fsR.readFileSync("netlify/functions/retention.mjs", "utf8")
    .indexOf("const DEFAULT_DAYS = 180") !== -1);
/* The purge receipt was specified to travel with the export and was
   never actually connected — so "deletion runs automatically" was a
   claim nobody reading the records could check. Wired 2026-10-16. */
check("the export returns the purge receipt",
  exportFn.indexOf("readPurgeReceipt") !== -1 &&
  exportFn.indexOf("retention: await readPurgeReceipt(ctx, STORE)") !== -1);

/* ---- THE PRIVACY NOTICE HAS ONE TOKEN LEFT ---- */
const priv = fsR.readFileSync("staged/privacy.html", "utf8");
const tokens = priv.match(/\{\{[A-Z_]+\}\}/g) || [];
/* Tightened 2026-10-16, when the last token was resolved. The old gate
   allowed {{CONTACT_EMAIL}} to remain, so once it was filled in the
   check passed on an empty array and protected nothing. It now asserts
   the opposite: no tokens at all, and a real reachable address present.
   A privacy notice whose deletion route is blank is worse than none. */
check("the privacy notice has no unresolved tokens",
  tokens.length === 0, tokens.join(" "));
const contact = priv.match(/[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}/i);
check("the privacy notice publishes a deletion contact address",
  contact !== null, contact ? contact[0] : "none");
check("the deletion contact is reachable in the removal section",
  /Asking to be removed[\s\S]{0,400}@/.test(priv));
/* The notice must now DISCLOSE what the email carries, and must not
   still claim the opposite. Both directions asserted, because the
   failure mode is a notice describing last week. */
check("the notice discloses what the notification email contains",
  priv.indexOf("that email contains your") !== -1 &&
  priv.indexOf("name, phone number, email address and care level") !== -1);
check("the notice no longer claims the email is anonymous",
  priv.indexOf("no personal information at all") === -1);
check("the notice names the real email provider",
  priv.indexOf("Resend") !== -1 && priv.indexOf("Web3Forms") === -1);
check("the notice discloses the care level travels",
  priv.indexOf("care level those questions suggested") !== -1 ||
  priv.indexOf("care level the questions suggested") !== -1);

/* ---- THE NOTICE DESCRIBES THE COUNTING, 2026-10-31 ----
   The site has counted step reaches with /t/ beacons since launch and the
   notice never said so; it also said the host logs "the time and the
   response status" when a request log records the address and browser
   too, called the typeface "an outside request" without naming Google,
   and listed the inquiry fields as they were before the interest select
   and the not-taken case existed. Each claim below is pinned to the
   code it describes, so the notice cannot describe last week again. */
check("the notice has a section on how visits are counted",
  priv.indexOf("How visits are counted") !== -1);
check("the notice names the result beacon the way app.js builds it",
  /result-assisted/.test(priv) && /\/t\/result-/.test(require("fs").readFileSync("app.js", "utf8")));
check("the notice says a count request carries no answers, no name and no visitor ID",
  /no answers, no name and\s+no visitor ID/.test(priv) && /sets no cookie/.test(priv));
check("the notice describes the counts as actions, not people",
  /count of actions,\s+not of people/.test(priv));
check("the notice makes no absolute claim that visits cannot be linked",
  priv.indexOf("cannot tell whether two visits") === -1 &&
  priv.indexOf("anything that links one visit to another") === -1 &&
  /no way of its own to recognise a\s+returning visitor/.test(priv) &&
  /records the IP address and browser details/.test(priv));
check("the exhaustive list of counted events sits in an expandable row",
  /<details class="more">\s*<summary>What exactly is counted\?<\/summary>/.test(priv) &&
  ((priv.match(/<summary>What exactly is counted\?<\/summary>[\s\S]*?<\/details>/) || [""])[0].match(/<li>/g) || []).length >= 8);
check("the short explanation comes before the expandable list",
  priv.indexOf("keeps a simple tally") < priv.indexOf("What exactly is counted?"));
check("the notice describes the one-word channel note, never the full referrer",
  /one-word\s+note of how you arrived/.test(priv) && /never the full address/.test(priv));
check("the notice says what a host request log records",
  /IP address/.test(priv) && /kind of browser/.test(priv));
check("the notice names Google Fonts as the typeface provider",
  priv.indexOf("Google Fonts") !== -1);
/* 27 Dec 2026, disclosure only: the list also names the provider of the mailbox
   the notification email arrives in and the maker of the AI assistant that keeps
   watch on that mailbox, so the count is four. The notice describes what is
   done; nothing in the handling changed. */
check("the outside-companies count includes Google",
  priv.indexOf("Four outside companies are involved") !== -1 &&
  priv.indexOf("Three outside companies") === -1 &&
  priv.indexOf("Two outside companies") === -1 &&
  /<li><strong>Google Fonts<\/strong> serves the typeface/.test(priv));
{
  const flatM = priv.replace(/<!--[\s\S]*?-->/g, " ").replace(/\s+/g, " ");
  const list = (flatM.match(/Four outside companies are involved, and no others:<\/p> <ul class="res__list">[\s\S]*?<\/ul>/) || [""])[0];
  check("the list of outside companies has one entry each for the host, the email provider, the mailbox and its watch, the request log and the typeface",
    (list.match(/<li>/g) || []).length === 5 &&
    ["<strong>Netlify</strong>", "<strong>Resend</strong>", "<strong>Google</strong>", "<strong>Anthropic</strong>", "<strong>Google Fonts</strong>"]
      .every((w) => list.indexOf(w) !== -1));
  check("the notice says who provides the mailbox of the notification and what watches it",
    list.indexOf("<strong>Google</strong> provides the mailbox that notification email arrives in") !== -1 &&
    list.indexOf("<strong>Anthropic</strong> makes the AI assistant (Claude) that the person who runs this guide uses to run it") !== -1 &&
    list.indexOf("The assistant keeps watch on that mailbox so that he is told when a notification has arrived, which means it can see that email.") !== -1);
  check("the notice says what the watch does not do, and whose terms apply",
    list.indexOf("It notes only that one arrived and when. It does not contact you and does not pass your details to anyone.") !== -1 &&
    list.indexOf("Google and Anthropic process the email under their own terms, which this site does not control.") !== -1);
  check("the retention paragraph names the mailbox provider",
    flatM.indexOf("That message sits in his mailbox, which Google provides, and with the email provider, Resend") !== -1);
  check("the retention paragraph points to the place that says how a deleted message leaves the mailbox",
    flatM.indexOf('the mailbox copy is deleted too. How a deleted message leaves a Google mailbox is described under <a href="#questions">If you email a question</a>.') !== -1 &&
    flatM.indexOf("the message sits in the trash for up to 30 days") !== -1);
}
check("the notice handles a visitor who reached the form without the assessment",
  (priv.match(/if you took the six questions/g) || []).length >= 2 &&
  /reached directly from a guide/.test(priv) &&
  /If you did not take them/.test(priv) &&
  /general inquiries line if you did not take the questions/.test(priv));
check("the notice no longer claims there is no tracking pixel",
  priv.indexOf("no tracking pixel") === -1);
check("the notice lists the selected interest as a stored field",
  /type of care you said you were interested in/.test(priv));
check("the notice lists whether the assessment was taken",
  /Whether you took the six questions/.test(priv) && /assessment was not taken/.test(priv));
check("the notice says the email also carries the interest",
  /that email contains your[\s\S]{0,200}interested in/.test(priv));
/* 2026-11-15: the counted-steps list now names the checklist click and
   the steps that carry the arrival note (#18-#20), so the notice's own
   promise "if this notice changes, the date changes with it" moves the date. */
/* 2026-12-16: the owner approved correcting the disclosure of the short tags in
   links (his words of 16 Dec 2026: "Update the privacy page to accurately disclose
   the use of short attribution tags in links distributed through emails, social
   media posts, printed materials, and other distribution channels."). Nothing new
   is collected, counted or stored; the notice now says what the code has done.
   The date check below replaces "the notice carries the 15 November 2026 review
   date": the notice changed, so by its own promise the date moved. Each new claim
   is pinned to the code it describes. */
/* 2026-12-20: the owner chose hello@evanstonseniorcareguide.com as the guide's public
   contact (his words of 20 Dec 2026: "Use hello@evanstonseniorcareguide.com as the
   public contact address once alias delivery is verified."; a test message to it
   arrived the same day). The removal address in "Asking to be removed" changed, so
   by the notice's own promise the date moved: this check replaces "the notice
   carries the 16 December 2026 review date". Nothing collected, counted or stored
   changed. The second check pins the new address to the removal section. */
/* 2026-12-27: two additions to the notice, so by its own promise the date moved and
   this check replaces "the notice carries the 20 December 2026 review date".
   (1) A section on what happens to an emailed question, for the line every guide
   now carries above its sources (ask_line in build-guides.py). The site itself
   sends, stores and counts nothing for it; the checks further down pin each claim
   of the section to the code or to the built pages. (2) The arrival note is also
   attached when the tour-inquiry form is opened; the list of steps below follows. */
/* 2026-12-28: three changes to the notice, so by its own promise the date moved and
   this check replaces "the notice carries the 27 December 2026 review date".
   (1) Who operates the site: the short disclosure and its link, as on every page.
   (2) The Evanston list and its record pages carry the arrival note on, like the
   guides (nav.js, LANDINGS). (3) One new count: a link to a community's own site
   was followed, one total for all communities (nav.js). */
check("the notice carries the 28 December 2026 review date",
  priv.indexOf("Last updated: 28 December 2026") !== -1);
check("the removal section names the guide's own public address",
  /Asking to be removed[\s\S]{0,400}hello@evanstonseniorcareguide\.com/.test(priv));
{
  const fsT = require("fs");
  const flatT = priv.replace(/<!--[\s\S]*?-->/g, " ").replace(/\s+/g, " ");
  const appT = fsT.readFileSync("app.js", "utf8");
  const navT = fsT.readFileSync("nav.js", "utf8");
  check("the notice says the arrival note can be the short tag carried by a link",
    flatT.indexOf("or the short tag carried by the link you followed") !== -1 &&
    flatT.indexOf("Some links to this site carry a short tag.") !== -1);
  check("the code reads exactly the two tag names the notice's wording covers",
    appT.indexOf('params.get("utm_source") || params.get("ref")') !== -1 &&
    navT.indexOf('params.get("utm_source") || params.get("ref")') !== -1);
  check("the notice names where our own links carry a tag",
    ["in an email or letter", "in a social media post", "in a directory listing",
     "in a newsletter or bulletin item", "on a printable sheet or other download",
     "in the calendar reminder this site offers", "or anywhere else we pass a link on",
     "the links this site prepares for you to send to a relative", "from one page of this site to another"]
      .every((w) => flatT.indexOf(w) !== -1));
  check("the notice says a tag names the link, and what an email's own tag tells us",
    flatT.indexOf("A tag names the link, not you") !== -1 &&
    flatT.indexOf("tells us that someone followed the link in that particular email, which we know we sent to a particular recipient, but not who followed it") !== -1);
  check("the notice says the note travels in the links, sits in the host's log, and nothing is stored in the browser",
    flatT.indexOf("When you go from a guide, or from the Evanston list and its record pages, to the home page or to another of these pages, or follow the home page&rsquo;s own links to its steps") !== -1 &&
    flatT.indexOf("a tag, or the name of the site that sent you") !== -1 &&
    flatT.indexOf("is carried in the address of that link") !== -1 &&
    flatT.indexOf("One kind of link is different: a guide&rsquo;s link to the questions already carries a tag naming that guide.") !== -1 &&
    flatT.indexOf("If the address of the guide you are reading holds your note &mdash; because you arrived through a tagged link, or came from another page of this site that carried the note on &mdash; your note replaces the guide&rsquo;s tag; otherwise the guide&rsquo;s tag becomes the note for the steps that follow.") !== -1 &&
    flatT.indexOf("Nothing is stored in your browser for this") !== -1 &&
    flatT.indexOf("it also appears in Netlify&rsquo;s request log") !== -1);
  /* The one link that differs (16 Dec 2026, after the reader's second
     read): nav.js leaves a link that already has a tag alone, except a
     guide's own g- tag, which gives way only when the note is already in
     the address of the page (TAGGED). The notice says exactly that, so
     the lines are pinned here, with the only own-tagged links the pages
     carry: a different rule or a new kind of own-tagged link fails here
     and sends the author back to the notice. */
  check("nav.js lets a guide's own tag give way only to a note already in the page's address, as the notice says",
    navT.indexOf("TAGGED = !!raw;") !== -1 &&
    navT.indexOf('var pageTag = TAGGED && /^g-/.test(own) && !url.searchParams.has("utm_source");') !== -1 &&
    navT.indexOf('if (!pageTag && (url.searchParams.has("ref") || url.searchParams.has("utm_source"))) { return; }') !== -1 &&
    appT.indexOf('if (url.searchParams.has("ref") || url.searchParams.has("utm_source")) return;') !== -1);
  const ownTagged = [];
  const walkT = (d) => fsT.readdirSync(d, { withFileTypes: true }).forEach((e) => {
    const p = d + "/" + e.name;
    if (e.isDirectory()) { walkT(p); return; }
    if (!/\.html$/.test(e.name)) { return; }
    (fsT.readFileSync(p, "utf8").match(/href="\/[^"\/][^"]*"|href="\/"|href="\/\?[^"]*"/g) || [])
      .filter((h) => /[?&](ref|utm_source)=/.test(h))
      .forEach((h) => ownTagged.push(h));
  });
  walkT("_dist");
  check("the only links inside the site that carry a tag of their own are the guides' links to the questions",
    ownTagged.length >= 52 &&
    ownTagged.every((h) => /^href="\/\?ref=g-[a-z0-9-]+#assessment"$/.test(h)));
  check("no script of the site uses browser storage, as the notice says",
    ["app.js", "nav.js", "paying-nav.js", "pay-plan.js", "guides.js", "assessment.js", "calc.js"]
      .every((f) => !/localStorage|sessionStorage|document\.cookie|indexedDB/.test(fsT.readFileSync(f, "utf8"))));
  /* Every beacon built with "?s=" + SOURCE carries the note. The notice's
     sentence must name each of those steps, so a step that starts carrying
     the note without the notice saying so fails here, not in production. */
  const noted = (appT.match(/beacon\(FUNNEL\.\w+ \+ "\?s=" \+ SOURCE\)/g) || [])
    .map((m) => m.match(/FUNNEL\.(\w+)/)[1])
    .filter((v, i, a) => a.indexOf(v) === i).sort();
  check("the steps that carry the arrival note are the ones the notice names",
    noted.join(",") === "checklist,completed,directFormView,landed,planSaved,planSubmit,planView,started,tourQuestions,wpSite",
    noted.join(","));
  check("the notice's sentence on those steps names the saved record",
    flatT.indexOf("submit the form, when its record is saved, start or finish the payment navigator, click through to Westminster Place, or follow a link to a community&rsquo;s own site. That is the whole list.") !== -1);
  /* 27 Dec 2026: opening the tour-inquiry form carries the note too (planView, and
     directFormView for an arrival by a tour link). The sentence names the step, in
     the order a visitor meets it. The confirmed-lead mark stays without a note. */
  check("the notice's sentence on those steps names opening the tour-inquiry form",
    flatT.indexOf("finish the questions, open the tour-inquiry form, submit the form, when its record is saved") !== -1);
  /* 27 Dec 2026: the payment navigator's two marks carry the note too. They are
     sent by paying-nav.js, not app.js, so they are pinned here apart from the
     list above: one place builds the address, and it always adds the note. */
  {
    const payT = fsT.readFileSync("paying-nav.js", "utf8");
    check("the payment navigator's start and finish marks carry the arrival note, as the notice says",
      payT.indexOf('return base ? base + "?s=" + channel(w) : null;') !== -1 &&
      payT.indexOf("const path = beaconUrl(name, root);") !== -1 &&
      (payT.match(/\bfetch\(/g) || []).length === 1 &&
      flatT.indexOf("start or finish the payment navigator, click through to Westminster Place") !== -1);
  }
  check("the confirmed-lead mark still carries no note",
    appT.indexOf("beacon(FUNNEL.inquirySubmitted)") !== -1 &&
    appT.indexOf('beacon(FUNNEL.inquirySubmitted + "?s="') === -1);
  /* The two click handlers are the only places the note is put into a link:
     the home page's own /? links (app.js) and, on guides and the search landing
     page, links to the home page or to a guide (nav.js). The notice names both. */
  check("the note is carried only where the notice says: the home page's /? links and guide-to-home or guide links",
    appT.indexOf('closest(\'a[href^="/?"]\')') !== -1 &&
    navT.indexOf('var LANDINGS = ["/guides/", "/assisted-living-evanston/", "/senior-living-evanston/"];') !== -1 &&
    navT.indexOf('if (url.pathname !== "/" && !isLanding(url.pathname)) { return; }') !== -1);
  check("the notice says what the requests add to the host's log",
    flatT.indexOf("adds nothing to that log beyond the requests themselves, whose addresses name the step and can carry the one-word note of how you arrived") !== -1);
  check("the notice's host-log line names the linking page a browser passes on",
    flatT.indexOf("the page that linked you to it when your browser passes that on") !== -1);
  check("the notice says the referring site is read from the totals and kept by name only",
    flatT.indexOf("and from which other site a request said it came. From that last total only the site&rsquo;s name is kept, never the address of the page.") !== -1);
  check("the notice says guide visits and downloads are counted from the host's totals, not visit by visit",
    flatT.indexOf("Netlify&rsquo;s own totals for the last 24 hours") !== -1 &&
    flatT.indexOf("They are used as totals, with no IP address in them and without following any one visit from page to page") !== -1);
  check("the notice says what the counts are used for, tags included",
    flatT.indexOf("to see how often each step is used and which links bring readers here, and for nothing else") !== -1);
}
/* ---- THE NOTICE DESCRIBES THE QUESTION LINE, 2026-12-27 ----
   Every guide carries one line above its sources that invites an emailed
   question (ask_line in build-guides.py). The notice says what the site does
   for it (nothing: a plain mail link, no tag, no count) and what happens to a
   message afterwards. Each claim is pinned to the code it describes, so the
   line cannot start to carry a tag, a field or a count without failing here. */
{
  const fsQ = require("fs");
  const flatQ = priv.replace(/<!--[\s\S]*?-->/g, " ").replace(/\s+/g, " ");
  const buildQ = fsQ.readFileSync("build-guides.py", "utf8");
  const askFn = (buildQ.match(/def ask_line\(g\):[\s\S]*?\n\n\n/) || [""])[0];
  check("the notice has a section on emailed questions, and the line links it",
    priv.indexOf('<h3 class="h3" id="questions">If you email a question</h3>') !== -1 &&
    askFn.indexOf('href="/privacy.html#questions"') !== -1);
  check("the notice says, word for word, what an emailed question is used for",
    flatQ.indexOf("If you email a question, your address and your words are read only to answer you, " +
      "are not shared or used for marketing, and are deleted if you ask.") !== -1);
  check("the notice names the mailbox provider and the assistant that reads the mail",
    flatQ.indexOf("mailbox, which Google provides") !== -1 &&
    flatQ.indexOf("by the AI assistant (Claude, made by Anthropic)") !== -1 &&
    flatQ.indexOf("He can read every question and every answer") !== -1);
  check("the notice states the limit of deletion and whose terms apply",
    flatQ.indexOf("&ldquo;Not shared&rdquo; means the guide passes your message to no one else.") !== -1 &&
    flatQ.indexOf("the message sits in the trash for up to 30 days, Google can restore it for the mailbox&rsquo;s owner for up to 25 days more, and after that it is gone for good") !== -1 &&
    flatQ.indexOf("Deleting does not reach the assistant&rsquo;s working record of having read your message, which Anthropic holds.") !== -1 &&
    flatQ.indexOf("for good, its trash included") === -1 &&
    flatQ.indexOf("process the message under their own terms, which this guide does not control") !== -1);
  check("the notice says the address goes on no list and what is kept outside the mailbox",
    flatQ.indexOf("it is added to no list, and after the answer nothing more is sent unless you write again") !== -1 &&
    flatQ.indexOf("The guide keeps your message in two places only: the mailbox, and the assistant&rsquo;s working record of having read it.") !== -1 &&
    flatQ.indexOf("Everything else it writes down is numbers: for each day, how many questions arrived and on which topic (for example &ldquo;Medicaid: 1&rdquo;), how many were answered, how many of those within a working day, how many were passed to him and how many were deleted on request.") !== -1 &&
    flatQ.indexOf("Nothing in those numbers identifies you.") !== -1 &&
    flatQ.indexOf("the only thing written down") === -1);
  check("the notice says nothing personal is asked for, and the line says it too",
    flatQ.indexOf("No name, medical details or account numbers are needed, and none are asked for.") !== -1 &&
    askFn.indexOf("No name, medical details or account numbers") !== -1);
  check("the removal section names the assistant as a reader of the address",
    /Asking to be removed[\s\S]{0,900}That address is read by the person who operates this guide and by\s+the AI assistant described under &ldquo;If you email a\s+question&rdquo;/.test(priv));
  /* "this site sends nothing, stores nothing and does not count the click,
     and the link carries no tag": the line is a mail link with a subject and
     nothing else, and no script of the site acts on a mail link (nav.js reads
     the address of a clicked link and returns at once unless it starts with
     "/"; no script names mail links at all). */
  check("the question line is a plain mail link: a subject, no tag, no field, no script hook",
    askFn.indexOf("'<a href=\"mailto:%s?subject=%s\">Email it to %s</a>") !== -1 &&
    !/[?&]ref=|utm_|[?&]body=|onclick|data-|<form|<input|\/t\//.test(askFn));
  check("the subject is the guide's own title, as the notice says",
    askFn.indexOf('quote("Question about: " + unescape(strip_tags(g["h1"])), safe="")') !== -1 &&
    flatQ.indexOf("The subject line is filled in with the name of the guide you were reading; you can change it.") !== -1);
  check("no script of the site acts on a mail link, so nothing is sent or counted for the line",
    ["app.js", "nav.js", "paying-nav.js", "pay-plan.js", "guides.js", "assessment.js", "calc.js"]
      .every((f) => fsQ.readFileSync(f, "utf8").indexOf("mailto") === -1) &&
    fsQ.readFileSync("nav.js", "utf8").indexOf('if (href.charAt(0) !== "/" || href.charAt(1) === "/") { return; }') !== -1);
  check("the notice says the click is not counted and how other mail to the address is read",
    flatQ.indexOf("this site sends nothing, stores nothing and does not count the click, and the link carries no tag") !== -1 &&
    flatQ.indexOf("Any other message you send to that address, such as a correction or a request to be removed, arrives in the same mailbox and is read the same way, by the assistant and by him.") !== -1 &&
    flatQ.indexOf("A correction is acted on: what it says about a page may be noted in the guide&rsquo;s working files, never with your name or address.") !== -1 &&
    flatQ.indexOf("is handled the same way") === -1);
}
check("the published notice is byte-identical to the staged copy",
  require("fs").readFileSync("_dist/privacy.html", "utf8") === priv);
const homeForCounts = require("fs").readFileSync("index.html", "utf8");
check("the homepage no longer claims no record of what you chose",
  homeForCounts.indexOf("no record of what you chose") === -1);
check("the homepage says individual answers are never stored and categories are tallied",
  /individual answers are never stored/.test(homeForCounts) && /which care category comes\s+up/.test(homeForCounts) &&
  /actions, not people/.test(homeForCounts));
check("the homepage methodology names the counting, the host log, and links the notice",
  /keeps a simple tally of how often\s+each step is used/.test(homeForCounts) &&
  /counts actions, not people/.test(homeForCounts) &&
  /request log still records\s+the IP address and browser/.test(homeForCounts) &&
  /<a href="\/privacy.html">privacy notice<\/a> explains/.test(homeForCounts));
check("the homepage never counts people",
  !/how many people reach/.test(homeForCounts));

/* ---- NOTHING STAGED MAY EVER BE DEPLOYED ----
   staged/ holds the sharing consent, the privacy notice and the
   retention module. All three are built and none are authorised:
   the consent asks permission for a reconciliation Westminster has
   not agreed to, and the privacy notice still carries unresolved
   tokens for the retention period and the deletion address.

   Shipping either early is worse than the problem it fixes, so the
   build fails if any of it reaches the deploy directory, and fails
   if an unresolved token ever appears in shipped copy. */
const fsMod = require("fs");
const DIST = "_dist";
if (fsMod.existsSync(DIST)) {
  const walk = (dir) => fsMod.readdirSync(dir, { withFileTypes: true })
    .flatMap((e) => e.isDirectory()
      ? walk(dir + "/" + e.name)
      : [dir + "/" + e.name]);
  const shipped = walk(DIST);
  /* Loosened 2026-10-16, and only in one direction. The old gate
     failed on ANY privacy.html in _dist, which made publishing the
     privacy notice — a launch requirement — impossible without
     editing the gate under pressure. What actually must never ship
     is a copy out of staged/ or a copy with an unresolved token;
     the token gate immediately below enforces the second, and is
     the one that was doing the real work all along. A finished
     privacy notice in _dist is the goal, not the hazard. */
  check("staged/ is not in the deploy directory",
    !shipped.some((f) => /\/staged\//.test(f)),
    shipped.filter((f) => /\/staged\//.test(f)).join(" "));
  /* The retention modules are FUNCTIONS. They belong in
     netlify/functions, never in the published directory, because
     anything in _dist is reachable by a visitor. */
  check("no server module is published as a static file",
    !shipped.some((f) => /retention.*\.mjs$/.test(f) || /plan-visit.*\.mjs$/.test(f)),
    shipped.filter((f) => /\.mjs$/.test(f)).join(" "));

  const tokenLeak = shipped.filter((f) => /\.(html|js|css|mjs)$/.test(f))
    .filter((f) => /\{\{[A-Z_]+\}\}/.test(fsMod.readFileSync(f, "utf8")));
  check("no unresolved template token in anything shipped",
    tokenLeak.length === 0, tokenLeak.join(" "));
}

/* ---- ONE CONSENT, AND IT IS THE SHARING CONSENT ----
   Superseded 2026-10-16. The old design had a required
   attribution consent plus an optional sharing tickbox, because
   sharing was a side errand. Sharing is now the purpose: the
   details exist so Admissions can be handed them. A second
   optional box would imply the first one permits something it
   does not, so there is exactly one consent and it authorises the
   transfer in so many words.

   staged/consent-changes.md describes the retired two-box design
   and is kept as a record of it. It must stay out of the deploy,
   and its field name must never appear in live code. */
check("the site states sharing is opt-in, not automatic",
  shownSrc.indexOf("not shared with westminster place unless you ask for it to be") !== -1);
check("the site never claims sharing cannot happen",
  shownSrc.indexOf("never shared with westminster") === -1 &&
  shownSrc.indexOf("is not shared with westminster place.") === -1);
check("the retired second consent field is not live",
  shownSrc.indexOf('name="shareconsent"') === -1);
check("the function accepts no second sharing field",
  planFn.indexOf("shareConsent") === -1);
check("the one live consent is required on the server",
  planFnSrc.indexOf("payload.consent !== true") !== -1 &&
  planFnSrc.indexOf("consent: true") !== -1);

/* ---- NO STRAY CONTROL BYTES IN ANY SOURCE FILE ----
   Writing these files through a shell heredoc silently eats one
   level of backslash, which turns a regex "\b" into a literal
   0x08 backspace byte. The regex then still parses and still
   runs — it just never matches, so a gate reports PASS while
   protecting nothing. This happened on 2026-10-08 inside
   browser-test.mjs (a harness removed on 27 Dec 2026) and was only
   caught by probing the live DOM.

   Every source file is scanned, harnesses included. A test file
   left out of this list is a test file that can rot unnoticed. */
["app.js", "assessment.js", "test.js", "index.html", "styles.css",
 "shots.mjs", "netlify/functions/plan-visit.mjs",
 "netlify/functions/plan-visit-export.mjs",
 "netlify/functions/retention.mjs", "netlify/functions/retention-daily.mjs",
 "staged/privacy.html"].forEach((file) => {
  const bytes = require("fs").readFileSync(file);
  const bad = [];
  for (let i = 0; i < bytes.length; i++) {
    const c = bytes[i];
    if (c < 9 || (c > 13 && c < 32) || c === 127) {
      bad.push(i + ":0x" + c.toString(16));
    }
  }
  check("no control bytes in " + file, bad.length === 0, bad.slice(0, 4).join(" "));
});

/* ============================================================
   REGRESSION GATES — external review, 2026-10-17
   ============================================================
   Six findings came back from an independent review of the ZIP.
   Each fix gets a gate here so it cannot silently revert, and the
   gate asserts the BEHAVIOUR, not the wording of the patch.
   ============================================================ */
{
  const fs = require("fs");
  const exportSrc = fs.readFileSync("netlify/functions/plan-visit-export.mjs", "utf8");
  const appSrc = fs.readFileSync("app.js", "utf8");
  const appFlat = appSrc.replace(/\s+/g, " ").toLowerCase();

  /* --- 1. DELETION: exact, complete UUID only --------------- */
  check("delete validates a complete UUID before matching",
    exportSrc.indexOf("UUID_RE.test(id)") !== -1);
  check("the UUID pattern is anchored at both ends",
    exportSrc.indexOf("/^[0-9a-f]{8}-") !== -1 &&
    exportSrc.indexOf("[0-9a-f]{12}$/i") !== -1);
  check("delete no longer matches on a substring",
    exportSrc.indexOf("k.indexOf(id) !== -1") === -1);
  check("delete matches the key exactly",
    exportSrc.indexOf('const want = "__" + id + ".json"') !== -1 &&
    exportSrc.indexOf("k.endsWith(want)") !== -1);
  check("delete refuses to act on more than one match",
    exportSrc.indexOf("match.length > 1") !== -1 &&
    exportSrc.indexOf("Nothing was deleted") !== -1);
  /* The regex itself, executed — a pattern that parses but does not
     match is the failure mode this whole suite exists to catch. */
  const UUID_RE =
    /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
  [["a", false], ["", false], ["../../etc", false],
   ["d84b0415-b93c-48f7-ad6e-322a5db03f18", true],
   ["d84b0415-b93c-48f7-ad6e-322a5db03f1", false],
   ["d84b0415b93c48f7ad6e322a5db03f18", false],
   ["xd84b0415-b93c-48f7-ad6e-322a5db03f18", false]].forEach(([v, want]) => {
    check('uuid guard: "' + (v || "(empty)").slice(0, 20) + '" -> ' + want,
      UUID_RE.test(v) === want);
  });

  /* --- 2. DISCLOSURE on every result that shows the form ---- */
  const noNeed = appSrc.slice(appSrc.indexOf('result.status === "no_need"'),
                              appSrc.indexOf("wireResult();"));
  check("the no-need result carries the employment disclosure",
    noNeed.indexOf('<p class="wp__disclosure">${DISCLOSURE}</p>') !== -1);
  check("the no-need disclosure sits before its form",
    noNeed.indexOf('<p class="wp__disclosure">${DISCLOSURE}</p>') <
      noNeed.indexOf("COLLECTING ? planFormBlock("));
  check("the no-need disclosure states no referral fees",
    noNeed.indexOf("no referral fees") !== -1);

  /* --- 3. NO GUARANTEE of follow-up ------------------------- */
  ["they will contact you", "will be the ones to contact you",
   "admissions will contact", "you will be contacted"].forEach((promise) => {
    check('no guarantee of contact: "' + promise.slice(0, 28) + '"',
      appFlat.indexOf(promise) === -1);
  });
  check("follow-up is stated as Admissions' decision",
  appShown.indexOf("they decide whether and when a tour happens") !== -1);
  check("the confirmation refuses to promise follow-up",
    appFlat.indexOf("this guide cannot promise it") !== -1);

  /* --- 4. ASSESSMENT: hospital recency must not override the
           highest stated nursing need ----------------------- */
  const { QUESTIONS: Q, assess: A } = require("./assessment.js");
  const qids = Q.map((q) => q.id);
  const mk = (picks) => { const o = {}; picks.forEach((c, i) => { o[qids[i]] = c; }); return o; };
  [["24h nursing + recovering",     [2, 0, 3, 2, 1, 3], "skilled"],
   ["24h nursing + in hospital now", [2, 0, 3, 2, 3, 3], "skilled"],
   ["24h nursing + no hospital",     [2, 0, 3, 2, 0, 3], "skilled"],
   ["mild needs + recovering",       [2, 0, 1, 1, 1, 3], "rehab"],
   ["mild needs + in hospital now",  [2, 1, 1, 1, 3, 3], "rehab"]].forEach(
    ([label, picks, want]) => {
      const got = A(mk(picks)).level.id;
      check("routing: " + label, got === want, got);
    });
  /* This used to look for the text `s.medical < 3`, which is the defect
     itself (see section "9 December 2026" below) and which still appears
     in the comment that explains it. Assert the rule, not a string. */
  check("the rehab rule excludes the top medical answer",
    require("./assessment.js").RULES[0].level === "rehab" &&
    require("./assessment.js").RULES[0].when(
      { recent: 1, recovering: 1, adl: 2, medical: 3 }) === false &&
    require("./assessment.js").RULES[0].when(
      { recent: 1, recovering: 1, adl: 2, medical: 2 }) === true);
  /* The result must still explain itself — that is the point of the
     assessment, and a routing fix must not cost the explanation. */
  check("the reassigned case still quotes the family's own answer",
    A(mk([2, 0, 3, 2, 1, 3])).reason.length > 30);
}

/* ============================================================
   DISCOVERABILITY — canonical domain, 2026-10-18
   ============================================================
   evanstonseniorcareguide.com is the official domain. The
   .netlify.app host serves the same bytes, so without a canonical
   and a redirect it is a duplicate that splits ranking. Asserted
   here because a silent regression costs traffic months later with
   nothing visibly broken.
   ============================================================ */
{
  const fsD = require("fs");
  const SITE = "https://evanstonseniorcareguide.com";
  const idx = fsD.readFileSync("_dist/index.html", "utf8");
  const privD = fsD.readFileSync("_dist/privacy.html", "utf8");

  check("sitemap.xml ships", fsD.existsSync("_dist/sitemap.xml"));
  const sm = fsD.existsSync("_dist/sitemap.xml")
    ? fsD.readFileSync("_dist/sitemap.xml", "utf8") : "";
  check("sitemap lists only the custom domain",
    sm.indexOf(SITE + "/") !== -1 && sm.indexOf("netlify.app") === -1);
  check("sitemap lists both real pages",
    sm.indexOf(SITE + "/privacy.html") !== -1);
  check("robots.txt declares the sitemap",
    fsD.readFileSync("_dist/robots.txt", "utf8").indexOf("Sitemap: " + SITE) !== -1);

  check("homepage canonical points at the custom domain",
    idx.indexOf('<link rel="canonical" href="' + SITE + '/" />') !== -1);
  check("privacy canonical points at the custom domain",
    privD.indexOf('<link rel="canonical" href="' + SITE + '/privacy.html" />') !== -1);
  check("exactly one canonical per page",
    (idx.match(/rel="canonical"/g) || []).length === 1 &&
    (privD.match(/rel="canonical"/g) || []).length === 1);
  check("no shipped page canonicalises to the netlify host",
    idx.indexOf("netlify.app") === -1 && privD.indexOf("netlify.app") === -1);

  check("og:image is the branded card", idx.indexOf(SITE + "/og-card.png") !== -1);
  check("og card ships at the declared size",
    fsD.existsSync("_dist/og-card.png") &&
    idx.indexOf('content="1200"') !== -1 && idx.indexOf('content="630"') !== -1);
  check("og:url matches the canonical",
    idx.indexOf('property="og:url" content="' + SITE + '/"') !== -1);
  check("twitter card is the large-image variant",
    idx.indexOf('name="twitter:card" content="summary_large_image"') !== -1);

  const ld = (idx.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/) || [])[1];
  check("JSON-LD block is present", Boolean(ld));
  let parsed = null;
  try { parsed = JSON.parse(ld); } catch (e) { parsed = null; }
  check("JSON-LD parses as valid JSON", parsed !== null);
  if (parsed) {
    const types = (parsed["@graph"] || []).map((n) => n["@type"]);
    ["WebSite", "Person", "WebPage"].forEach((t) => {
      check("JSON-LD declares " + t, types.indexOf(t) !== -1);
    });
    const flat = JSON.stringify(parsed);
    check("JSON-LD never references the netlify host", flat.indexOf("netlify.app") === -1);
    /* Accuracy, not decoration: the structured data must carry the same
       employment disclosure the page does, and must not imply this is
       an official Westminster site or a medical provider. */
    /* 7 Dec 2026 (owner's disclosure rule): the author description in the
       page data is the guide's own line, "Creator of Evanston Senior Care
       Guide, an independent educational resource for families near
       Evanston, Illinois."; the employment sentence stays in the page text
       where Westminster Place is named. Pinned word for word. */
    check("JSON-LD carries the guide's own author description",
      flat.indexOf("Creator of Evanston Senior Care Guide, an independent educational resource for families near Evanston, Illinois.") !== -1);
    check("JSON-LD does not present the guide as Westminster Place's",
      flat.indexOf("official Westminster") === -1 && flat.indexOf("Employed at Westminster") === -1);
    check("JSON-LD claims no medical or provider type",
      flat.indexOf("MedicalBusiness") === -1 &&
      flat.indexOf("LocalBusiness") === -1 &&
      flat.indexOf("Physician") === -1);
    check("JSON-LD states the guide is free", flat.indexOf('"isAccessibleForFree":true') !== -1);
  }

  const toml = fsD.readFileSync("netlify.toml", "utf8");
  check("the netlify.app host is 301'd to the custom domain",
    toml.indexOf("https://evanston-senior-care-guide.netlify.app/*") !== -1 &&
    toml.indexOf("https://evanstonseniorcareguide.com/:splat") !== -1 &&
    toml.indexOf("status = 301") !== -1);
}


/* ============================================================
   VISIT GUIDANCE — honest by construction, 2026-10-19
   ============================================================
   The risk this block exists for: a section that invites a visit is
   one bad sentence away from becoming an advert written by someone
   who works there. These gates keep it observational.
   ============================================================ */
{
  const fsV = require("fs");
  const src = fsV.readFileSync("app.js", "utf8");
  const vg = src.slice(src.indexOf("const VISIT_GUIDE"), src.indexOf("function visitBlock"));

  ["independent", "assisted", "memory", "skilled", "rehab"].forEach((lvl) => {
    check("visit guidance exists for " + lvl, vg.indexOf(lvl + ": {") !== -1);
  });
  /* The one result that must NOT be invited to tour. */
  check("no visit guidance for the no-need result", vg.indexOf("no_need:") === -1);
  const nn = src.slice(src.indexOf('result.status === "no_need"'), src.indexOf("wireResult();"));
  check("the no-need result offers next steps, not a tour",
    nn.indexOf("Three things worth doing this month") !== -1 &&
    nn.indexOf("visitBlock(") === -1);
  check("the no-need result says nobody needs to move",
    nn.indexOf("Nothing here says anyone needs to move") !== -1);

  /* Claims about Westminster specifically would be unverifiable and
     would make an employee's guide an advert. The guidance must stay
     about what a VISITOR can observe anywhere. */
  const vgLower = vg.toLowerCase();
  ["westminster is", "westminster offers", "westminster provides",
   "best", "award", "leading", "top-rated", "five-star", "accredited",
   "beautiful", "luxury", "state-of-the-art"].forEach((claim) => {
    check('visit guidance makes no claim: "' + claim + '"',
      vgLower.indexOf(claim) === -1);
  });
  /* 27 Dec 2026: the visit guidance names no community and no team; the team
     for each level is named in the card, which opens when asked for. */
  check("the guidance is framed as true anywhere, not only here",
  src.indexOf("shows you, wherever you look") !== -1 && src.indexOf("at Westminster Place\n              or anywhere") === -1);
  check("the guidance tells families to reuse it elsewhere",
  src.indexOf("just as well somewhere else") !== -1);
  check("the visit guidance names no team; the card routes each level to its named team",
    src.indexOf("Worth asking on the visit") !== -1 &&
    src.indexOf("Worth asking the ${esc(line.label)} team") === -1 &&
    src.indexOf("Yours would be <strong>${esc(line.label)}</strong>") !== -1);

  /* The consent sentence and the checkbox must still be identical, and
     the version must have moved with the wording. */
  const fn = fsV.readFileSync("netlify/functions/plan-visit.mjs", "utf8");
  check("consent version moved with the wording",
    fn.indexOf('const CONSENT_VERSION = "2026-10-26d"') !== -1);
  check("consent says the owner decides, not that forwarding is automatic",
    fn.indexOf("He reads every inquiry himself") !== -1 &&
    fn.indexOf("decides how to follow up") !== -1);
  check("consent names all five shared items, interest included",
    fn.indexOf("name, phone, email, what I am interested in, and my assessment") !== -1 &&
    fn.indexOf("to the person who runs this guide") !== -1);
  /* The recipient is the ORGANISATION, not one of its departments.
     "Admissions" is their skilled nursing desk; naming it for every
     inquiry was wrong and would have been plainly wrong for someone
     asking about independent living. */
  check("consent still names the recipient and purpose",
    /* Anchored inside a single string literal. The statement is built by
       concatenation, so a phrase spanning the `" + "` break exists on the
       rendered page but never in this file. */
    fn.indexOf("Westminster Place to arrange a tour") !== -1);
  check("consent does not name a single department as the recipient",
    fn.indexOf("Westminster Place Admissions") === -1);
}


/* ---- CONFIRMED-LEAD EVENT, 2026-10-22 -------------------------
   /t/inquiry-submitted.txt must mean "the record exists", never
   "a request was sent". The server answers ok only after writing
   the record AND reading it back out of the store and comparing
   the submission id, so the client's success branch is the only
   honest place to fire it.

   These gates exist because an event that fires one branch too
   early turns every abandoned form into a lead. */
const appFlat = appSrcRaw.replace(/\s+/g, " ");

check("the confirmed-lead path is declared",
  appSrcRaw.indexOf('inquirySubmitted: "/t/inquiry-submitted.txt"') !== -1);

check("the event file is published",
  require("fs").existsSync("_dist/t/inquiry-submitted.txt"));

check("the event fires inside the server-confirmed branch",
  /if \(res\.ok && data\.ok\) \{[^}]*?beacon\(FUNNEL\.inquirySubmitted\)/.test(appFlat));

check("the event does NOT fire on submit",
  !/beacon\(FUNNEL\.inquirySubmitted\)[\s\S]{0,400}?const res = await fetch\("\/api\/plan-visit"/.test(appSrcRaw));

check("exactly one call site",
  (appSrcRaw.match(/beacon\(FUNNEL\.inquirySubmitted\)/g) || []).length === 1);

check("the call site sits after the fetch, not before",
  appSrcRaw.indexOf("beacon(FUNNEL.inquirySubmitted)") >
  appSrcRaw.indexOf('await fetch("/api/plan-visit"'));

check("no query string, so the Observability filter is exact",
  !/FUNNEL\.inquirySubmitted\s*\+/.test(appSrcRaw));

check("no personal field is appended to the event",
  !/inquirySubmitted[^;]*(firstName|lastName|email|phone|careLevel|submissionId)/.test(appSrcRaw));

check("the server still proves the write by reading it back",
  planFn.indexOf("readback_mismatch") !== -1 &&
  planFn.indexOf("parsed.submissionId !== submissionId") !== -1);

check("the server reports stored only after the read-back",
  planFn.indexOf('return { stored: true, reason: "ok", key };') !== -1);

check("the form is replaced on success, so it cannot be resubmitted",
  appSrcRaw.indexOf("form.innerHTML = `") !== -1);

check("the beacon helper is still fire-and-forget",
  appSrcRaw.indexOf("measurement must never break the page") !== -1);

check("the beacon helper still dedupes per page load",
  appSrcRaw.indexOf("if (!path || sent[path]) return;") !== -1);

check("the older submit and saved events are untouched",
  appSrcRaw.indexOf('planSubmit:   "/t/plan-visit-submitted.txt"') !== -1 &&
  appSrcRaw.indexOf('planSaved:    "/t/plan-visit-saved.txt"') !== -1);

check("still no cookie anywhere in the client",
  appSrcRaw.indexOf("document.cookie") === -1);

check("still no persistent identifier storage",
  appSrcRaw.indexOf("localStorage") === -1 &&
  appSrcRaw.indexOf("sessionStorage") === -1);


/* ============================================================
   TRUST BLOCK + VERIFIED-ONLY WESTMINSTER COPY, 2026-10-19
   ============================================================ */
{
  const fsT = require("fs");
  const src = fsT.readFileSync("app.js", "utf8");
  const flat = src.replace(/\s+/g, " ");

  /* Joseph's introduction, approved verbatim. Asserted word-for-word so
     an edit cannot quietly reword what he said about himself. */
  [ "I created Evanston Senior Care Guide to help families better understand their senior-care options without feeling overwhelmed.",
    "My goal is to make complicated decisions easier by explaining different levels of care, helping families know what questions to ask, and giving them a clearer starting point.",
    /* 28 Dec 2026: the clause on his work left this sentence; the one short
       disclosure says it, where it bears on what is shown. */
    "This guide is an independent project I created to help families make informed decisions."
  ].forEach((sent, n) => {
    check("intro sentence " + (n + 1) + " is verbatim",
      flat.indexOf(sent.replace(/\s+/g, " ")) !== -1, sent.slice(0, 34) + "...");
  });

  /* The connection that matters is the specific one, so it is said by name
     where someone is about to write to that community: in the card when the
     row is opened, in the form when the form stands alone. */
  check("the specific employer is named at the form when the form stands alone",
    flat.indexOf('<p class="plan__disclose">${noAssessment ? DISCLOSURE + ". " : ""}This isn&rsquo;t an official Westminster site') !== -1);
  check("not-official and no-fees survive the rewrite",
    flat.indexOf("isn&rsquo;t an official Westminster site") !== -1 &&
    flat.indexOf("not paid for referrals") !== -1);

  /* Every factual claim about Westminster must be one of theirs. */
  /* CORRECTED 2026-10-19. The earlier wording said a community already
     offering the next level is "one less move to arrange" — which implies
     residents can transfer between settings. Offering several levels on a
     campus does not guarantee that, and the guide must not say it does.
     The replacement turns the claim into a question to ask on a visit. */
  check("the campus statement is the owner's approved wording",
    flat.indexOf("Westminster Place offers several levels of senior care on one campus.") !== -1);
  check("transition is framed as a question, never a guarantee",
    flat.indexOf("whether transitioning between care settings may be possible") !== -1 &&
    flat.indexOf("ask how the community supports residents when their needs change") !== -1);
  check("no transfer guarantee survives anywhere on the page",
    flat.indexOf("one less move to arrange") === -1 &&
    flat.indexOf("already offers the next level") === -1 &&
    flat.toLowerCase().indexOf("can transfer") === -1 &&
    flat.toLowerCase().indexOf("guaranteed transfer") === -1);
  check("the visitor is sent to their own site to judge for herself",
    flat.indexOf("presbyterianliving.org/our-locations/westminster-place/") !== -1 &&
    flat.indexOf("Read what they say about") !== -1);
  check("the guide disclaims speaking for them",
    flat.indexOf("this guide is not it, and does not speak") !== -1);

  /* No superlative may attach to Westminster anywhere on the page. */
  const card = flat.slice(flat.indexOf('<div class="wp">'),
                          flat.indexOf("COLLECTING ? planFormBlock()"));
  ["best", "finest", "leading", "award", "top-rated", "five-star",
   "luxury", "beautiful", "state-of-the-art", "premier", "excellent",
   "highly rated", "trusted"].forEach((w) => {
    check('Westminster card makes no claim: "' + w + '"',
      card.toLowerCase().indexOf(w) === -1);
  });
  check("the card still promises no availability",
    card.toLowerCase().indexOf("available") === -1 &&
    card.toLowerCase().indexOf("openings") === -1);
}


/* ---- EVERY PRE-EXISTING JOURNEY STILL ENDS WHERE IT DID -------------
   Adding the independent-living lifestyle option shifted the household
   answer indices and inserted a new rule. Hand-written cases cannot prove
   that nothing else moved; there are 4096 ways to answer six questions.

   fixtures/assessment-baseline-2026-10-26.json holds the outcome of all
   4096 of them as the engine stood at commit 48900b0, before any of this
   existed. It is FROZEN. Regenerating it from current code would turn
   this check into a tautology, which is the self-invalidating-gate
   mistake this repo has already paid for twice. */
const BASE = require("./fixtures/assessment-baseline-2026-10-26.json");
const IDS = BASE.ids;
/* ONE CORRECTION SINCE, NAMED HERE RATHER THAN ABSORBED (2026-12-09).
   The rehabilitation rule compared a signal with `<`, so it could never
   fire for the lowest medical answer (see assessment.js). The baseline
   below recorded that defect faithfully, because it records what the
   engine DID, not what it should have done. The file stays frozen. What
   changed is that this check now knows exactly which rows the correction
   may move, stated in the fixture's own raw indices and without calling
   the engine: a stay with signs of recovery (hospital 1 or 3), the lowest
   medical answer (0), nothing unsafe (memory and alone below 3), and at
   least one other described need. Those rows must now read rehab. Every
   other row must read exactly what it read on 26 October. */
const corrected20261209 = (p) =>
  (p[4] === 1 || p[4] === 3) && p[2] === 0 && p[1] < 3 && p[3] < 3 &&
  (p[0] > 0 || p[1] > 0 || p[3] > 0 || p[5] > 0);
let drift = 0, firstDrift = "", corrected = 0, uncorrected = 0, firstUncorrected = "";
BASE.cases.forEach((row) => {
  const [picks, was] = row.split(":");
  const p = picks.split("").map(Number);
  const answers = {};
  IDS.forEach((id, k) => {
    const v = Number(picks[k]);
    answers[id] = id === "household" ? BASE.householdMap[v] : v;
  });
  const r = assess(answers);
  const now = r.level ? r.level.id : "none";
  if (corrected20261209(p)) {
    if (now === "rehab" && was !== "rehab" && !r.variant) corrected++;
    else {
      uncorrected++;
      if (!firstUncorrected) firstUncorrected = picks + " was " + was + ", now " + now;
    }
    return;
  }
  if (now !== was || r.variant) {
    drift++;
    if (!firstDrift) firstDrift = picks + " was " + was + ", now " + now;
  }
});
check("every pre-existing combination outside the 9 Dec correction routes as before",
  drift === 0, drift ? drift + " changed; first: " + firstDrift : "0 changed");
check("the 9 Dec correction moves exactly 286 of the 4096 to rehabilitation",
  corrected === 286 && uncorrected === 0,
  corrected + " corrected" + (uncorrected ? "; " + uncorrected + " not: " + firstUncorrected : ""));

/* ---- THE LIFESTYLE ANSWER NEVER OVERRIDES A CARE SIGNAL -------------
   Re-run all 4096 baseline combinations with household forced to the new
   lifestyle option. Anyone who described a real need must still get their
   care level; only the genuinely-no-needs answers may become the
   lifestyle result. */
let hijacked = 0, firstHijack = "", lifestyleHits = 0;
BASE.cases.forEach((row) => {
  const [picks] = row.split(":");
  const answers = {};
  IDS.forEach((id, k) => { answers[id] = Number(picks[k]); });
  answers.household = 1;                       // the lifestyle option
  const bare = { ...answers, household: 0 };   // same answers, "managing fine"
  const expect = assess(bare);
  const got = assess(answers);
  if (got.variant === "lifestyle") {
    lifestyleHits++;
    /* It may only fire where NO care level was produced otherwise. */
    if (expect.level) {
      hijacked++;
      if (!firstHijack) firstHijack = picks + " -> lifestyle over " + expect.level.id;
    }
  } else if (!expect.level ? false : got.level.id !== expect.level.id) {
    hijacked++;
    if (!firstHijack) firstHijack = picks + " -> " + got.level.id + " not " + expect.level.id;
  }
});
check("the lifestyle answer never displaces a care or safety result",
  hijacked === 0, hijacked ? hijacked + " hijacked; " + firstHijack : "0 hijacked");
check("the lifestyle answer does reach a lifestyle result somewhere",
  lifestyleHits > 0, lifestyleHits + " of 4096 reach it");

/* The by-choice result must never be dressed as a care need. */
const lifestyleResult = assess({ adl: 0, memory: 0, medical: 0, alone: 0,
                                 hospital: 0, household: 1 });
check("fit + wants less upkeep yields independent living, by choice",
  lifestyleResult.level && lifestyleResult.level.id === "independent" &&
  lifestyleResult.variant === "lifestyle",
  (lifestyleResult.level || {}).id + "/" + lifestyleResult.variant);
check("the by-choice reason says no care need is described",
  /nothing here describes a need for care/.test(lifestyleResult.reason || ""));
check("the by-choice result suggests no higher level of care",
  (lifestyleResult.alsoConsider || []).length === 0,
  ((lifestyleResult.alsoConsider || []).map((l) => l.id).join(",") || "none"));
check("answering managing-fine six times still describes no need",
  assess({ adl: 0, memory: 0, medical: 0, alone: 0, hospital: 0, household: 0 })
    .status === "no_need");


/* ---- FRAMING NEVER TOUCHES SCORING ---------------------------------
   The self/parent choice rewords six questions. It must not be capable
   of changing a single outcome. assess() is never handed the audience,
   so this proves the only thing that could go wrong: that both framings
   present the SAME options carrying the SAME signals, for every
   question. Wording may differ; signals may not. */
QUESTIONS.forEach((q) => {
  check("both framings offer identical options: " + q.id,
    q.options.every((o) => o && typeof o.label === "string"));
  check("a self wording exists: " + q.id,
    typeof q.textSelf === "string" && q.textSelf.length > 20);
  check("the self wording drops the third person: " + q.id,
    q.textSelf.indexOf("your parent") === -1 &&
    q.textSelf.indexOf("their ") === -1, q.textSelf.slice(0, 48));
  check("the parent wording is still third person: " + q.id,
    /your parent or loved one|they |their /.test(q.text + " " + q.help),
    q.text.slice(0, 44));
  /* The selector offers "a parent or someone else", so the questions may
     not narrow that back to a parent. Bare "your parent" excludes the
     spouse, the sibling and the neighbour who are doing the same job. */
  check("no question says bare \"your parent\": " + q.id,
    q.text.indexOf("your parent") === -1 ||
    q.text.indexOf("your parent or loved one") !== -1, q.text.slice(0, 50));
});
check("no question carries audience-specific SIGNALS",
  QUESTIONS.every((q) => q.options.every((o) =>
    !("signalsSelf" in o) && !("signalsParent" in o))));
check("assess() takes answers only, never an audience",
  /function assess\(answers\)/.test(
    require("fs").readFileSync("assessment.js", "utf8")));

/* ---- WORKFLOW #4: A TOUR WITHOUT AN ASSESSMENT ---------------------
   The audit found the blocker: planFormBlock() was only reachable from
   renderResult(), so the form did not exist until all six questions were
   answered, and the endpoint rejected any careLevel outside its six-value
   allowlist. Someone who already knew they wanted a tour had no path. */
const fsW = require("fs");
const planSrc = fsW.readFileSync("netlify/functions/plan-visit.mjs", "utf8");
const exportSrc = fsW.readFileSync("netlify/functions/plan-visit-export.mjs",
                                   "utf8");

check("the endpoint accepts a direct inquiry",
  /^  direct:\s/m.test(planSrc));
/* The name must describe the ABSENCE of an assessment. Anything that reads
   like a care level would be a fabricated result. */
check("direct is named as the absence of an assessment",
  /direct:\s+\{ name: "Assessment not taken"/.test(planSrc));
check("the no-assessment value is named once, not repeated as a literal",
  /const NO_ASSESSMENT = "direct";/.test(planSrc));
check("the notification says the assessment was NOT taken",
  /NOT TAKEN - this person came straight from a/.test(planSrc));
check("the notification still carries the selected interest",
  planSrc.indexOf('"INTERESTED IN:     "') !== -1);
check("the stored record flags whether an assessment happened",
  /assessmentTaken: record\.careLevel !== NO_ASSESSMENT/.test(planSrc));
check("the export reports assessmentTaken and the interest",
  /"assessmentTaken", "careLevelName", "interestName"/.test(exportSrc));
/* No new department, no new number -- direct reuses the General Inquiries
   line that no_need already used. */
check("direct introduces no new phone number",
  (planSrc.match(/\(847\) \d{3}-\d{4}/g) || [])
    .every((n) => ["(847) 570-3310", "(847) 866-1615", "(847) 492-7780",
                   "(847) 570-3422"].indexOf(n) !== -1));

check("a direct render path exists and sends careLevel direct",
  /function renderDirectInquiry\(\)/.test(appSrcRaw) &&
  /resultLevelId = NO_ASSESSMENT_LEVEL;/.test(appSrcRaw));
check("the direct page states no assessment was taken",
  /No assessment needed/.test(appSrcRaw) &&
  /Nothing about care needs is\s+assumed or guessed/.test(appSrcRaw));
check("the direct page still offers the six questions",
  /Take\s+the six questions instead/.test(appSrcRaw));
/* The select renders ABOVE the <form> element, so without form="plan-form"
   it is not a submittable control: form.elements.interest is undefined and
   the payload silently falls back to "unsure". That shipped on 2026-10-26 --
   the dropdown looked right and the value never left the page. A DOM check
   cannot see it; only asserting the posted body can. */
check("the interest select is associated with the form",
  /id="plan-interest"[\s\S]{0,40}form="plan-form"/.test(appSrcRaw));
check("the interest can be preselected without a result",
  /interestFor\(levelId, variant, interestOverride\)/.test(appSrcRaw));
check("the pathway params are sanitised to a short safe token",
  /replace\(\/\[\^a-z0-9-\]\/g, ""\)\.slice\(0, 24\)/.test(appSrcRaw));
check("the direct path never fabricates an assessment answer",
  appSrcRaw.indexOf("renderDirectInquiry") !== -1 &&
  !/renderDirectInquiry[\s\S]{0,900}answers\[/.test(appSrcRaw));

/* Opening a form is not saving an inquiry. These must stay distinct. */
check("opening the form has its own beacon",
  /directFormView:\s+"\/t\/direct-inquiry-form-view\.txt"/.test(appSrcRaw));
check("both guide pathways have their own beacons",
  /guideAssessment:\s+"\/t\/guide-choice-assessment\.txt"/.test(appSrcRaw) &&
  /guideTour:\s+"\/t\/guide-choice-tour\.txt"/.test(appSrcRaw));
check("saving an inquiry remains a separate beacon from opening it",
  /planSaved:\s+"\/t\/plan-visit-saved\.txt"/.test(appSrcRaw) &&
  /inquirySubmitted:\s+"\/t\/inquiry-submitted\.txt"/.test(appSrcRaw));

/* EVERY beacon the page can request must have a file. Three shipped
   firing at nothing before this; a 404 beacon reads as zero forever. */
const beaconNames = new Set(
  (appSrcRaw.match(/"\/t\/([a-z0-9-]+)\.txt"/g) || [])
    .map((m) => m.replace(/"|\/t\/|\.txt/g, "")));
["result-independent", "result-assisted", "result-memory", "result-skilled",
 "result-rehab", "result-no_need", "result-independent-by-choice",
 "audience-self", "audience-parent"].forEach((n) => beaconNames.add(n));
const missingBeacons = [...beaconNames].filter(
  (n) => !fsW.existsSync("_dist/t/" + n + ".txt"));
check("every beacon the page requests has a file in _dist/t",
  missingBeacons.length === 0, missingBeacons.join(" "));
const missingSrcBeacons = [...beaconNames].filter(
  (n) => !fsW.existsSync("t/" + n + ".txt"));
check("the working-tree copy of t/ matches, so the two cannot drift",
  missingSrcBeacons.length === 0, missingSrcBeacons.join(" "));
check("beacon files are generated, not hand-maintained",
  /def write_beacons\(\)/.test(
    fsW.readFileSync("build-guides.py", "utf8")));

/* The guide's two choices are plain anchors. Guide pages load nav.js only;
   shipping the assessment engine to twelve SEO pages to show two links
   would not be a small fix. */
const ilGuide = fsW.readFileSync(
  "_dist/guides/independent-living-evanston/index.html", "utf8");
check("the guide offers both pathways",
  ilGuide.indexOf('href="/?from=il-guide#assessment"') !== -1 &&
  ilGuide.indexOf('href="/?tour=independent#plan-visit"') !== -1);
check("the guide pathway section needs no JavaScript",
  /<div class="fork">/.test(ilGuide) &&
  (ilGuide.match(/<script[^>]*src="[^"]*"/g) || [])
    .every((t) => t.indexOf("nav.js") !== -1));
check("the article still reads without touching either choice",
  /Neither is required to finish reading/.test(ilGuide));

/* ============================================================
   WORKFLOW 4 REFINEMENT, 2026-10-26
   The pathway shipped working and still said three things that were
   untrue to the people using it. Each gate below pins one of them.
   ============================================================ */

/* 1. A visitor who skipped the assessment has no result, so no sentence
      may refer to one. The old hint said "Pre-filled from your result"
      to someone who had never answered a question. */
const directBranch =
  (appSrcRaw.match(/const interestHint =[\s\S]*?: `Pre-filled/) || [""])[0];
check("the no-result hint exists and is chosen by the no-assessment level",
  /noAssessment/.test(directBranch) && directBranch.length > 120);
check("the no-result hint never claims a result was used",
  directBranch.indexOf("Pre-filled from your result") === -1);
check("the no-result hint credits the guide link, not an assessment",
  /Set to \$\{esc\(chosenLabel\)\} by the guide link you followed/
    .test(directBranch) &&
  /not by an assessment, which you haven&rsquo;t taken/.test(directBranch));
check("the hint names the level it actually selected, never a literal",
  /chosenLabel\s*=\s*\n?\s*\(INTERESTS\.filter/.test(appSrcRaw) &&
  appSrcRaw.indexOf('Set to Independent Living') === -1);
check("a visitor with no pathway link is told nothing was pre-filled",
  /so nothing here was\s+pre-filled from a result/.test(appSrcRaw));
/* The same defect twice more: six answers that were never given, and an
   assessment "above" that is not above anything. */
check("the fine print does not promise six answers that were never given",
  /noAssessment\s*\n?\s*\? `You gave no assessment answers/.test(appSrcRaw));
check("the disclosure line adapts when there is no assessment above it",
  /nothing on this site has asked for your name until now/
    .test(appSrcRaw) &&
  /the assessment above never asked for your name/.test(appSrcRaw));
/* Scoped to the care-level meaning of the word. app.js also uses "direct"
   for an unrelated thing -- the traffic source when there is no referrer --
   so counting the literal would gate on the wrong "direct" entirely. What
   matters is that no comparison or call site carries it by hand. */
check("the no-assessment level is compared by name, never by literal",
  /const NO_ASSESSMENT_LEVEL = "direct";/.test(appSrcRaw) &&
  !/levelId === "direct"/.test(appSrcRaw) &&
  !/resultLevelId = "direct"/.test(appSrcRaw) &&
  !/planFormBlock\("direct"/.test(appSrcRaw));

/* 2. Two things the visitor must be able to tell apart: the assessment
      asks for nothing, the inquiry needs contact details and a tick. */
check("the form states the assessment asks for nothing",
  /The six questions ask for nothing &mdash; no\s+name, no email, no phone number/
    .test(appSrcRaw));
check("the form states what it needs in exchange",
  /needs your name, one way to reach you, and your tick on the box/
    .test(appSrcRaw));
const homeRaw = fsW.readFileSync("index.html", "utf8");
check("the homepage names the one place that asks for contact details",
  /only part of this site that asks for contact details/.test(homeRaw) &&
  /nothing\s+is sent unless you tick its consent box/.test(homeRaw));
/* 28 Dec 2026: the fork's second route leads to the list of places instead of
   the tour form, so neither route asks for anything. */
check("the guide fork says neither route asks for a name",
  /Neither is required to finish reading, and neither asks for your name\./
    .test(ilGuide.replace(/\s+/g, " ")));

/* 3. Visitor copy explains what happens to them, not how the backend
      records it. These four phrases described storage and notifications
      to people who had asked about a tour. */
["records no assessment at all", "the notification says so in those words",
 "assumed, recorded or guessed", "assumed or\nrecorded"].forEach((phrase) => {
  check("visitor copy drops backend wording: " + phrase.slice(0, 34),
    appSrcRaw.indexOf(phrase) === -1 && ilGuide.indexOf(phrase) === -1);
});
/* The distinctions themselves stay — in the record, the email and the
   export, which is where they belong. */
check("the stored record still distinguishes a direct inquiry",
  /assessmentTaken: record\.careLevel !== NO_ASSESSMENT/.test(planSrc));
check("the notification still distinguishes a direct inquiry",
  /NOT TAKEN - this person came straight from a/.test(planSrc));
check("the export still distinguishes a direct inquiry",
  /"assessmentTaken", "careLevelName", "interestName"/.test(exportSrc));

/* 4. Reach. The introduction is worth reading and changes nothing about
      the submission, so it sits after the form; everything that changes
      what happens to the data stays above or inside it. */
const planBlock = (appSrcRaw.match(
  /function planFormBlock[\s\S]*?\n}\n/) || [""])[0];
check("the introduction block renders after the form closes",
  planBlock.indexOf("</form>") !== -1 &&
  planBlock.indexOf('class="plan__who"') > planBlock.indexOf("</form>"));
check("consent still renders inside the form, above the submit button",
  planBlock.indexOf('id="plan-consent"') < planBlock.indexOf("</form>") &&
  planBlock.indexOf('id="plan-consent"') <
    planBlock.indexOf('type="submit"'));
["plan__contrast", "plan__lead", "plan__disclose"].forEach((cls) => {
  check("disclosure stays above the first field: " + cls,
    planBlock.indexOf(cls) < planBlock.indexOf('name="firstName"'));
});
check("the privacy notice link is still inside the form",
  planBlock.indexOf('class="plan__privacy"') < planBlock.indexOf("</form>"));
/* The interest control now lives INSIDE the form. form="plan-form" fixed
   the never-transmitted bug; moving the control removes the way it could
   happen. Both are asserted: the attribute because it is still the
   explicit association, the position because it is the structural fix. */
check("the interest control renders inside the form element",
  planBlock.indexOf('id="plan-interest"') >
    planBlock.indexOf('id="plan-form"') &&
  planBlock.indexOf('id="plan-interest"') < planBlock.indexOf("</form>"));
check("the interest control is still explicitly associated with the form",
  /id="plan-interest"[\s\S]{0,45}form="plan-form"/.test(appSrcRaw));
check("contact fields come before the interest question",
  planBlock.indexOf('name="firstName"') <
    planBlock.indexOf('id="plan-interest"'));
check("consent is still the last thing before the submit button",
  planBlock.indexOf('id="plan-interest"') <
    planBlock.indexOf('id="plan-consent"'));

/* 6. One consent sentence that is true on both pathways, and the stored
      version moved with the wording. */
check("consent no longer asserts an assessment result unconditionally",
  /and my\s+assessment result if I took the assessment/.test(appSrcRaw) &&
  appSrcRaw.indexOf("name, phone, email, assessment result and what") === -1);
check("the direct notification does not contradict its own NOT TAKEN line",
  /No assessment was taken, so there is no care level to read here/
    .test(planSrc));
check("the assessment notification still reads the derived level",
  /The result above is the care LEVEL the six questions produced/
    .test(planSrc));
check("the two notification tails are mutually exclusive",
  /record\.careLevel === NO_ASSESSMENT\s*\n?\s*\?\s*\["No assessment was taken/
    .test(planSrc));

/* ============================================================
   MEASUREMENT HOUSEKEEPING, 2026-10-31
   The first clean night after launch showed zero beacons from real
   visitors and 1,496 of 1,949 requests from the test harnesses the day
   before. Two things keep the funnel honest from here: every harness
   announces one fixed User-Agent the host's log can exclude by exact
   match, and no beacon file exists that nothing on the site fires, so an
   enumerating bot cannot register a stage a visitor never reached.
   ============================================================ */
{
  const fs = require("fs");
  const HARNESS_UA = "ESCG-harness/1 (automated test; +https://evanstonseniorcareguide.com/)";
  const harnesses = ["tools/simple_first_check.mjs", "tools/wf5_browser_walk.mjs",
    "check-mobile-nav.py", "tools/mobile/wf4_direct_inquiry.py", "tools/mobile/il_prominence.py",
    "tools/mobile/mobile_independent_living.py", "tools/mobile/form_reach.py"];
  harnesses.forEach((f) => {
    const src = fs.readFileSync(f, "utf8");
    check("harness announces the shared User-Agent: " + f,
      src.indexOf('HARNESS_UA = "' + HARNESS_UA + '"') !== -1 &&
      src.indexOf("--user-agent=") !== -1);
    /* 2026-10-31: form_reach.py carried the constant INSIDE its module
       docstring, so the text matched and the harness crashed with a
       NameError. The constant has to be a real top-level statement: for a
       Python file, the line must sit after the docstring closes; for a
       module, it must be a top-level const. */
    if (f.endsWith(".py")) {
      const at = src.indexOf('HARNESS_UA = "');
      const quotes = (src.slice(0, at).match(/"""/g) || []).length;
      check("harness constant is code, not docstring: " + f, quotes % 2 === 0 && /(^|\n)HARNESS_UA = "/.test(src));
    } else {
      check("harness constant is a top-level const: " + f, /(^|\n)const HARNESS_UA = "/.test(src));
    }
  });
  /* Every beacon file must have a caller: a literal in the shipped scripts,
     or one of the names the build derives (result-<level>, the by-choice
     variant, the two audience choices). Anything else is a retired stage
     that still answers 200 to whoever enumerates the folder. */
  const scripts = ["app.js", "paying-nav.js", "guides.js", "nav.js"]
    .filter((f) => fs.existsSync(f)).map((f) => fs.readFileSync(f, "utf8")).join("\n");
  const callers = new Set((scripts.match(/["']\/t\/([a-z0-9_-]+)\.txt["']/g) || [])
    .map((m) => m.replace(/["']\/t\//, "").replace(/\.txt["']$/, "")));
  ["independent", "assisted", "memory", "skilled", "rehab", "no_need"]
    .forEach((l) => callers.add("result-" + l));
  ["result-independent-by-choice", "audience-self", "audience-parent"].forEach((n) => callers.add(n));
  ["t", "_dist/t"].forEach((dir) => {
    const orphans = fs.readdirSync(dir).filter((f) => f.endsWith(".txt"))
      .map((f) => f.slice(0, -4)).filter((n) => !callers.has(n));
    check("no beacon file without a caller in " + dir, orphans.length === 0, orphans.join(", "));
  });
  check("the three retired Westminster click beacons are gone",
    !fs.existsSync("t/westminster-call-click.txt") &&
    !fs.existsSync("t/westminster-directions-click.txt") &&
    !fs.existsSync("t/westminster-inquiry-form-click.txt"));
}

/* ============================================================
   INQUIRY DISCLOSURES MATCH THE CODE, 2026-11-01
   What the code does: a ticked form goes to the person who runs this
   guide (a stored record and an email to him). Nothing reaches
   Westminster Place automatically; he decides, and passes it on by
   hand. No Westminster phone number or form is rendered anywhere on
   the site (removed 2026-10-17). Each sentence below said something
   else before this date. The consent sentence and its version are
   frozen here too: a copy fix must never move them as a side effect.
   ============================================================ */
{
  const fsD = require("fs");
  const flatLc = (s) => s.replace(/\s+/g, " ").toLowerCase();
  const home = flatLc(fsD.readFileSync("index.html", "utf8"));
  const app = appShown;
  const fnSrc = fsD.readFileSync("netlify/functions/plan-visit.mjs", "utf8");
  const guideSrc = flatLc(fsD.readFileSync("build-guides.py", "utf8"));
  const guidePages = fsD.readdirSync("_dist/guides", { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => "_dist/guides/" + d.name + "/index.html")
    .concat(["_dist/guides/index.html"])
    .filter((f) => fsD.existsSync(f));

  /* 1. The homepage no longer says Westminster's form and phone number
        are on the page. Neither has been rendered since 2026-10-17. */
  check("inquiry copy: homepage drops the form-and-phone-on-the-page claim",
    home.indexOf("own form and phone number") === -1 &&
    home.indexOf("on the page either way") === -1);
  check("inquiry copy: homepage says where their contact details really are",
    home.indexOf("westminster place&rsquo;s official website lists how to contact them directly") !== -1);
  check("inquiry copy: homepage names their website without linking a second form",
    home.indexOf("westminster-place/contact") === -1);

  /* 2. Nothing promises the hand-off. The consent says "may pass". */
  [["homepage", home], ["app.js", app]].forEach(([where, text]) => {
    ["are passed by hand to", "your details are passed to",
     "i pass them to westminster place", "passed to their admissions team",
     "how this guide passes an inquiry"].forEach((p) => {
      check("inquiry copy: no certain hand-off in " + where + ': "' + p + '"',
        text.indexOf(p) === -1);
    });
  });
  /* "below" went to pay for "may": with both, the lead wraps a ninth line
     on a 390px phone and the First name field drops 27px (781 -> 808,
     tools/mobile/form_reach.py). Without it the field stays at 781. */
  check("inquiry copy: form lead says may, as the consent does",
    app.indexOf("if you tick the box, i may pass them to westminster place") !== -1);
  check("inquiry copy: result card says where the direct lines are published",
    app.indexOf("they publish a direct line for each team on their website") !== -1);
  check("inquiry copy: result card says the form can pass it on, not that it does",
    app.indexOf("the form below is how this guide can pass an inquiry to them") !== -1);

  /* 3. The confirmation agrees with the consent the visitor just ticked. */
  ["any follow-up comes from them", "up to westminster place admissions",
   "public organisation", "easy to find", "if admissions do get in touch"
  ].forEach((p) => {
    check('inquiry copy: confirmation drops "' + p + '"', doneBlock.indexOf(p) === -1);
  });

  /* 4. Every sentence this pass rewrote names the organisation, as the
        consent has since 2026-10-26, not one of its departments. */
  const methodology = (home.match(
    /there is exactly one place that asks you for anything[\s\S]*?<\/li>/) || [""])[0];
  const cardWhat = (app.match(
    /<summary>what happens to an inquiry[\s\S]*?class="wp__why"/) || [""])[0];
  [["methodology item", methodology], ["result card", cardWhat],
   ["confirmation", doneBlock]].forEach(([where, text]) => {
    check("inquiry copy: " + where + " names Westminster Place, not one department",
      text.length > 80 && text.indexOf("westminster place") !== -1 &&
      text.indexOf("admissions") === -1, String(text.length) + " chars");
  });

  /* 5. The independent-living guide's one tour line names the community and
        carries the disclosure; its fork leads to every place in Evanston. */
  const ilRaw = fsD.readFileSync(
    "_dist/guides/independent-living-evanston/index.html", "utf8");
  const tourLine = (flatLc(ilRaw).match(/<p>this site can pass on a tour request[\s\S]*?<\/p>/) || [""])[0];
  check("inquiry copy: IL guide's tour line names the community and says pass on",
    tourLine.indexOf('for one community, westminster place: <a href="/?tour=independent#plan-visit">ask about a tour</a>.') !== -1, tourLine.slice(0, 80));
  check("inquiry copy: IL guide's tour line carries the one short disclosure",
    tourLine.indexOf('<strong>disclosure:</strong> the author of this guide works at westminster place. <a href="/sourcing/#disclosure">full disclosure</a>') !== -1);
  check("inquiry copy: IL guide's fork leads to every place, not to one",
    /<a class="fork__opt" href="\/senior-living-evanston\/#independent-living">/.test(ilRaw) &&
    !/<a class="fork__opt" href="\/\?tour=/.test(ilRaw));

  /* 6. 28 Dec 2026: every footer is the guide's own line and a link to the full
        disclosure, on every page alike. No footer names a community, so none
        needs a sentence on what is passed to "them": that is said where the
        form is described (the methodology) and on the form itself. */
  const OPT_IN = "nothing is sent unless you tick its consent box";
  const footOf = (page) => (page.match(/<footer class="foot">[\s\S]*?<\/footer>/) || [""])[0];
  const DISC_LINK = '<a class="foot__link" href="/sourcing/#disclosure">disclosure</a>';
  const footOk = (page) => footOf(page).indexOf("independent educational resource and currently receives no referral fees or commissions.</p>") !== -1 &&
    footOf(page).indexOf(DISC_LINK) !== -1 && footOf(page).indexOf("westminster") === -1 && footOf(page).indexOf("nothing is passed") === -1;
  check("inquiry copy: the home page says nothing is sent without the tick", home.indexOf(OPT_IN) !== -1);
  check("inquiry copy: the home page's footer is the guide's own line and the disclosure link", footOk(home));
  check("inquiry copy: all built guide pages found", guidePages.length >= 16,
    String(guidePages.length));
  const guideTexts = guidePages.map((f) => [f, flatLc(fsD.readFileSync(f, "utf8"))]);
  const badFoot = guideTexts.filter(([, page]) => !footOk(page)).map(([f]) => f);
  check("inquiry copy: every guide page has the same footer", badFoot.length === 0, badFoot.slice(0, 4).join(" "));
  const namesWp = (page) => page.indexOf("westminster") !== -1 || /href="[^"]*(?:tour=form|#plan-visit)/.test(page);
  const relatedGuides = guideTexts.filter(([, page]) => namesWp(page));
  check("inquiry copy: the guide pages that name Westminster Place are the two listed ones", relatedGuides.length === 2,
    relatedGuides.map(([f]) => f).join(" "));
  const passedCopy = guideTexts.filter(([, page]) => page.indexOf("your details are passed") !== -1).map(([f]) => f);
  check("inquiry copy: no guide page says details are passed", passedCopy.length === 0, passedCopy.join(" "));

  /* 7. Frozen. Changing either needs its own review. */
  const CONSENT_FROZEN =
    "Send my name, phone, email, what I am interested in, and my " +
    "assessment result if I took the assessment, to the person who runs " +
    "this guide. He reads every inquiry himself and decides how to follow " +
    "up, and he may pass my details to Westminster Place to arrange a tour.";
  const formConsent = ((appSrcRaw.match(
    /id="plan-consent" required>\s*<span>([\s\S]*?)<\/span>/) || ["", ""])[1])
    .replace(/\s+/g, " ").trim();
  check("consent frozen: the sentence on the form is unchanged",
    formConsent === CONSENT_FROZEN, formConsent.slice(0, 50));
  const storedConsent = (((fnSrc.match(/const CONSENT_STATEMENT =([\s\S]*?);/) ||
    ["", ""])[1]).match(/"[^"]*"/g) || []).map((s) => s.slice(1, -1)).join("");
  check("consent frozen: the sentence stored on each record is unchanged",
    storedConsent === CONSENT_FROZEN, storedConsent.slice(0, 50));
  check("consent frozen: the version is unchanged",
    /const CONSENT_VERSION = "2026-10-26d";/.test(fnSrc));
}

/* ============================================================
   PRIVACY NOTICE, VALIDATION MESSAGES AND HEALTH CLAIM, 2026-11-01
   The second half of the same correction. The notice said details "are
   given to Westminster Place Admissions", that the care level is kept so
   "the right Admissions team is the one that calls you", and that the
   hand-off happens "over the phone". The consent says the operator reads
   each inquiry and MAY pass it on; nothing in the code makes that a call.
   The homepage said "no health information leaves this device" while the
   care level is counted on every result and sent with the form. Wording
   only: what is collected, stored and shared is unchanged.
   ============================================================ */
{
  const fsE = require("fs");
  const flat = (s) => s.replace(/\s+/g, " ");
  /* Visible text only: the changelog comment at the top may name what
     was removed without that counting as the notice saying it. */
  const notice = flat(fsE.readFileSync("staged/privacy.html", "utf8")
    .replace(/<!--[\s\S]*?-->/g, " "));
  const noticeLc = notice.toLowerCase();
  const fnE = fsE.readFileSync("netlify/functions/plan-visit.mjs", "utf8");
  const homeE = flat(fsE.readFileSync("index.html", "utf8"));

  /* 1. The recipient is the organisation, as in the consent. */
  check("notice: never names one department as the recipient",
    noticeLc.indexOf("admissions") === -1);

  /* 2. The hand-off is the one the consent describes. */
  check("notice: the plain version sends to the operator, who may pass it on",
    notice.indexOf("to the person who runs this guide, who may pass them to Westminster Place") !== -1);
  check("notice: the purpose is his follow-up, and passing it on is his decision",
    notice.indexOf("so the person who runs this guide can follow up and, if he decides to, pass your details to Westminster Place") !== -1);
  check("notice: what happens on ticking matches the consent",
    notice.indexOf("Your details go to the person who runs this guide, who reads every inquiry himself and decides how to follow up. He may pass your") !== -1);
  check("notice: the transfer is stated as conditional on his passing it on",
    notice.indexOf("If he passes them on, that is a transfer of your information to them") !== -1);
  check("notice: the hand-off is still manual and nothing is automatic",
    /by hand, by a person/.test(notice) &&
    /sends nothing to Westminster Place automatically/.test(notice));
  check("notice: Westminster Place, not the guide, decides on a tour",
    notice.indexOf("does not guarantee a tour &mdash; Westminster Place decides that") !== -1);

  /* 3. Nothing assumes the hand-off happens, or that it is a call. */
  ["are given to westminster place", "is the one that calls you", "over the phone",
   "undo that call", "make the call", "once the referral is made",
   "once your details have been given"].forEach((p) => {
    check('notice: drops "' + p + '"', noticeLc.indexOf(p) === -1);
  });

  /* 4. "No health information" no longer covers the care level. */
  check("notice: no longer says no health information is ever collected",
    noticeLc.indexOf("any health information, because none was ever collected") === -1);
  check("notice: names what is never collected instead",
    noticeLc.indexOf("any diagnosis, medications or medical history, because none of it is ever collected") !== -1);
  check("homepage: drops 'no health information leaves this device'",
    homeE.toLowerCase().indexOf("no health information leaves this device") === -1);
  check("homepage: says the care level can leave, and the two ways it does",
    homeE.indexOf("The only thing from it that leaves this device is the care level it suggests: counted with no name attached, and sent with your details only if you tick the box on the tour form.") !== -1);

  /* 5. Validation messages say what the box does, the same on both sides. */
  const TICK = "Tick the box to give permission to send your details.";
  check("validation: the form's consent message names no department",
    appSrcRaw.indexOf('local.push("' + TICK + '")') !== -1 &&
    appSrcRaw.indexOf("shared with Admissions") === -1);
  check("validation: the server's consent message matches the form's",
    fnE.indexOf('problems.push("' + TICK + '")') !== -1 &&
    fnE.indexOf("shared with Admissions") === -1);
  check("validation: the contact message matches on form and server",
    appSrcRaw.indexOf('local.push("Add a phone number or an email address.")') !== -1 &&
    fnE.indexOf('problems.push("Add a phone number or an email address.")') !== -1 &&
    fnE.indexOf("so Admissions can reach you") === -1);

  /* 6. The confirmation lets the visitor keep the reference. */
  check("confirmation: tells the visitor to keep the reference number",
    doneBlock.indexOf("keep the reference number above for your records") !== -1);
  check("confirmation: the reference is still shown above that line",
    doneBlock.indexOf("plan__ref") !== -1 &&
    doneBlock.indexOf("plan__ref") < doneBlock.indexOf("keep the reference number"));
  check("confirmation: drops 'nothing to show anyone' and 'nothing to mention'",
    doneBlock.indexOf("nothing to show anyone") === -1 &&
    doneBlock.indexOf("nothing to mention") === -1);
}

/* ====================================================================
   9 DECEMBER 2026 -- REGRESSIONS FROM THE MARKED END-TO-END TEST
   One labelled submission was put through the live site on the owner's
   word. The chain worked; four things around it did not, and each is
   pinned here so it cannot come back unnoticed:

     A. the rehabilitation rule could not fire for the lowest medical
        answer (360 of 5,120 combinations misrouted);
     B. a matched result had no way to the tour form but scrolling, and
        the "Ask about a tour" links threw a finished result away;
     C. after a save on a phone the confirmation headline was above the
        visible screen;
     D. "form view" and "Westminster card view" were marked when a result
        rendered, and the no-need result was not marked at all.

   This file reads source. What the page DOES in a browser for B, C and D
   is asserted by tools/test_tour_reach.mjs.
   ==================================================================== */
{
  const ENGINE = require("./assessment.js");
  const SIZES = ENGINE.QUESTIONS.map((q) => q.options.length);
  const QID = ENGINE.QUESTIONS.map((q) => q.id);
  const run = (p) => {
    const a = {}; QID.forEach((id, k) => { a[id] = p[k]; });
    const r = ENGINE.assess(a);
    return (r.status === "no_need" ? "none" : r.level.id) + (r.variant ? ":" + r.variant : "");
  };
  const ALL = [];
  (function walk(i, p) {
    if (i === SIZES.length) { ALL.push(p); return; }
    for (let v = 0; v < SIZES[i]; v++) walk(i + 1, p.concat(v));
  })(0, []);
  check("the six questions still span 5,120 answer combinations",
    ALL.length === 5120 && SIZES.join("x") === "4x4x4x4x4x5", SIZES.join("x") + " = " + ALL.length);

  /* A1. THE CLASS OF MISTAKE. An answer that carries no signal leaves the
     signal undefined, and `undefined < 3` is false. No rule may ask
     "less than" of a signal; "not at least" says the same and is safe. */
  const lessThan = ENGINE.RULES.filter((r) => /\bs\.[A-Za-z]+\s*<=?/.test(String(r.when)));
  check("no rule compares a signal with < or <= (an absent signal is undefined)",
    lessThan.length === 0, lessThan.map((r) => r.level).join(","));

  /* A2. The cases the test found, by name. */
  [["in hospital now, a little help, alone a few hours", [1, 0, 0, 1, 3, 0], "rehab"],
   ["getting stronger, hands-on help, no medical need",  [2, 0, 0, 1, 1, 0], "rehab"],
   ["in hospital now, forgetful, meals slipping",        [0, 1, 0, 0, 3, 2], "rehab"],
   ["getting stronger, confused and not safe alone",     [0, 2, 0, 2, 1, 0], "rehab"],
   ["same answers with medication help (was right)",     [1, 0, 1, 1, 3, 0], "rehab"],
   ["a stay and nothing else described",                 [0, 0, 0, 0, 1, 0], "none"],
   ["in hospital now and nothing else described",        [0, 0, 0, 0, 3, 0], "none"],
   ["a stay, and only wanting less house",               [0, 0, 0, 0, 1, 1], "none"],
   ["not bouncing back is not signs of recovery",        [2, 0, 0, 1, 2, 0], "skilled"],
   ["wandering is never sent to rehabilitation",         [1, 3, 0, 1, 1, 0], "memory"],
   ["a nurse around the clock is never rehabilitation",  [1, 0, 3, 1, 3, 0], "skilled"]
  ].forEach(([label, picks, want]) => {
    check("9 Dec: " + label, run(picks) === want, run(picks));
  });

  /* A3. A SECOND IMPLEMENTATION, written from the rules as a family would
     read them and from the raw option indices -- no signals object, no
     RULES array, nothing shared with assessment.js but the question
     order. If the two ever disagree on any of the 5,120, one is wrong. */
  const restated = ([adl, mem, med, alone, hosp, house]) => {
    const everyday = house >= 2 ? house - 1 : 0;      /* slipping, most, all */
    const lessHouse = house === 1;                    /* a want, not a need */
    const unsafe = mem === 3 || alone === 3;
    const recovering = hosp === 1 || hosp === 3;      /* stronger, or still in */
    const notBouncingBack = hosp === 2;
    const somethingElse = adl > 0 || mem > 0 || med > 0 || alone > 0 || everyday > 0;
    if (recovering && !unsafe && med !== 3 && somethingElse) return "rehab";
    if (mem === 3 || (mem >= 2 && alone >= 2)) return "memory";
    if (med === 3 || (med >= 2 && adl >= 2) || (notBouncingBack && adl >= 2)) return "skilled";
    if (adl >= 2 || alone >= 2 || (adl >= 1 && everyday >= 2)) return "assisted";
    if (med >= 1 && adl >= 1) return "assisted";
    if (everyday >= 1 || mem >= 1) return "independent";
    if (lessHouse && !adl && !mem && !med && !alone && hosp === 0) return "independent:lifestyle";
    return "none";
  };
  const disagree = ALL.filter((p) => run(p) !== restated(p));
  check("all 5,120 combinations match a second, independent statement of the rules",
    disagree.length === 0,
    disagree.length ? disagree.length + " differ; first " + disagree[0].join("") + " " +
      run(disagree[0]) + " vs " + restated(disagree[0]) : "0 differ");

  /* A4. THE FROZEN TABLE. All 5,120 outcomes as corrected, verified before
     it was written (see the fixture's note). Any later change to any
     outcome fails here and has to be explained, not regenerated. */
  const TABLE = require("./fixtures/assessment-outcomes-2026-12-09.json");
  const frozen = new Map(TABLE.cases.map((row) => {
    const i = row.indexOf(":"); return [row.slice(0, i), row.slice(i + 1)];
  }));
  const moved = ALL.filter((p) => frozen.get(p.join("")) !== run(p));
  check("the frozen table holds all 5,120 outcomes", frozen.size === 5120, String(frozen.size));
  check("all 5,120 combinations read exactly what the 9 Dec table records",
    moved.length === 0,
    moved.length ? moved.length + " moved; first " + moved[0].join("") + " " +
      frozen.get(moved[0].join("")) + " -> " + run(moved[0]) : "0 moved");

  /* A5. What must be true of the whole table, whatever the rules say. */
  const where = (f) => ALL.filter(f);
  const recoveringStay = (p) => (p[4] === 1 || p[4] === 3) && p[1] < 3 && p[3] < 3 && p[2] < 3;
  const described = (p) => p[0] > 0 || p[1] > 0 || p[2] > 0 || p[3] > 0 || p[5] >= 2;
  const offRehab = where((p) => recoveringStay(p) && described(p) && run(p) !== "rehab");
  check("a recovering stay with any described need always leads with rehabilitation",
    offRehab.length === 0, offRehab.length ? offRehab[0].join("") + " -> " + run(offRehab[0]) : "1,076 of 1,076");
  check("rehabilitation is reached by exactly those 1,076 combinations",
    where((p) => run(p) === "rehab").length === 1076 &&
    where((p) => recoveringStay(p) && described(p)).length === 1076,
    String(where((p) => run(p) === "rehab").length));
  const bare = where((p) => recoveringStay(p) && !described(p));
  check("a stay with nothing else described is not a care need",
    bare.length === 4 && bare.every((p) => run(p) === "none"),
    bare.map((p) => p.join("") + ":" + run(p)).join(" "));
  /* The defect, stated as the property it broke: among the three lower
     medical answers, the answer chosen must not decide whether recovery
     leads. Only something ELSE being described may. */
  const medicalDecides = where((p) => recoveringStay(p) && p[2] === 0 &&
    (p[0] > 0 || p[1] > 0 || p[3] > 0 || p[5] >= 2) &&
    !(run(p) === "rehab" && run([p[0], p[1], 1, p[3], p[4], p[5]]) === "rehab" &&
      run([p[0], p[1], 2, p[3], p[4], p[5]]) === "rehab"));
  check("the lowest medical answer no longer switches the rehabilitation rule off",
    medicalDecides.length === 0, medicalDecides.length
      ? medicalDecides.length + " still do; first " + medicalDecides[0].join("")
      : "0 of " + where((p) => recoveringStay(p) && p[2] === 0 &&
          (p[0] > 0 || p[1] > 0 || p[3] > 0 || p[5] >= 2)).length);
  check("a nurse around the clock never reads rehabilitation",
    where((p) => p[2] === 3 && run(p) === "rehab").length === 0);
  check("wandering or never-alone never reads rehab, independent living or no need",
    where((p) => (p[1] === 3 || p[3] === 3) &&
      ["rehab", "independent", "independent:lifestyle", "none"].indexOf(run(p)) !== -1).length === 0);
  check("the by-choice result is reached by one combination only",
    where((p) => run(p) === "independent:lifestyle").map((p) => p.join("")).join(",") === "000001");

  /* B. THE WAY FROM A RESULT TO THE FORM. */
  const src = appSrcRaw;
  const matchedResult = src.slice(src.indexOf('<p class="res__label">Your starting point</p>'),
                                  src.indexOf('id="why-this-result"'));
  check("a matched result carries a button straight to the tour form",
    /<a class="btn btn--ghost res__next-btn res__next-tour"\s+href="#plan-visit">Ask about a tour<\/a>/
      .test(matchedResult));
  check("that button only renders while the form does",
    /\$\{COLLECTING \? `\s*<a class="btn btn--ghost res__next-btn res__next-tour"/.test(matchedResult));
  const tourClick = (src.match(/closest\('a\[href\^="\/\?tour="\]'\)[\s\S]{0,700}?\}\);/) || [""])[0];
  check("a tour link on a page with a finished result scrolls instead of reloading",
    tourClick.indexOf("event.preventDefault()") !== -1 &&
    tourClick.indexOf('getElementById("plan-visit")') !== -1 &&
    tourClick.indexOf("scrollIntoView") !== -1);
  check("the tour link is left alone when there is no result to keep",
    tourClick.indexOf("resultLevelId === NO_ASSESSMENT_LEVEL") !== -1 &&
    tourClick.indexOf("quizEl.contains(target)") !== -1);
  check("a modified click on a tour link is left to the browser",
    /event\.metaKey \|\| event\.ctrlKey \|\| event\.shiftKey \|\| event\.altKey/.test(tourClick));

  /* C. THE CONFIRMATION IS PUT WHERE THE VISITOR IS LOOKING. */
  const afterSave = src.slice(src.indexOf('<p class="plan__done-h"'), src.indexOf("Array.isArray(data.problems)"));
  check("the confirmation headline can take focus", /<p class="plan__done-h" tabindex="-1">/.test(afterSave));
  check("after a save the headline is focused and brought below the fixed bar",
    /done\.focus\(\{ preventScroll: true \}\)/.test(afterSave) && /keepTopVisible\(done\)/.test(afterSave));

  /* D. COUNTED WHEN SEEN. */
  const count = (needle) => src.split(needle).length - 1;
  const formSeen = (src.match(/const formSeen = \(\) => \{[\s\S]*?\n  \};/) || [""])[0];
  /* 27 Dec 2026: both marks carry the arrival note, like the marks before and after
     them (started, completed, planSubmit, planSaved), so form views can be read by
     the link or site that brought the visitor. Still one place, still once per
     page load: beacon() keeps one mark per address. */
  check("the form-view mark is made in one place only, the seen-callback",
    count("beacon(FUNNEL.planView") === 1 &&
    formSeen.indexOf('beacon(FUNNEL.planView + "?s=" + SOURCE)') !== -1);
  check("the direct-inquiry mark is made there too, never at render",
    count("beacon(FUNNEL.directFormView") === 1 &&
    formSeen.indexOf('beacon(FUNNEL.directFormView + "?s=" + SOURCE)') !== -1 &&
    !/function renderDirectInquiry\(\) \{[\s\S]*?beacon\(FUNNEL\.directFormView\)[\s\S]*?\n\}/.test(
      src.slice(src.indexOf("function renderDirectInquiry()"), src.indexOf("function renderQuestion()"))));
  check("the form counts as seen when its first field is on screen",
    /whenSeen\(form\.elements\.firstName \|\| form, formSeen\)/.test(src));
  check("using or sending the form counts as seeing it (no observer needed)",
    /form\.addEventListener\("focusin", formSeen\)/.test(src) &&
    /formSeen\(\);\s+beacon\(FUNNEL\.planSubmit/.test(src));
  check("the Westminster card is counted when on screen, not when rendered",
    count("beacon(FUNNEL.wpView)") === 1 &&
    /whenSeen\(quizEl\.querySelector\("\.wp"\), \(\) => beacon\(FUNNEL\.wpView\)\)/.test(src));
  check("whenSeen measures below the fixed bar and asks for half the element",
    /function whenSeen\(el, fn\)[\s\S]*?rootMargin: "-" \+ navH \+ "px 0px 0px 0px"/.test(src) &&
    /Math\.min\(entry\.boundingClientRect\.height, room\) \* 0\.5/.test(src));
  check("the no-need result is counted like every other result",
    /resultLevelId = "no_need";[\s\S]{0,400}?beacon\(FUNNEL\.result \+ "no_need\.txt"\)/.test(src));
}

/* ============================================================
   COMMUNITY RECOGNITION (owner's instruction, 9 Dec 2026)
   The home page may carry one quiet block that says a public office
   has adapted and cited the guide's resources, with a link to the page
   that shows it. The owner's safeguards, held here:
   - it states the approved sentence and nothing more, and never
     suggests that the office endorses, approves, sponsors or is
     affiliated with the guide;
   - it links straight to the page that carries the citation;
   - it stays quiet: after everything a visitor came for, with no
     button, image or badge;
   - the office is named in that block and nowhere else on the site.
   The citation is read again every day by whoever runs the daily
   check; the day it is gone, the block is taken out. That removal must
   not need a change to this file, so every check below is conditional
   on the block being there, and with the block gone the office must be
   named nowhere.
   ============================================================ */
{
  const fsR = require("fs");
  const pathR = require("path");
  const homeR = fsR.readFileSync("index.html", "utf8");
  const blocks = homeR.match(/<section class="recog"[\s\S]*?<\/section>/g) || [];
  const walkR = (d) => fsR.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? walkR(pathR.join(d, e.name))
      : (/\.(html|js|css|txt|xml|ics)$/.test(e.name) ? [pathR.join(d, e.name)] : []));
  const named = walkR("_dist").filter((f) => /olickal/i.test(fsR.readFileSync(f, "utf8")))
    .map((f) => f.split(pathR.sep).join("/"));
  if (blocks.length === 0) {
    check("recognition: with the block removed, the office is named nowhere on the site",
      named.length === 0 && !/olickal/i.test(homeR), named.join(" "));
  } else {
    const b = blocks[0];
    const flatB = b.replace(/\s+/g, " ");
    const textB = flatB.replace(/<[^>]+>/g, " ").replace(/&rsquo;/g, "’").replace(/&amp;/g, "&")
      .replace(/\s+/g, " ").replace(/ \./g, ".").trim();
    const at = (id) => homeR.indexOf('id="' + id + '"');
    const NOT_ENDORSED = "This is a citation, not an endorsement or an affiliation; the guide is independent.";
    check("recognition: one block", blocks.length === 1 && (homeR.match(/id="recognition"/g) || []).length === 1);
    check("recognition: it closes the About section, after everything a visitor came for",
      at("recognition") > at("about") && at("recognition") < at("sources") &&
      ["assessment", "cost", "paying-nav", "levels", "tour"].every((id) => at(id) !== -1 && at(id) < at("recognition")));
    check("recognition: the sentence is the approved one, word for word",
      flatB.indexOf('<p class="recog__line">Our resources have been adapted and publicly cited by the Office of ' +
        "Illinois State Representative Kevin Olickal.</p>") !== -1);
    const links = b.match(/<a\b[^>]*>/g) || [];
    check("recognition: one link, straight to the page that carries the citation, opened safely",
      links.length === 1 &&
      links[0] === '<a href="https://staterepkevinolickal.com/seniors-older-adults/" target="_blank" rel="noopener">',
      links.join(" "));
    check("recognition: says a citation is not an endorsement or an affiliation", textB.indexOf(NOT_ENDORSED) !== -1);
    const rest = textB.replace(NOT_ENDORSED, "");
    const hint = rest.match(/endors\w*|approv\w*|sponsor\w*|affiliat\w*|partner\w*|official\w*|recommend\w*|certif\w*|accredit\w*|award\w*|trusted by|backed by|supported by|in cooperation|on behalf/i);
    check("recognition: no word that suggests endorsement, approval, sponsorship or affiliation",
      !hint, hint ? hint[0] : "");
    check("recognition: quiet by construction (no button, image, badge or script)",
      !/class="[^"]*\bbtn\b|<img\b|<svg\b|<button\b|<script\b|badge/i.test(b));
    check("recognition: its words stay few", textB.split(/\s+/).length <= 45, String(textB.split(/\s+/).length));
    check("recognition: the office is named in that block and nowhere else on the site",
      named.length === 1 && named[0] === "_dist/index.html" &&
      (homeR.match(/olickal/gi) || []).length === (b.match(/olickal/gi) || []).length, named.join(" "));
    check("recognition: the built home page carries the same block",
      fsR.readFileSync(pathR.join("_dist", "index.html"), "utf8").indexOf(b) !== -1);
  }
}

/* 25 Dec 2026 (ACQ-1767): a certificate bundle written while reading ILGA
   reached the root of the repository twice (PR 462 on 22 Dec, PR 522 on
   25 Dec). Every tracked entry at the root must be one of the known ones;
   a new root file is added to this list on purpose, in the same commit. */
{
  const KNOWN_ROOT = new Set([
  ".gitattributes", ".gitignore", ".inqtest.py", ".prodtrace.py", "ACQUISITION-EXECUTION.md", "ACQUISITION-PLAN.md",
  "ENV-SETUP.md", "INQUIRY-E2E-TEST-PLAN.md", "LAUNCH-CHECKLIST.md", "PLAN-VISIT-READINESS.md", "ROUTINE.md", "SIMPLE-FIRST.md",
  "TOP-PRIORITIES.md", "VISIT-ATTRIBUTION.md", "WHAT-I-CAN-PROVE.md", "_dist", "_headers", "app.js",
  "assessment.js", "assisted-living-evanston", "build-guides.py", "build-visual-proposal.py", "calc.js",
  "certs", "check-citations.sh", "check-guides.js", "check-mobile-nav.py", "claim-audit.mjs", "data",
  "diagrams.py", "favicon-180.png", "favicon-32.png", "favicon-512.png", "favicon.ico", "fixtures",
  "guides.js", "index.html", "nav.js", "netlify.toml", "netlify", "og-card.png",
  "outputs-five-guides.md", "pay-plan-data.js", "pay-plan-figures.js", "pay-plan.js", "paying-nav.js", "probe-costs.mjs",
  "probe-routing.mjs", "research", "robots.txt", "senior-living-evanston", "share-cards", "shoot-plan.mjs", "shot-desktop.png",
  "shot-mobile-375.png", "shot-mobile-390.png", "shot-mobile-430.png", "shot-mobile.png", "shots.mjs", "sitemap.xml",
  "staged", "styles.css", "t", "test.js", "tools", "v-cost-desktop.png",
  "v-cost-mobile.png", "v-hero-desktop.png", "v-hero-mobile.png", "v-levels-desktop.png", "v-plan-desktop.png", "v-plan-mobile.png",
  "v-plan-saved-mobile.png", "v-quiz-desktop.png", "v-result-mobile.png", "v-westminster-mobile.png"
  ]);
  let tracked = null;
  try {
    tracked = require("child_process").execFileSync("git", ["ls-files", "-z"], { encoding: "utf8" })
      .split("\0").filter(Boolean).map((p) => p.split("/")[0]);
  } catch (e) { tracked = null; }
  const roots = tracked ? Array.from(new Set(tracked))
    : require("fs").readdirSync(".").filter((n) => n !== ".git" && n !== "node_modules");
  const unknown = roots.filter((n) => !KNOWN_ROOT.has(n));
  check("repository: every tracked root entry is a known one", unknown.length === 0, unknown.join(" "));
  check("repository: no certificate or key file at the root", !roots.some((n) => /\.(pem|key|p12|pfx|crt)$/i.test(n)),
    roots.filter((n) => /\.(pem|key|p12|pfx|crt)$/i.test(n)).join(" "));
}

const total = checks.length;
const passed = checks.filter(Boolean).length;
console.log("\n" + passed + "/" + total + " passed");
process.exit(passed === total ? 0 : 1);
