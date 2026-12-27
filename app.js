/* ============================================================
   EVANSTON SENIOR CARE GUIDE — PAGE BEHAVIOUR
   One question at a time. No backend. No personal data leaves
   the device — the only thing sent anywhere is an anonymous
   funnel beacon saying "someone reached step N".
   ============================================================ */

/* ---------- FUNNEL MEASUREMENT ------------------------------
   No analytics service, no cookie, no identifier. Each step
   requests a tiny static file in /t/. Those requests show up in
   the host's own server-side analytics as path hits, which is
   how the funnel gets counted without a database.

   What is measured: how many people reached each step.
   What is NOT measured: who they are, or what they answered.   */
const FUNNEL = {
  landed:       "/t/landed.txt",
  started:      "/t/assessment-started.txt",
  q2:           "/t/q2.txt",
  q4:           "/t/q4.txt",
  completed:    "/t/assessment-completed.txt",
  result:       "/t/result-",          // + level id
  tourQuestions:"/t/viewed-tour-questions.txt",
  costs:        "/t/viewed-costs.txt",
  restarted:    "/t/restarted.txt",
  wpView:       "/t/westminster-card-view.txt",
  wpSite:       "/t/westminster-website-click.txt",
  idph:         "/t/state-directory-click.txt",
  planView:     "/t/plan-visit-form-view.txt",
  planSubmit:   "/t/plan-visit-submitted.txt",
  planSaved:    "/t/plan-visit-saved.txt",
  /* Confirmed lead. Fires only after the server read the record
     back out of the store. No query string, so the Observability
     filter is an exact path match. */
  inquirySubmitted: "/t/inquiry-submitted.txt",
  /* The two guide pathways, and opening the form directly. Opening is NOT
     saving: planSaved and inquirySubmitted stay the only beacons that mean
     a record exists. */
  guideAssessment: "/t/guide-choice-assessment.txt",
  guideTour:       "/t/guide-choice-tour.txt",
  directFormView:  "/t/direct-inquiry-form-view.txt",
  /* The third pathway from a guide (Workflow #5): the payment navigator.
     Counted apart from the two above so a reader who came to compare
     funding routes is never mistaken for one who chose the assessment. */
  guidePay:        "/t/guide-choice-pay.txt",
  /* A click on the homepage's free tour-checklist link, tagged with the
     arrival channel. A click, not a completed download, not a person and
     not an inquiry. Once per page load, like every other beacon. */
  checklist:       "/t/checklist-click.txt"
};

/* ---------- WHERE THEY CAME FROM ----------------------------
   One short, sanitised token: the utm_source if there is one,
   otherwise the referring site's hostname, otherwise "direct".
   Appended to the landing beacon as ?s=facebook so the host's own
   logs separate channels.

   Deliberately NOT collected: the full referrer URL, any path, any
   query a visitor arrived with, and anything identifying. A channel
   name is not a person. */
function channel() {
  try {
    const params = new URLSearchParams(window.location.search);
    let raw = params.get("utm_source") || params.get("ref") || "";
    if (!raw && document.referrer) {
      const host = new URL(document.referrer).hostname;
      if (host && host !== window.location.hostname) {
        raw = host.replace(/^www\./, "").split(".")[0];
      }
    }
    const clean = String(raw).toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, 24);
    return clean || "direct";
  } catch (err) {
    return "direct";
  }
}
const SOURCE = channel();

/* ---------- THE CHANNEL SURVIVES THE TOUR CLICK --------------
   "Ask about a tour" and the other homepage pathways are /?... links,
   so following one reloads the page. Without this the new load has no
   ref and a same-site referrer, and a family who arrived from a tagged
   post is counted as "direct" at the form view and the submission.
   Only the same short, sanitised token is carried (never the referrer
   URL or anything personal), only on same-site /? links, only when the
   visitor arrived tagged, and never over a tag the link already has. */
document.addEventListener("click", (event) => {
  if (SOURCE === "direct") return;
  const link = event.target.closest && event.target.closest('a[href^="/?"]');
  if (!link) return;
  try {
    const url = new URL(link.getAttribute("href"), window.location.origin);
    if (url.searchParams.has("ref") || url.searchParams.has("utm_source")) return;
    url.searchParams.set("ref", SOURCE);
    link.setAttribute("href", url.pathname + url.search + url.hash);
  } catch (err) { /* a broken href must never break the click */ }
}, true);

/* ---------- PATHWAY FROM A GUIDE ---------------------------
   Guide pages carry nav.js only, so they cannot render the form or fire a
   beacon. Instead each of the two choices is a plain anchor whose pathway
   rides in the query string, and this reads it on arrival:

     /?from=il-guide#assessment      -> the six questions, unchanged
     /?tour=independent#plan-visit   -> the form, directly

   `tour` doubles as the interest preselect. Both are validated against
   fixed lists; neither is personal, neither is stored, and an unrecognised
   value is simply ignored. */
function param(name) {
  try {
    const raw = new URLSearchParams(window.location.search).get(name) || "";
    return String(raw).toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, 24);
  } catch (err) {
    return "";
  }
}
const FROM_GUIDE = param("from");
const TOUR_PARAM = param("tour");
/* /?pay=guide#paying-nav -> the payment navigator, arrived at from a guide.
   One fixed value, nothing else accepted, nothing stored, nothing rendered
   differently: the hash does the scrolling and the navigator starts at its
   own first question. Only the count changes. */
const PAY_PARAM = param("pay");

const sent = {};
function beacon(path) {
  if (!path || sent[path]) return;          // once per visit, per step
  sent[path] = true;
  try {
    fetch(path, { method: "GET", cache: "no-store", keepalive: true })
      .catch(() => {});
  } catch (err) { /* measurement must never break the page */ }
}

beacon(FUNNEL.landed + "?s=" + SOURCE);

/* ---------- ASSESSMENT -------------------------------------- */
const quizEl = document.getElementById("quiz");
const answers = {};
let step = 0;
/* The care level the assessment landed on, captured at render time so
   the form can send it without asking the visitor to pick it again.
   ONLY the derived level travels — never the six raw answers, which
   still never leave the device. */
let resultLevelId = null;
let startedBeaconSent = false;

/* ---------- WHO IS ANSWERING -------------------------------
   "self" or "parent". Chosen before question one and used for
   WORDING ONLY. It is never passed to assess(), never becomes a
   signal, and never reaches the inquiry payload. Someone exploring
   for themselves is not a different kind of applicant; they are the
   same six answers in the second person. */
let audience = null;

function renderAudience() {
  quizEl.innerHTML = `
    <div class="aud">
      <p class="aud__label">Before the six questions</p>
      <h3 class="aud__h">Who are we thinking about?</h3>
      <p class="aud__p">It changes nothing about the result &mdash; only how
        the questions are worded.</p>
      <div class="opts">
        <button class="opt" data-aud="self">I&rsquo;m exploring options for
          myself</button>
        <button class="opt" data-aud="parent">I&rsquo;m helping a parent or
          someone else</button>
      </div>
    </div>`;
}

function qText(q) {
  return audience === "self" && q.textSelf ? q.textSelf : q.text;
}
function qHelp(q) {
  return audience === "self" && q.helpSelf ? q.helpSelf : q.help;
}

/* The one pronoun pair the result copy needs. */
function them() { return audience === "self" ? "you" : "your parent or loved one"; }
function they() { return audience === "self" ? "you" : "they"; }

/* Sibling share line on the result (ESCG worker ACQ-1044, 15 Dec 2026).
   Families decide with brothers and sisters, some out of state. The button
   opens the device's own share sheet (navigator.share) or, where there is
   none, copies the message to the clipboard. The message holds only the
   name of the level shown on screen and a link to the six questions
   (?ref=sib, the tag guide share lines already use); no answer is in it.
   Nothing is sent, stored or counted by this site: the reader's own app
   sends it, if the reader chooses to. */
const SIB_URL = "https://evanstonseniorcareguide.com/?ref=sib#assessment";
function siblingMessage(levelName) {
  return "The six care questions on Evanston Senior Care Guide pointed to: " +
    levelName + ". Try them yourself (about two minutes, no email asked): " + SIB_URL;
}
function siblingShareLine(levelName) {
  if (!(navigator.share || (navigator.clipboard && navigator.clipboard.writeText))) return "";
  return `<p class="narrow-p remind-line" id="sib-share" data-level="${esc(levelName)}">Deciding with a brother or sister? <button type="button" class="btn btn--quiet" id="sib-share-btn">Send them this result</button> <span id="sib-share-note">It opens your own app or copies a short message; this site sees nothing.</span></p>`;
}
function wireSiblingShare() {
  const btn = document.getElementById("sib-share-btn");
  const box = document.getElementById("sib-share");
  if (!btn || !box) return;
  btn.addEventListener("click", () => {
    const text = siblingMessage(box.getAttribute("data-level") || "");
    const note = document.getElementById("sib-share-note");
    if (navigator.share) {
      navigator.share({ title: "For us to talk over", text: text }).catch(() => {});
    } else if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(() => {
        if (note) note.textContent = "Copied. Paste it into a message to them.";
      }).catch(() => {});
    }
  });
}

function esc(value) {
  return String(value == null ? "" : value).replace(/[&<>"']/g, (c) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}

/* ---------- DIRECT TOUR INQUIRY -----------------------------
   No assessment, and the page says so out loud. careLevel travels as
   "direct", which the endpoint maps to "Assessment not taken" -- never a
   care level, never a recommendation, and never a fabricated answer.

   The same form, the same consent checkbox, the same endpoint, the same
   inbox. Nothing new behind it. */
function renderDirectInquiry() {
  resultLevelId = NO_ASSESSMENT_LEVEL;
  /* A guide's pathway link always carries an interest, so a recognised
     value is what marks the guide pathway. The homepage shortcut carries
     ?tour=form instead: it opens the same form but is not a guide choice,
     so only the form-view count moves. */
  if (INTERESTS.some((o) => o.id === TOUR_PARAM)) beacon(FUNNEL.guideTour);
  /* The form-view mark is no longer made here. Rendering a form is not
     seeing one; wirePlanForm() makes the mark when the first field is on
     screen (corrected 2026-12-09). */
  quizEl.innerHTML = `
    <div class="res">
      <p class="res__label">Asking about a tour</p>
      <h3 class="res__name">No assessment needed</h3>
      <p class="res__summary">You already know what you want to look at, so
        the six questions are skipped entirely. Nothing about care needs is
        assumed or guessed.</p>
      <p class="res__summary">Prefer to work out which level fits first?
        <a href="#" class="direct__take" data-beacon="direct-to-assessment">Take
        the six questions instead</a> &mdash; about two minutes, and it asks
        for no name, no email and no phone number.</p>
      ${COLLECTING ? planFormBlock(NO_ASSESSMENT_LEVEL, null, TOUR_PARAM) : ""}
    </div>`;
  wirePlanForm();
}

function renderQuestion() {
  const q = QUESTIONS[step];
  const pct = Math.round((step / QUESTIONS.length) * 100);

  quizEl.innerHTML = `
    <div class="q__head">
      <p class="q__count">Question ${step + 1} of ${QUESTIONS.length}</p>
      <span class="q__of">${Math.round((step / QUESTIONS.length) * 100)}% complete</span>
    </div>
    <div class="q__bar" role="progressbar" aria-valuemin="0" aria-valuemax="100"
         aria-valuenow="${pct}" aria-label="Assessment progress">
      <div class="q__fill" style="width:${pct}%"></div></div>
    <p class="q__text">${esc(qText(q))}</p>
    <p class="q__help">${esc(qHelp(q))}</p>
    <div class="opts">
      ${q.options.map((o, i) =>
        `<button class="opt" data-i="${i}">${esc(o.label)}</button>`).join("")}
    </div>
    <button class="q__back" type="button">${step > 0
      ? "\u2190 Previous question" : "\u2190 Change who this is about"}</button>
  `;

  if (step === 1) beacon(FUNNEL.q2);
  if (step === 3) beacon(FUNNEL.q4);
  keepTopVisible(quizEl);
}

/* ---------- THE STICKY BAR NEVER HIDES WHAT JUST RENDERED ----------
   On a phone the answer a visitor taps sits low on the screen, so the
   next question or the result renders with its top already scrolled
   under the fixed bar. Nudge the page only when that has happened;
   never scroll otherwise. Page load never reaches this: the audience
   chooser and the direct form render without it. */
function keepTopVisible(el) {
  try {
    const nav = document.getElementById("nav");
    const navH = nav ? nav.getBoundingClientRect().height : 0;
    const top = el.getBoundingClientRect().top;
    if (top < navH + 8) window.scrollBy({ top: top - navH - 16, left: 0 });
  } catch (err) { /* layout queries are best-effort */ }
}

/* ---------- COUNT WHEN SEEN, NOT WHEN RENDERED -------------
   A result page is long. The tour form sits two to three screens below
   the result on a phone and the Westminster card further down again, so
   a mark made when the page RENDERS says "seen" about things nobody has
   scrolled to. A marked end-to-end test on 2026-12-09 showed both marks
   firing the instant a result appeared, which made "form views" a second
   count of results.

   whenSeen() calls back once, the first time at least half of the
   element is on screen BELOW the fixed bar (the bar covers the top of the
   viewport, and something behind it has not been seen either). For an
   element taller than the screen, half of the screen is enough. Where the
   browser has no IntersectionObserver the callback is simply never made
   from here: an honest zero is better than the old over-count, and the
   form has its own backstop (using a field counts as seeing it). */
function whenSeen(el, fn) {
  if (!el || !("IntersectionObserver" in window)) return;
  let navH = 0;
  try {
    const nav = document.getElementById("nav");
    navH = nav ? Math.round(nav.getBoundingClientRect().height) : 0;
  } catch (err) { navH = 0; }
  const io = new IntersectionObserver((entries) => {
    const seen = entries.some((entry) => {
      if (!entry.isIntersecting) return false;
      const room = entry.rootBounds ? entry.rootBounds.height : window.innerHeight;
      const need = Math.min(entry.boundingClientRect.height, room) * 0.5;
      return need > 0 && entry.intersectionRect.height >= need;
    });
    if (!seen) return;
    io.disconnect();
    fn();
  }, { rootMargin: "-" + navH + "px 0px 0px 0px",
       threshold: [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1] });
  io.observe(el);
}

/* ---------- WESTMINSTER PHONE ROUTING -----------------------
   Every number below is transcribed verbatim from Westminster
   Place's own published phone directory on
   presbyterianliving.org/our-locations/westminster-place/contact/
   (re-verified 2026-10-12). Nothing here is inferred, and no
   number is used that they have not published themselves.

     Independent Living Concierge      847-492-2800
     Independent Living Sales          847-570-3310
     Assisted Living & Memory Care     847-866-1615
     Skilled Nursing Admissions        847-492-7780
     General Inquiries                 847-570-3422

   The assessment already knows which team a family needs. Sending
   everyone to the general line means every call starts with a
   transfer, at the exact moment someone has worked up the nerve
   to make it.

   Short-term rehabilitation routes to Skilled Nursing Admissions
   because rehabilitation is delivered in the skilled nursing
   setting. If that is ever wrong, the general line is the safe
   fallback below. */
const WP_LINES = {
  independent: { label: "Independent Living Sales",
                 tel: "8475703310", display: "(847) 570-3310" },
  assisted:    { label: "Assisted Living & Memory Care Sales",
                 tel: "8478661615", display: "(847) 866-1615" },
  memory:      { label: "Assisted Living & Memory Care Sales",
                 tel: "8478661615", display: "(847) 866-1615" },
  skilled:     { label: "Skilled Nursing Admissions",
                 tel: "8474927780", display: "(847) 492-7780" },
  rehab:       { label: "Skilled Nursing Admissions",
                 tel: "8474927780", display: "(847) 492-7780" }
};
const WP_GENERAL = { label: "General Inquiries",
                     tel: "8475703422", display: "(847) 570-3422" };

/* The section of /senior-living-evanston/ for each care level (front-door
   proposal of 25 Dec 2026). */
const HUB_ANCHOR = {
  independent: "independent-living",
  assisted: "assisted-living",
  memory: "memory-care",
  skilled: "nursing-homes",
  rehab: "nursing-homes",
};

function westminsterLine(levelId) {
  return WP_LINES[levelId] || WP_GENERAL;
}

/* ---------- COLLECTION SWITCH ------------------------------
   Collection is ON as of 2026-10-17, on the owner's authorisation,
   after its three preconditions were met: the privacy notice is
   published with a real deletion address, the deletion route is
   proven, and the 180-day purge runs on submission and daily with
   an auditable receipt.

   This flag only decides whether the form RENDERS. The endpoint
   gates independently on PLAN_VISIT_COLLECTION_ENABLED, because a
   hidden form is not a closed door — anyone can still POST. To
   switch collection off again, both must move. */
const COLLECTING = true;

/* ---------- WHAT A VISIT ACTUALLY TELLS YOU -----------------
   The gap this closes: a family finishes the assessment knowing
   their care level and still has no idea what visiting would
   teach them that a website cannot.

   Every line below is OBSERVATIONAL — things you can only learn
   by standing in a building at three in the afternoon. None of it
   is a claim about Westminster Place. It is true of any community,
   which is exactly why it can be written honestly by someone who
   works at one of them.

   The questions are the ones a family would not think to ask, and
   each is answerable by the team the assessment already routes to.

   no_need deliberately has no entry. You do not invite someone to
   tour a care community after telling them nobody needs to move. */
const VISIT_GUIDE = {
  independent: {
    see: [
      "Whether residents chose this or were moved here — ask two of them",
      "Whether the activity calendar on the wall matches what is actually happening",
      "How people talk to each other at lunch, and whether anyone is eating alone"
    ],
    ask: [
      "What happens when someone starts needing help with bathing or medication?",
      "Do they move, and where to?",
      "What is included in the monthly fee, and what gets billed on top?"
    ]
  },
  assisted: {
    see: [
      "How long a call button actually takes — ask a resident, not a staff member",
      "Whether people are dressed and out of their apartments mid-morning",
      "Whether the dining room sounds like conversation or like a television"
    ],
    ask: [
      "What specifically triggers a move to a higher level of care?",
      "Who decides, and is the family part of that conversation?",
      "What is not included in the base rate?"
    ]
  },
  memory: {
    see: [
      "Whether the secured area feels like a home or like a ward",
      "Whether staff redirect gently or correct and argue",
      "What residents are doing at three in the afternoon — the hardest hour of the day"
    ],
    ask: [
      "How many staff are on this floor overnight?",
      "What happens when a resident tries to leave, or asks to go home?",
      "Who receives dementia training, and how often is it refreshed?"
    ]
  },
  skilled: {
    see: [
      "Whether call lights get answered while you are standing there",
      "How the building smells — consistently clean matters more than first impressions",
      "Whether staff know residents by name without checking a chart"
    ],
    ask: [
      "What is the registered-nurse coverage overnight and at weekends?",
      "What is staff turnover in the last year?",
      "How are families told when something changes?"
    ]
  },
  rehab: {
    see: [
      "Whether the therapy gym is busy, or empty with the lights off",
      "Whether discharge planning starts on day one or is left until the end",
      "Whether residents are in street clothes rather than gowns"
    ],
    ask: [
      "How many therapy hours per day, and how many days per week?",
      "What happens if going home turns out not to be safe?",
      "Who co-ordinates with my parent's own doctor?"
    ]
  }
};

function visitBlock(levelId, line) {
  const g = VISIT_GUIDE[levelId];
  if (!g) return "";
  /* Simple first: the heading is the tap row, the lists sit behind it. */
  return `
      <section class="res__block res__block--more visit">
        <details class="more">
          <summary><h4 class="res__h">What a visit would tell you</h4></summary>
          <div class="more-body">
            <p class="visit__lead">Some things no website can answer. These are
              what an hour in the building shows you, wherever you look.</p>

            <p class="visit__sub">Worth watching for</p>
            <ul class="res__list">
              ${g.see.map((l) => `<li>${esc(l)}</li>`).join("")}
            </ul>

            <p class="visit__sub">Worth asking on the visit</p>
            <ul class="res__list">
              ${g.ask.map((l) => `<li>${esc(l)}</li>`).join("")}
            </ul>

            <p class="visit__fine">Take these to any community you visit. They work
              just as well somewhere else.</p>
          </div>
        </details>
      </section>`;
}

/* ---------- ONE PLAIN LINE PER LEVEL --------------------------
   The first thing a result says, in everyday words, before any of the
   careful language below it. Nothing here is scored or decided: these
   are descriptions of settings, the same for everyone who lands on
   them, and the engine in assessment.js is untouched. */
const PLAIN_LEVEL = {
  independent: "An apartment with meals and chores handled. Generally no personal care.",
  assisted: "An apartment with help for daily things — bathing, dressing, medicines.",
  memory: "A secure home with staff trained for dementia. Safety comes first.",
  skilled: "A nursing home, with nurses on duty day and night.",
  rehab: "A few weeks of therapy after a hospital stay, with going home as the goal."
};

/* The interest list mirrors the levels this site already explains, plus an
   honest "not sure". It is NOT a routing instruction: every inquiry reaches
   the same inbox and the owner handles all of them himself. It exists so he
   knows what the person actually wants before he replies. */
/* The one careLevel value that means "no assessment happened". The endpoint
   names it once for the same reason (NO_ASSESSMENT in plan-visit.mjs): the
   copy, the payload and the notification must not be able to disagree about
   which visitors answered the six questions. */
const NO_ASSESSMENT_LEVEL = "direct";

const INTERESTS = [
  { id: "independent", label: "Independent Living" },
  { id: "assisted", label: "Assisted Living" },
  { id: "memory", label: "Memory Care" },
  { id: "skilled", label: "Skilled Nursing" },
  { id: "unsure", label: "Not sure yet" }
];

function interestFor(levelId, variant, override) {
  if (override && INTERESTS.some((o) => o.id === override)) return override;
  if (levelId === "independent") return "independent";
  /* no_need means the answers described no care need at all. Independent
     living is then the only level that fits, so the dropdown offers it
     rather than "not sure". The careLevel field still travels separately
     as no_need, so the notification keeps both facts: what they asked
     about, and what the assessment actually found. */
  if (levelId === "no_need") return "independent";
  if (levelId === "assisted") return "assisted";
  if (levelId === "memory") return "memory";
  if (levelId === "skilled" || levelId === "rehab") return "skilled";
  return "unsure";
}

/* ---------- THE TOUR ROW: SHOWN WHEN ASKED FOR ----------------
   After a result, the card for the one community this guide can pass a
   request to, and the form under it, sit in a row that is closed until
   the visitor opens it. A link to #plan-visit opens it too (openMoreFor
   opens every row a jump lands in), so "Ask about a tour" above the fold
   still arrives at the form in one tap. The card and the form themselves
   are unchanged. A visitor who came by a tour link (?tour=...) asked
   already, and gets the form with no row around it.
   The label names no community. What opens under it does, before anything
   can be sent: the card (name, address, the disclosure) and then the form,
   whose own heading and disclosure say the same when it stands alone. */
function tourRow(inner) {
  return `
      <section class="res__block res__block--more ask" id="ask-tour">
        <details class="more" id="ask-tour-row">
          <summary><h4 class="res__h">Ask about a tour</h4></summary>
          <div class="more-body ask__body">${inner}
          </div>
        </details>
      </section>`;
}

function planFormBlock(levelId, variant, interestOverride) {
  /* "direct" is the one levelId that means no assessment happened, so every
     sentence here that refers to a result has to move with it. Before this,
     a visitor who came straight from a guide was told the dropdown was
     "pre-filled from your result" when they had no result, promised their
     six answers stayed on their device when they never gave six, and told
     the assessment above never asked for their name when there was no
     assessment above. Three sentences about something that never happened. */
  const noAssessment = levelId === NO_ASSESSMENT_LEVEL;
  const chosen = interestFor(levelId, variant, interestOverride);
  const chosenLabel =
    (INTERESTS.filter((o) => o.id === chosen)[0] || {}).label || "";
  /* Only a recognised interest id counts as a pathway link having set the
     dropdown. The homepage shortcut (?tour=form) carries no interest, so
     it gets the "nothing pre-filled" sentence rather than a guide credit. */
  const linkedInterest = Boolean(interestOverride) &&
    INTERESTS.some((o) => o.id === interestOverride);

  /* The honest claim for a pathway link is that the LINK carried the value,
     which is true whether it was clicked in the guide or typed by hand.
     "Because you read the Independent Living guide" would be a guess about
     where someone had been. */
  const interestHint = noAssessment
    ? (linkedInterest && chosenLabel
        ? `Set to ${esc(chosenLabel)} by the guide link you followed &mdash;
           not by an assessment, which you haven&rsquo;t taken. Change it if
           you are looking at something else.`
        : `You haven&rsquo;t taken the assessment, so nothing here was
           pre-filled from a result. Pick whichever fits.`)
    : `Pre-filled from your result. Change it if you are looking at
       something else.`;

  return `
      <section class="res__block plan plan--primary" id="plan-visit">
        <p class="plan__optional">Optional &middot; one community in Evanston</p>
        <h4 class="res__h plan__h">Ask Westminster Place about a tour</h4>

        <p class="plan__contrast">The six questions ask for nothing &mdash; no
          name, no email, no phone number. This form is the other thing: it
          needs your name, one way to reach you, and your tick on the box
          before anything is sent anywhere.</p>

        <p class="plan__lead">Leave your details and I read them myself. If
          you tick the box, I may pass them to Westminster Place so they
          can arrange a tour &mdash; nothing is shared without that tick.
          They decide whether and when a tour happens; this form
          doesn&rsquo;t book anything.</p>

        <p class="plan__disclose">To be specific about who you are writing
          to: I work at Westminster Place. This isn&rsquo;t an official
          Westminster site, I&rsquo;m not paid for referrals, and ${
            noAssessment
              ? "nothing on this site has asked for your name until now"
              : "the assessment above never asked for your name"}.</p>

        <form class="plan__form" id="plan-form" novalidate>
          <div class="plan__row">
            <label class="plan__field">
              <span class="plan__label">First name</span>
              <input type="text" name="firstName" autocomplete="given-name"
                     maxlength="60" required>
            </label>
            <label class="plan__field">
              <span class="plan__label">Last name</span>
              <input type="text" name="lastName" autocomplete="family-name"
                     maxlength="60" required>
            </label>
          </div>

          <div class="plan__row">
            <label class="plan__field">
              <span class="plan__label">Phone number</span>
              <input type="tel" name="phone" autocomplete="tel"
                     maxlength="40" inputmode="tel">
            </label>
            <label class="plan__field">
              <span class="plan__label">Email address</span>
              <input type="email" name="email" autocomplete="email"
                     maxlength="120" inputmode="email">
            </label>
          </div>
          <p class="plan__hint">Give at least one &mdash; whichever you
            actually answer.</p>

          <!-- INSIDE the form, deliberately. It used to render above the
               <form> element and rely on form="plan-form" to be submitted
               at all; without that attribute form.elements.interest is
               undefined and the payload silently falls back to "unsure",
               which is exactly what shipped on 2026-10-26 -- the dropdown
               rendered, preselected correctly, and the chosen value never
               left the page. The attribute fixed it; moving the control
               inside the form removes the way it could break. The
               attribute stays because an explicit association is still
               the thing being relied on, and a gate still asserts it.

               It also sits BELOW the contact fields now: who you are
               first, what you want to see second. That is the order
               people fill a form in, and it lifts the first input a
               screen's worth closer to the top on a phone. -->
          <label class="plan__field plan__field--full">
            <span class="plan__label">What are you interested in seeing?</span>
            <select name="interest" class="plan__select" id="plan-interest"
                    form="plan-form">
              ${INTERESTS.map((o) => `<option value="${o.id}"${
                o.id === chosen ? " selected" : ""
              }>${esc(o.label)}</option>`).join("")}
            </select>
            <span class="plan__hint">${interestHint}</span>
          </label>

          <label class="plan__check">
            <input type="checkbox" name="consent" id="plan-consent" required>
            <span>Send my name, phone, email, what I am interested in, and my
              assessment result if I took the assessment, to the person who
              runs this guide. He reads every inquiry himself and decides how
              to follow up, and he may pass my details to Westminster Place to
              arrange a tour.</span>
          </label>

          <button class="btn btn--primary plan__submit" type="submit">
            Request a tour</button>
          <p class="plan__status" id="plan-status" role="status" aria-live="polite"></p>

          <p class="plan__fine">${noAssessment
            ? `You gave no assessment answers, so there are none to share.`
            : `Your six answers stay on your device &mdash; only the care
               level is shared.`} Details are deleted after 180 days.
            <a href="/privacy.html" class="plan__privacy">Privacy notice</a></p>
        </form>

        <!-- Below the form on purpose. This block ran to roughly 675px on a
             390px viewport, which put the First name field 1199px down an
             844px screen: a thumb crossed 1.4 screens of introduction before
             it could type. The disclosures that change what happens to a
             visitor's data -- who reads it, who it is passed to, the consent
             tick -- all stay above or inside the form. What moved down here
             is the operator's own introduction, which is worth reading and
             changes nothing about the submission. -->
        <div class="plan__who">
          <details class="more">
            <summary><span class="plan__who-h">Who runs this guide</span></summary>
            <div class="more-body">
              <p>I created Evanston Senior Care Guide to help families better
                understand their senior-care options without feeling overwhelmed.
                My goal is to make complicated decisions easier by explaining
                different levels of care, helping families know what questions to
                ask, and giving them a clearer starting point.</p>
              <p>I work in senior living, but this guide is an independent project
                I created to help families make informed decisions.</p>
            </div>
          </details>
        </div>
      </section>`;
}

/* ---------- COST BLOCK ------------------------------------
   One renderer for two cases, because the honest answer is not
   always a number.

   With a figure: the amount, what it measures, the survey it came
   from, and a link to that survey. A median with no provenance
   reads as a price.

   Without one: why there is no figure, and the factors that
   actually drive the cost. No number is invented to fill the
   space — CareScout does not report an Illinois memory-care
   median, so this site does not print one.

   The line under the figure is here rather than in assessment.js: the
   engine names no community, and that gate still holds. */
function costBlock(cost) {
  if (!cost) return "";

  const sourced = Boolean(cost.figure);
  const source = cost.survey
    ? `<p class="res__cost-src">${esc(cost.survey)}
         ${cost.url ? `<a class="res__cost-link" href="${esc(cost.url)}"
           target="_blank" rel="noopener" data-beacon="cost-source">View source</a>` : ""}</p>`
    : "";

  /* Simple first: the figure and what it measures stay in view; the
     survey, the link and the caveats sit behind one tap row. The
     statewide line stays in view with the figure it qualifies. */
  return `
    <div class="res__cost${sourced ? "" : " res__cost--nofig"}">
      <p class="res__cost-label">${esc(cost.label)}</p>
      ${sourced ? `<p class="res__cost-fig">${esc(cost.figure)}<span>${esc(cost.unit)}</span></p>` : ""}
      <p class="res__cost-basis">${esc(cost.basis)}</p>
      <details class="more more--dark">
        <summary>${sourced ? "Where this number comes from" : "Why there is no number here"}</summary>
        <div class="more-body">
          ${source}
          <p class="res__cost-note">${esc(cost.note)}</p>
        </div>
      </details>
      ${sourced ? `<p class="res__cost-wp">Statewide estimates are provided for
        general comparison and do not represent any community&rsquo;s actual
        rates.</p>` : ""}
    </div>`;
}

/* ---------- ENTRY TO THE PAYMENT NAVIGATOR (WORKFLOW #5) ----------
   The one hand-off between the two tools. The derived level rides on the
   link as a data attribute and nothing else does: no answers, no name,
   no storage. "no_need" is not a care level, so it hands over nothing and
   the navigator starts at its own question one. */
function paymentEntry(careLevel) {
  const care = careLevel === "no_need" ? "unsure" : careLevel;
  return '<div class="paynav__entry">' +
    '<p><strong>How could you pay for it?</strong></p>' +
    '<p>Four short questions, none about money, list programs and benefits that may help pay for care, each with the free call that can check it. Nothing about eligibility is assumed' +
    (care === "unsure" ? '.' : ', and your result above is carried over where it fits, so you are not asked again.') + '</p>' +
    '<p><a class="paynav__entry-btn" href="#paying-nav" data-pay-nav-care="' + esc(care) +
    '">See how people pay for it</a></p></div>';
}

function renderResult() {
  const result = assess(answers);
  beacon(FUNNEL.completed + "?s=" + SOURCE);

  if (result.status === "no_need") {
    resultLevelId = "no_need";
    /* Every other result has made this mark since launch and the file
       has always existed; this branch returned before reaching it, so
       the one outcome that describes no need was never counted
       (found 2026-12-09). */
    beacon(FUNNEL.result + "no_need.txt");
    quizEl.innerHTML = `
      <p class="res__label">Your result</p>
      <h3 class="res__name">No significant care needs identified</h3>
      <section class="res__block il" id="independent-living">
        <p class="il__eyebrow">A lifestyle option, not a care recommendation</p>
        <h4 class="il__h">Independent Living</h4>
        <p class="il__lead">A private apartment or cottage.
          <strong>Services vary by community</strong> &mdash; meals,
          housekeeping and transport may sit in the monthly fee, be billed
          separately, or not be offered. It generally does
          <strong>not</strong> include hands-on personal or nursing
          care.</p>
        <p class="il__lead"><strong>Entirely voluntary.</strong> Nothing in
          this assessment recommends it, and nothing here is medical advice
          — people move for the upkeep, not the health.</p>
        <div class="il__acts">
          <a class="btn btn--primary il__btn"
             href="/guides/independent-living-evanston/"
             data-beacon="il-guide">What independent living is</a>
          <a class="btn btn--ghost il__btn" href="#plan-visit"
             data-beacon="il-tour">Ask about an independent living tour</a>
        </div>
      </section>
      
      <p class="res__summary">Nothing in these answers describes a need to move
        ${them()} into a care setting. That is a real answer. Write it down
        with today&rsquo;s date, so that when something changes you can see
        what changed.</p>
      <p class="res__limit">A starting point, not a diagnosis. Come back and
        retake this if anything changes.</p>

      <section class="res__block res__block--more">
        <details class="more">
          <summary><h4 class="res__h">Worth doing anyway</h4></summary>
          <div class="more-body">
            <div class="res__why">
              <p>Have the conversation now, while it is hypothetical. Ask
                ${them()} what they would want. Find out where the important documents are. The
                families who struggle most are the ones deciding all of it inside
                seventy-two hours.</p>
              <p>Looking at a community before you need one is the cheapest version
                of this decision. Nothing obliges you to move.</p>
            </div>

            <p class="visit__sub">Three things worth doing this month</p>
            <ul class="res__list">
              <li>Ask ${them()} what they would want, while it is still
                hypothetical and nobody is under pressure</li>
              <li>Find out where the important documents are kept &mdash; the will,
                the power of attorney, the insurance</li>
              <li>Write down today&rsquo;s date and what you are seeing, so that
                when something changes you can tell what changed</li>
            </ul>
            <p class="visit__fine">Nothing here says anyone needs to move. Come
              back and retake this if that stops being true.</p>
          </div>
        </details>
      </section>

      <section class="res__block">
        ${paymentEntry("unsure")}
      </section>

      ${COLLECTING ? tourRow(`
        <div class="wp">
          <p class="wp__name">Westminster Place</p>
          <p class="wp__meta">3200 Grant Street, Evanston, IL 60201</p>
          <p class="wp__disclosure">
            <strong>Full disclosure:</strong> I work at Westminster Place. I
            independently developed this resource to help families better
            understand senior-care options. This is not an official Westminster
            Place website. Because of my employment relationship, I do not rank
            Westminster Place against other communities.
          </p>
          <p class="wp__disclosure wp__disclosure--sub">
            I receive no referral fees. Your contact information is not shared
            with Westminster Place unless you ask for it to be, by ticking the
            permission box on the form below.
          </p>
        </div>
        ${COLLECTING ? planFormBlock(resultLevelId, null) : ""}`) : ""}

      <div class="res__actions">
        <a class="btn btn--dark" href="#tour" data-beacon="tour">See the tour questions</a>
        <button class="btn btn--line" id="restart" type="button">Start over</button>
      </div>
      <p class="res__fine">${esc(DISCLAIMER)}</p>
    `;
    keepTopVisible(quizEl);
    wireResult();
    return;
  }

  const level = result.level;
  resultLevelId = level.id;
  const line = westminsterLine(level.id);
  /* The by-choice path gets its own beacon so the owner can separate
     "independent living because something is slipping" from "independent
     living because I want less house". Same page, different intent, and
     the two are worth counting apart. */
  const lifestyle = result.variant === "lifestyle";
  beacon(FUNNEL.result + level.id + (lifestyle ? "-by-choice" : "") + ".txt");

  const reasons = (result.reasons || []).map((r) => `
    <li class="why__item">
      <span class="why__q">${esc(r.question)}</span>
      <span class="why__a">&ldquo;${esc(r.answer)}&rdquo;</span>
    </li>`).join("");

  quizEl.innerHTML = `
    <div class="res">
      <p class="res__label">Your starting point</p>
      <h3 class="res__name">${esc(level.name)}</h3>
      <p class="res__plain">${esc(PLAIN_LEVEL[level.id] || "")}</p>
      ${lifestyle ? `
      <p class="res__summary">Nothing in these answers describes a need for
        care. What ${they()} described is wanting less house to look after
        &mdash; a lifestyle decision, not a care decision. Independent living
        is the option built for it.</p>
      <p class="res__summary">A move people make while they are well, on
        their own terms. Nothing here says ${audience === "self"
        ? "you need" : "they need"} help.</p>` : ""}
      <p class="res__limit">A starting point, not a diagnosis. Only a
        professional who has examined ${them()} can decide what is needed.</p>

      <div class="res__next">
        <a class="btn btn--primary res__next-btn" href="#costs"
           data-beacon="costs">See what it costs</a>
        ${COLLECTING ? `
        <a class="btn btn--ghost res__next-btn res__next-tour"
           href="#plan-visit">Ask about a tour</a>` : ""}
        <p class="res__next-sub">Then how people pay for it, and an optional
          tour. <a href="#evaluating" data-beacon="tour">Questions to ask
          when you look at places</a></p>
      </div>

      <section class="res__block res__block--more" id="why-this-result">
        <details class="more" data-open-on-jump>
          <summary><h4 class="res__h">Why this result?</h4></summary>
          <div class="more-body">
            ${lifestyle ? "" : `
            <p class="res__summary">Based on these answers,
              ${esc(level.name.toLowerCase())} may be the level of support worth
              exploring first for ${them()}. ${esc(level.summary)}</p>`}
            <p class="why__lead">These are the answers you gave:</p>
            <ul class="why">${reasons}</ul>
            <p class="why__note">Change any of them and the result may change
              &mdash; that is the whole logic. Nothing else is weighed.</p>
          </div>
        </details>
      </section>

      <section class="res__block res__block--more">
        <details class="more">
          <summary><h4 class="res__h">What this type of care usually provides</h4></summary>
          <div class="more-body">
            <ul class="res__list">
              ${level.looksLike.map((l) => `<li>${esc(l)}</li>`).join("")}
            </ul>
          </div>
        </details>
      </section>

      ${lifestyle ? `
      <section class="res__block il">
        <h4 class="res__h">Before you look at anywhere in particular</h4>
        <p class="il__go"><a href="/guides/independent-living-evanston/"
          data-beacon="il-guide">Read what independent living actually
          is</a> &mdash; what sits in the monthly fee, how it differs from
          licensed assisted living, the questions worth asking on a visit,
          and why no Illinois median figure appears on it.</p>
      </section>` : ""}

      <section class="res__block" id="costs">
        <h4 class="res__h">What ${esc(level.name.toLowerCase())} usually costs</h4>
        ${costBlock(level.cost)}
        ${paymentEntry(level.id)}
      </section>

      ${visitBlock(level.id, line)}

      <section class="res__block local">
        <h4 class="res__h">Considering ${esc(level.name.toLowerCase())} in Evanston?</h4>
        ${/* The result points to this level's section of the page that
             sorts senior living in Evanston by kind of care. */ ""}
        <p class="local__all"><a href="/senior-living-evanston/#${HUB_ANCHOR[level.id] || ""}">Looking
          for ${esc(level.name.toLowerCase())} in Evanston? Start here</a>: where
          the public list is, and what to check before a visit.</p>
      </section>

      ${tourRow(`
        <div class="wp">
          <p class="wp__name">Westminster Place</p>
          <p class="wp__meta">3200 Grant Street, Evanston, IL 60201</p>

          <p class="wp__disclosure">
            <strong>Full disclosure:</strong> I work at Westminster Place. I
            independently developed this resource to help families better
            understand senior-care options. This is not an official Westminster
            Place website. Because of my employment relationship, I do not rank
            Westminster Place against other communities.
          </p>
          <p class="wp__disclosure wp__disclosure--sub">
            I receive no referral fees. Your contact information is not shared
            with Westminster Place unless you ask for it to be, by ticking the
            permission box on the form below.
          </p>

          <details class="more">
            <summary>What happens to an inquiry, and more about Westminster Place</summary>
            <div class="more-body">
              <p class="wp__disclosure wp__disclosure--sub">If you tick that box,
                your details come to me, and I may pass them to Westminster
                Place so they can contact you about a tour. A record is kept
                that your inquiry came through this resource.</p>

              <p class="wp__why">Westminster Place offers several levels of senior
                care on one campus. During a visit, you can ask how the community
                supports residents when their needs change and whether
                transitioning between care settings may be possible.</p>

              <p class="wp__route">They publish a direct line for each team on
                their website. Yours would be <strong>${esc(line.label)}</strong>,
                the one that handles ${esc(level.name.toLowerCase())} &mdash; so a
                call starts in the right place instead of with a transfer. The form
                below is how this guide can pass an inquiry to them.</p>

              <p class="wp__verify">Everything above comes from Westminster
                Place&rsquo;s own published pages. Read what they say about
                themselves at
                <a href="https://www.presbyterianliving.org/our-locations/westminster-place/"
                   rel="noopener" target="_blank" data-beacon="wp-official">their
                official site</a> &mdash; this guide is not it, and does not speak
                for them.</p>
            </div>
          </details>
        </div>

      ${COLLECTING ? planFormBlock(level.id, result.variant) : `
      <section class="res__block plan" id="plan-visit">
        <h4 class="res__h">Interested in touring Westminster Place?</h4>
        <p class="plan__lead">There will be a way here to ask Westminster Place
          Admissions to contact you about a tour. It is not open yet.</p>
        <p class="plan__paused">Rather than collect names and phone numbers
          before the privacy notice, the deletion process and the automatic
          180-day cleanup are finished and working, this is switched off.
          Nothing is being collected, and nothing can be submitted &mdash; the
          server refuses it.</p>
        <p class="plan__paused">Call the number above in the meantime. That
          line goes straight to the team for
          ${esc(level.name.toLowerCase())}.</p>
        <p class="plan__paused">Everything above is unaffected. Your assessment
          answers never left this device either way.</p>
      </section>`}`)}

      <section class="res__block res__block--more" id="evaluating">
        <details class="more" data-open-on-jump>
          <summary><h4 class="res__h">Questions to ask when evaluating options</h4></summary>
          <div class="more-body">
            <ul class="res__list">
              ${level.nextSteps.map((l) => `<li>${esc(l)}</li>`).join("")}
            </ul>
          </div>
        </details>
      </section>

      <section class="res__block">
        <h4 class="res__h">Compare other communities yourself</h4>
        <p class="wp__compare">
          <a data-beacon="idph" rel="noopener" target="_blank"
             href="/guides/check-illinois-inspection-records/">How to check any
          community&rsquo;s inspection record</a> &mdash; where each kind of
          record is kept, and what to ask to see on a visit. Use it on
          every community you consider.
        </p>
      </section>

      <div class="res__actions">
        <button class="btn btn--line" id="restart" type="button">Retake assessment</button>
        <a class="btn btn--quiet" href="#tour" data-beacon="tour">See the full tour checklist</a>
      </div>

      <p class="narrow-p remind-line">Not deciding yet? Add one reminder for Monday, 11 January, to your own calendar: <a href="/downloads/remind-me-january.ics" download="Senior-Care-Reminder-January.ics">download the calendar file</a> or <a href="https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=Senior+care+to-do%3A+print+the+tour+checklist+and+choose+places+to+visit&amp;dates=20270111%2F20270112&amp;details=Your+reminder+from+Evanston+Senior+Care+Guide.+To+do%3A+1.+Print+the+free+tour+checklist.+2.+Choose+the+places+you+want+to+see.+3.+Book+the+visits.+Checklist+and+guides%3A+https%3A%2F%2Fevanstonseniorcareguide.com%2F%3Fref%3Dcal-jan%23tour" rel="noopener" target="_blank">add it to Google Calendar</a>. It links back to the free tour checklist and asks for no name, email or phone number.</p>

      ${siblingShareLine(level.name)}

      <p class="res__fine">${esc(DISCLAIMER)} This is not a diagnosis, and it
        does not guarantee placement or insurance coverage.</p>
    </div>
  `;
  keepTopVisible(quizEl);
  wireResult();
}

function wireResult() {
  /* "Seeing the Westminster Place card" is what the privacy notice says
     is counted, so it is counted when the card is on screen. It used to
     be marked as each matched result rendered, with the card a long
     scroll below. Since the card sits in a row that opens when asked
     for, the mark is made only for a visitor who opened it. */
  whenSeen(quizEl.querySelector(".wp"), () => beacon(FUNNEL.wpView));
  /* A result drawn again while the address still points at the form
     (Back or Forward after "Ask about a tour") shows the form. */
  if (window.location.hash === "#plan-visit" || window.location.hash === "#ask-tour") {
    const tourRowEl = quizEl.querySelector("#ask-tour-row");
    if (tourRowEl) tourRowEl.open = true;
  }
  wireSiblingShare();
  const restart = document.getElementById("restart");
  if (restart) {
    restart.addEventListener("click", () => {
      Object.keys(answers).forEach((k) => delete answers[k]);
      step = 0;
      beacon(FUNNEL.restarted);
      audience = null;
      renderAudience();
      rewindAssessHistory();
      document.getElementById("assessment").scrollIntoView({ block: "start" });
    });
  }
  wirePlanForm();
}

/* ---------- PLAN YOUR VISIT ---------------------------------
   The one place on this site that sends anything identifiable
   anywhere. It posts to /api/plan-visit, which generates the
   submission ID and the timestamp on the server — a time this
   visitor cannot set — and stores the record before replying.

   Note what is NOT in the payload: no answers, no care level, no
   health information. The object below is built field by field
   from the form, never from the `answers` object, and the server
   refuses the request outright if an assessment field ever shows
   up in it. */
function wirePlanForm() {
  const form = document.getElementById("plan-form");
  if (!form) return;

  /* A form view is the FORM ON SCREEN, not the form in the page. Until
     2026-12-09 this mark was made here unconditionally, so every finished
     assessment counted as a form view although the form starts about
     three phone screens below the result. It is made once, the first time
     half of the first field is visible below the fixed bar. Using a field
     or sending the form makes it too, so the order form view -> submitted
     -> saved holds even where the observer is missing.
     A visitor who came by a tour link also gets the direct-inquiry mark,
     at the same moment and for the same reason. */
  const direct = resultLevelId === NO_ASSESSMENT_LEVEL;
  const formSeen = () => {
    if (direct) beacon(FUNNEL.directFormView + "?s=" + SOURCE);
    beacon(FUNNEL.planView + "?s=" + SOURCE);
  };
  whenSeen(form.elements.firstName || form, formSeen);
  form.addEventListener("focusin", formSeen);

  const status = document.getElementById("plan-status");
  const button = form.querySelector(".plan__submit");

  const say = (text, kind) => {
    status.textContent = text;
    status.className = "plan__status" + (kind ? " plan__status--" + kind : "");
  };

  const markable = ["firstName", "lastName", "phone", "email", "consent"]
    .map((name) => form.elements[name]).filter(Boolean);
  const markInvalid = (list) => {
    markable.forEach((el) => {
      if (list.indexOf(el) !== -1) {
        el.setAttribute("aria-invalid", "true");
        el.setAttribute("aria-describedby", "plan-status");
      } else {
        el.removeAttribute("aria-invalid");
        el.removeAttribute("aria-describedby");
      }
    });
  };
  /* Clear a field's mark as soon as it is filled. Phone and email are one
     requirement, so filling either clears both. */
  form.addEventListener("input", (event) => {
    const el = event.target;
    if (!el || el.getAttribute("aria-invalid") !== "true") return;
    const filled = el.type === "checkbox" ? el.checked : String(el.value || "").trim();
    if (!filled) return;
    const group = (el.name === "phone" || el.name === "email")
      ? [form.elements.phone, form.elements.email] : [el];
    group.forEach((g) => {
      g.removeAttribute("aria-invalid");
      g.removeAttribute("aria-describedby");
    });
  });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (button.disabled) return;

    const value = (name) => {
      const el = form.elements[name];
      return el ? String(el.value || "").trim() : "";
    };

    const payload = {
      firstName: value("firstName"),
      lastName: value("lastName"),
      email: value("email"),
      phone: value("phone"),
      consent: form.elements.consent.checked,
      /* The derived care level only — one of six fixed identifiers,
         captured when the result rendered. The server validates it
         against that list and refuses anything else, so this can
         never become a free-text channel. Nothing the visitor
         clicked during the six questions appears in this object, and
         none of it is transmitted. */
      careLevel: resultLevelId,
      interest: (form.elements.interest || {}).value || "unsure"
    };

    /* Say the same things the server says, before the round trip,
       so a correctable mistake is corrected immediately. */
    const local = [];
    if (!payload.firstName) local.push("Add a first name.");
    if (!payload.lastName) local.push("Add a last name.");
    if (!payload.email && !payload.phone) {
      local.push("Add a phone number or an email address.");
    }
    if (!payload.consent) {
      local.push("Tick the box to give permission to send your details.");
    }
    /* Mark what is missing and move focus to the first of it. The message
       renders below the button, so on a 390x844 phone it landed off-screen
       and a tap on an incomplete form looked like it did nothing
       (checked 2026-11-16). Focusing the first missing control brings it
       into view, and aria-invalid lets the style show every missing one. */
    const missing = [];
    if (!payload.firstName) missing.push(form.elements.firstName);
    if (!payload.lastName) missing.push(form.elements.lastName);
    if (!payload.email && !payload.phone) {
      missing.push(form.elements.phone, form.elements.email);
    }
    if (!payload.consent) missing.push(form.elements.consent);
    markInvalid(missing);
    if (local.length) {
      say(local.join(" "), "error");
      const first = missing[0];
      if (first) {
        first.focus({ preventScroll: true });
        first.scrollIntoView({ block: "center" });
      }
      return;
    }

    button.disabled = true;
    say("Saving…");
    formSeen();
    beacon(FUNNEL.planSubmit + "?s=" + SOURCE);

    try {
      const res = await fetch("/api/plan-visit", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(payload)
      });
      const data = await res.json().catch(() => ({}));

      if (res.ok && data.ok) {
        beacon(FUNNEL.planSaved + "?s=" + SOURCE);
        /* The confirmed-lead event. Reached only when the server has
           already written AND read the record back, so it cannot fire
           on a validation error, a rejected payload or a store
           failure. beacon() is idempotent per page load, and the form
           is replaced by the confirmation below, so a second submission
           needs a fresh page and a fresh record anyway. The stored
           records remain the authoritative count. */
        beacon(FUNNEL.inquirySubmitted);
        /* The lead paragraph asks them to save the visit. Once they
           have, it is asking for something already done, so it goes. */
        const lead = document.querySelector(".plan__lead");
        if (lead) lead.remove();
        form.innerHTML = `
          <p class="plan__done-h" tabindex="-1">Your interest has been recorded.</p>
          <p class="plan__done">Thanks. Your details have been saved with the
            date and time you asked. This does not schedule an appointment with
            Westminster Place and does not guarantee a tour. I read every
            inquiry myself and decide how to follow up. If I pass your details
            to Westminster Place, they decide whether and when to contact you,
            and this guide cannot promise it. If you would rather contact
            Westminster Place yourself, their official website lists how.</p>
          <p class="plan__ref">Recorded ${esc(new Date(data.receivedAt).toLocaleString())}
            &middot; reference <code>${esc(data.submissionId)}</code></p>
          <p class="plan__done-fine">If someone from Westminster Place gets in
            touch, deal with them in the normal way. Keep the reference number
            above for your records.</p>
          <p class="plan__done-fine plan__done-next">For any visit you make, to
            any community: <a href="#tour">the free tour checklist</a> and
            <a href="#evaluating">the questions to ask when evaluating
            options</a> are on this page.</p>`;
        /* The confirmation replaces a form that is taller than it is, and
           the visitor has just pressed a button at the BOTTOM of that
           form. On a 390x844 phone the headline landed 236px above the
           visible screen: the request was saved and the page looked as
           if nothing had happened except a reference number appearing
           (measured 2026-12-09). Bring the headline to the top of the
           screen, below the fixed bar, and move focus to it so a screen
           reader announces it -- the live region that would have done so
           was inside the form that has just been replaced. */
        const done = form.querySelector(".plan__done-h");
        if (done) {
          try { done.focus({ preventScroll: true }); } catch (err) { /* moving focus is optional; the scroll below is not */ }
          keepTopVisible(done);
        }
        return;
      }

      if (Array.isArray(data.problems) && data.problems.length) {
        say(data.problems.join(" "), "error");
      } else {
        say(data.error || "That did not save. Nothing was stored. Please try again.",
          "error");
      }
    } catch (err) {
      say("That did not save — the connection failed, and nothing was stored. Please try again.",
        "error");
    }
    button.disabled = false;
  });
}

quizEl.addEventListener("click", (event) => {
  if (event.target.closest(".direct__take")) {
    event.preventDefault();
    renderAudience();
    return;
  }
  const aud = event.target.closest("[data-aud]");
  if (aud) {
    audience = aud.getAttribute("data-aud");
    beacon("/t/audience-" + audience + ".txt");
    step = 0;
    renderQuestion();
    pushAssessStep(0);
    return;
  }
  const opt = event.target.closest(".opt");
  if (opt) {
    if (!startedBeaconSent) { beacon(FUNNEL.started + "?s=" + SOURCE); startedBeaconSent = true; }
    answers[QUESTIONS[step].id] = Number(opt.dataset.i);
    step += 1;
    if (step >= QUESTIONS.length) { renderResult(); pushAssessStep("result"); }
    else { renderQuestion(); pushAssessStep(step); }
    return;
  }
  if (event.target.closest(".q__back") && onTopAssessEntry()) {
    /* Same move as the phone's Back button, so the two never disagree. */
    history.back();
    return;
  }
  if (event.target.closest(".q__back") && step === 0) {
    renderAudience();
    return;
  }
  if (event.target.closest(".q__back")) {
    step = Math.max(0, step - 1);
    renderQuestion();
  }
});

/* ---------- THE PHONE'S BACK BUTTON STAYS IN THE QUESTIONS ----------
   Found 2026-12-03 on a phone: answering two questions and pressing the
   browser's Back left the site and the answers were gone. Many people
   press Back first (W3C, Making Content Usable for People with Cognitive
   and Learning Disabilities, pattern "Let Users Go Back").

   Each step of the assessment now adds one entry to this tab's history,
   holding ONLY the step number: never an answer, never the audience,
   never the care level. The answers stay where they always were, in this
   page's memory, and are gone when the page is closed. The address does
   not change (no hash), so nothing new is sent or counted. Back steps to
   the previous question with the earlier answers kept; from question one
   it returns to "Who are we thinking about?"; one more Back leaves the
   page as before. */
let assessPushed = false;
let assessBaseHref = "";
/* How many of this page's own entries sit above the one it started on
   (esgI on each entry), so that "Start over" can return to it in one
   move instead of leaving up to seven entries where Back changes nothing. */
let assessIndex = 0;
let assessRewinding = false;
/* 10 Dec 2026 (pull request 256, review): the tour form sits inside the
   result, so drawing the result again empties it. What a visitor has
   typed into its text boxes and its one list is kept HERE, in this page's
   memory only, while Back or Forward shows another step, and put back
   when the result is drawn again. Nothing is stored or sent, and the
   consent box is never kept: after a redraw it is unticked and the
   visitor ticks it again. */
let keptTourValues = null;

function pushAssessStep(at) {
  if (!window.history || typeof history.pushState !== "function") return;
  try {
    if (!assessPushed) { assessBaseHref = window.location.href; assessIndex = 0; }
    assessIndex += 1;
    history.pushState({ esgAssess: at, esgI: assessIndex }, "");
    assessPushed = true;
  } catch (err) { /* no history support: the in-page buttons still work */ }
}

/* The step on screen, in the same terms as the history entries. */
function shownAssessView() {
  if (quizEl.querySelector("#plan-form") || quizEl.querySelector("#restart")) return "result";
  if (quizEl.querySelector(".aud")) return "audience";
  return step;
}

function keepTourValues() {
  const form = quizEl.querySelector("#plan-form");
  if (!form) return;
  const kept = {};
  document.querySelectorAll('#plan-form input, #plan-form select, #plan-form textarea, [form="plan-form"]').forEach((el) => {
    if (!el.name || el.type === "checkbox" || el.type === "radio" ||
        el.type === "hidden" || el.type === "submit" || el.type === "button") return;
    if (el.value) kept[el.name] = el.value;
  });
  keptTourValues = Object.keys(kept).length ? kept : null;
}

function restoreTourValues() {
  if (!keptTourValues || !quizEl.querySelector("#plan-form")) return;
  /* What was typed is put back into a form the visitor can see. */
  const tourRowEl = quizEl.querySelector("#ask-tour-row");
  if (tourRowEl) tourRowEl.open = true;
  document.querySelectorAll('#plan-form input, #plan-form select, #plan-form textarea, [form="plan-form"]').forEach((el) => {
    if (!el.name || el.type === "checkbox" || el.type === "radio" ||
        el.type === "hidden" || el.type === "submit" || el.type === "button") return;
    if (Object.prototype.hasOwnProperty.call(keptTourValues, el.name) && !el.value) {
      el.value = keptTourValues[el.name];
    }
  });
}

/* A #section link (Ask about a tour, the tour questions) adds an entry of
   the browser's own with no state. It is marked as belonging to the step
   on screen, so that Back from it to that step changes nothing. */
window.addEventListener("hashchange", () => {
  if (!assessPushed || history.state) return;
  try {
    assessIndex += 1;
    history.replaceState({ esgAssess: shownAssessView(), esgI: assessIndex }, "");
  } catch (err) { /* leave the entry as it is */ }
});

/* "Start over": return to the entry the page started on, in one move. */
function rewindAssessHistory() {
  const st = window.history && history.state;
  const depth = st && typeof st.esgI === "number" ? st.esgI : 0;
  keptTourValues = null;
  if (!assessPushed || depth < 1) return;
  assessRewinding = true;
  assessIndex = 0;
  history.go(-depth);
}

function onTopAssessEntry() {
  const st = window.history && history.state;
  return assessPushed && !!st && st.esgAssess === step;
}

function answeredCount() {
  let n = 0;
  while (n < QUESTIONS.length && answers[QUESTIONS[n].id] !== undefined) n += 1;
  return n;
}

window.addEventListener("popstate", (event) => {
  if (!assessPushed) return;
  if (assessRewinding) {
    /* The move "Start over" asked for: the questions are already on screen. */
    assessRewinding = false;
    assessIndex = 0;
    return;
  }
  const at = event.state && event.state.esgAssess;
  assessIndex = (event.state && typeof event.state.esgI === "number") ? event.state.esgI : 0;
  /* Never draw again what is already on screen: coming back from a
     #section entry to the step being shown changes nothing. */
  const shown = shownAssessView();
  if ((at === undefined || at === null) && assessBaseHref === window.location.href && shown === "audience") return;
  if (at !== undefined && at !== null && at === shown) return;
  if (shown === "result") keepTourValues();
  if (at === "audience") { step = 0; renderAudience(); return; }
  if (at === undefined || at === null) {
    /* An entry that is not ours (a #section link visited in between)
       is left to the browser. */
    if (window.location.href !== assessBaseHref) return;
    /* Back past question one: the audience question, answers kept. */
    step = 0;
    renderAudience();
    return;
  }
  if (!audience) { renderAudience(); return; }
  const done = answeredCount();
  if (at === "result") {
    if (done >= QUESTIONS.length) { renderResult(); restoreTourValues(); return; }
    step = done;
  } else {
    step = Math.min(Number(at) || 0, done);
  }
  renderQuestion();
});

/* A guide sent them here. Either path is the EXISTING one; the only new
   thing is which of the two opens first. */
if (PAY_PARAM === "guide") beacon(FUNNEL.guidePay);
if (TOUR_PARAM) {
  renderDirectInquiry();
} else {
  if (FROM_GUIDE) beacon(FUNNEL.guideAssessment);
  renderAudience();
}

/* ---------- A TOUR LINK NEVER THROWS A RESULT AWAY -----------
   "Ask about a tour" in the hero and in the tour section are /?tour=...
   links: they reload the page into the form with no assessment. That is
   right for someone who has not answered the six questions. For someone
   who has just finished them it silently discarded the result, and the
   inquiry then reached the owner marked "assessment not taken" -- from a
   person who had taken it (found 2026-12-09).

   When a result with its form is on this page, the link opens the row
   the form sits in and scrolls to that form instead of reloading. The result, the care level that travels
   with the inquiry and the pre-filled interest all stay as they are.
   A modified click (new tab, new window) is left to the browser. */
document.addEventListener("click", (event) => {
  const link = event.target.closest && event.target.closest('a[href^="/?tour="]');
  if (!link) return;
  if (event.defaultPrevented || event.button !== 0 ||
      event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  if (!resultLevelId || resultLevelId === NO_ASSESSMENT_LEVEL) return;
  const target = document.getElementById("plan-visit");
  if (!target || !quizEl.contains(target)) return;
  event.preventDefault();
  openMoreFor("plan-visit");
  target.scrollIntoView({ block: "start" });
});

/* ---------- SECTION BEACONS + REVEAL ------------------------ */
document.addEventListener("click", (event) => {
  const link = event.target.closest("[data-beacon]");
  if (!link) return;
  const which = link.dataset.beacon;
  if (which === "hero-cta") beacon(FUNNEL.started + "?s=" + SOURCE);
  if (which === "tour") beacon(FUNNEL.tourQuestions + "?s=" + SOURCE);
  if (which === "costs") beacon(FUNNEL.costs);
  if (which === "wp-official") beacon(FUNNEL.wpSite + "?s=" + SOURCE);
  if (which === "idph") beacon(FUNNEL.idph);
  if (which === "checklist") beacon(FUNNEL.checklist + "?s=" + SOURCE);
});

/* ---------- "MORE" ROWS OPEN WHEN A LINK LANDS INSIDE THEM --------
   Reference material sits inside <details> so each screen reads short.
   A link to #tour or #evaluating must still show what it points at, so
   a jump opens the row it lands in, or the row the target carries with
   data-open-on-jump. Nothing is measured here and nothing is stored. */
function openMoreFor(id) {
  const target = id ? document.getElementById(id) : null;
  if (!target) return;
  let row = target.closest("details");
  while (row) {
    row.open = true;
    row = row.parentElement ? row.parentElement.closest("details") : null;
  }
  const opened = target.querySelector("details[data-open-on-jump]");
  target.querySelectorAll("details[data-open-on-jump]").forEach((d) => { d.open = true; });
  if (opened) bringIntoView(target, opened);
}
/* 10 Dec 2026: a jump to #tour opened the twelve questions but left them
   under the bottom of the screen, because the checklist, the reminder and
   the tour line sit between the heading and the row (first question at
   931px on an 800px desktop, 861px on an 844px phone). When the opened row
   would not show its first lines, the page settles on the row itself, just
   under the sticky bar; when it fits, the heading stays in view as before.
   It runs after the browser's own jump, which it then replaces. */
function bringIntoView(target, row) {
  if (document.readyState !== "complete") {
    window.addEventListener("load", () => bringIntoView(target, row), { once: true });
    return;
  }
  setTimeout(() => {
    const nav = document.getElementById("nav");
    const navH = nav ? nav.getBoundingClientRect().height : 0;
    const rowTop = row.getBoundingClientRect().top + window.scrollY;
    const targetTop = target.getBoundingClientRect().top + window.scrollY;
    const room = window.innerHeight - navH - 14;
    if (rowTop - targetTop + 140 <= room) return;
    window.scrollTo({ top: Math.max(0, rowTop - navH - 14) });
  }, 0);
}
document.addEventListener("click", (event) => {
  const link = event.target.closest('a[href^="#"]');
  if (!link) return;
  openMoreFor(link.getAttribute("href").slice(1));
});
window.addEventListener("hashchange", () => openMoreFor(window.location.hash.slice(1)));
openMoreFor(window.location.hash.slice(1));

if ("IntersectionObserver" in window) {
  /* Reveal the content blocks, and count the two sections that
     indicate real reading rather than a bounce. */
  const reveals = document.querySelectorAll(".level, .cost, .aside, .asks li");
  reveals.forEach((el) => el.classList.add("reveal"));

  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("in");
      io.unobserve(entry.target);
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
  reveals.forEach((el) => io.observe(el));

  const sections = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      if (entry.target.id === "cost") beacon(FUNNEL.costs);
      if (entry.target.id === "tour") beacon(FUNNEL.tourQuestions + "?s=" + SOURCE);
      sections.unobserve(entry.target);
    });
  }, { threshold: 0.3 });
  ["cost", "tour"].forEach((id) => {
    const el = document.getElementById(id);
    if (el) sections.observe(el);
  });
}


/* ---------- NAVIGATION BEHAVIOUR ----------------------------
   Two cheap signals of a real product: the bar knows when it is
   floating, and the hairline shows how much is left to read.
   Both are passive, both respect reduced-motion.              */
(function navChrome() {
  const nav = document.getElementById("nav");
  const bar = document.getElementById("navProgress");
  if (!nav) return;

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let ticking = false;

  function update() {
    ticking = false;
    const y = window.scrollY || document.documentElement.scrollTop;
    nav.classList.toggle("is-stuck", y > 8);
    if (bar && !reduced) {
      const doc = document.documentElement;
      const max = doc.scrollHeight - doc.clientHeight;
      bar.style.width = max > 0 ? ((y / max) * 100).toFixed(2) + "%" : "0%";
    }
  }

  window.addEventListener("scroll", () => {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(update);
  }, { passive: true });

  update();
})();
