/* PAY PLAN, stage 2 of 3, part 2: the screens. It replaces the old
   five-card payment navigator in the same place (#paying-nav-widget).
   Brief: ops/proposals/pay-plan-brief-2026-12-12.md (version 2) on the
   ops/operator-state branch.

   Four questions, none about money: the kind of help, marriage, military
   service, and what the person already has. Nothing is typed (no input
   element at all: every answer is a button). The answers live only in this
   script's memory: no storage, no cookie, nothing in the address, and no
   request carries them. The only requests are the two beacons below,
   unchanged from the old tool except for one parameter: ?s=<arrival
   channel>, the same short sanitised token app.js adds to its own funnel
   beacons (a channel name such as fb-evsk-0107-pay or "direct", never an
   answer, the referrer URL or anything about the visitor).

   The plan itself comes from pay-plan.js (a pure function) reading
   pay-plan-data.js and the F figures (pay-plan-figures.js, written by
   build-guides.py from its F block). This file only draws it.

   It never reads or writes the assessment. A care type arrives only as the
   id on the result's entry link; "Not sure" is always a complete answer.
   No link or button here leads to the tour-request form. */
(function (root) {
  "use strict";

  /* Literal paths, not built at runtime: build-guides.py's write_beacons()
     reads these string literals and creates the matching file in /t/ on
     the next build, so a beacon can never fire at a 404. */
  const BEACONS = Object.freeze({
    "pay-nav-started":   "/t/pay-nav-started.txt",
    "pay-nav-completed": "/t/pay-nav-completed.txt"
  });

  /* The assessment's care levels, mapped to the tool's first question.
     Independent living is housing, not care, and "no_need" is no level:
     both start at question one with nothing assumed. */
  const FROM_ASSESSMENT = Object.freeze({
    assisted: "assisted", memory: "memory", skilled: "nursing", rehab: "rehab",
    independent: null, unsure: null, no_need: null
  });

  const PART_LABELS = Object.freeze([
    ["what", "What it is"],
    ["fit", "Why it may fit you"],
    ["helps", "How it helps pay for care"],
    ["worth", "What it could be worth"],
    ["qualifies", "Who qualifies, and the limits"],
    ["start", "How to start"]
  ]);

  function esc(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function telHref(phone) {
    const digits = String(phone || "").replace(/[^0-9]/g, "");
    return digits.length >= 10 ? "tel:" + digits : "";
  }
  function phoneLink(phone) {
    if (!phone) return "";
    const href = telHref(phone);
    return href ? '<a class="paynav__tel" href="' + href + '">' + esc(phone) + '</a>' : esc(phone);
  }
  function guideLink(href, text) {
    if (!href) return "";
    return '<a href="' + esc(href) + '">' + esc(text || "Our guide") + '</a>';
  }
  function officialLink(href) {
    if (!href) return "";
    return '<a href="' + esc(href) + '" rel="noopener" target="_blank">The official page' +
      '<span class="paynav__ext" aria-hidden="true"> &#8599;</span><span class="paynav__sr"> (opens in a new tab)</span></a>';
  }

  function emptyAnswers() { return { care: null, married: null, service: null, has: [] }; }

  /* ---------- pure renderers (also used by tools/test_paying_nav.js) ---------- */

  function renderQuestion(data, step, answers) {
    const q = data.questions[step];
    const total = data.questions.length;
    let carried = "";
    if (step > 0 && answers.care) {
      const c = data.questions[0].choices.find((x) => x.id === answers.care);
      if (c) carried = '<p class="paynav__carried">Kind of help: <strong>' + esc(c.label) +
        '</strong> <button type="button" class="paynav__change" data-pay-change>Change</button></p>';
    }
    const picked = q.multi ? (answers[q.id] || []) : [answers[q.id]];
    const choices = q.choices.map((c) => {
      const on = picked.includes(c.id);
      return '<button type="button" class="paynav__choice' + (on ? " is-selected" : "") +
        '" data-pay-value="' + esc(c.id) + '" aria-pressed="' + (on ? "true" : "false") + '">' +
        '<span class="paynav__choice-label">' + esc(c.label) + '</span></button>';
    }).join("");
    return '<p class="paynav__progress">Question ' + (step + 1) + ' of ' + total + '</p>' +
      carried +
      '<h3 class="paynav__question" tabindex="-1">' + esc(q.ask) + '</h3>' +
      '<p class="paynav__hint">Why we ask: ' + esc(q.why_asked) +
      (q.multi ? ' Tick as many as apply, then press Next.' : '') + '</p>' +
      '<div class="paynav__choices"' + (q.multi ? ' role="group" aria-label="' + esc(q.ask) + '"' : '') + '>' + choices + '</div>' +
      '<div class="paynav__actions">' +
      (q.multi ? '<button type="button" class="paynav__next" data-pay-next>Next: see the plan</button>' : '') +
      (step > 0 ? '<button type="button" class="paynav__back" data-pay-back>&larr; Back</button>' : '') +
      '</div>' +
      '<p class="paynav__fine">These answers stay on this device and are not sent anywhere. Nothing here asks about money.</p>';
  }

  function renderResource(r, data) {
    const isOpen = r.tag === data.tags.open;
    const tag = '<span class="paynav__tag paynav__tag--' + (isOpen ? "open" : "lines") + '">' + esc(r.tag) + '</span>';
    const local = r.local ? '<p class="paynav__local">' + esc(r.local) + '</p>' : "";
    const parts = PART_LABELS.map(([k, label]) => {
      const text = k === "fit" ? r.fit : r.parts[k];
      return '<div class="paynav__part" data-part="' + k + '"><h5>' + label + '</h5><p>' + esc(text) + '</p></div>';
    }).join("");
    const links = [guideLink(r.guide, "Our guide"), officialLink(r.official)].filter(Boolean).join("");
    return '<details class="more paynav__res"' + (r.open ? " open" : "") + ' data-res="' + esc(r.id) + '">' +
      '<summary><span class="paynav__res-title">' + esc(r.name) + '</span>' +
      '<span class="paynav__gist">' + esc(r.gist) + '</span>' + tag + '</summary>' +
      '<div class="more-body">' + local + parts +
      (links ? '<p class="paynav__links">' + links + '</p>' : '') + '</div></details>' +
      /* Round 2, R3(a): on paper nobody can tap. A closed option prints its
         "How to start" under its name and gist (print only). */
      '<p class="paynav__print-start" data-print-start="' + esc(r.id) + '"><strong>How to start:</strong> ' + esc(r.parts.start) +
      /* Reader check of e71b74f, P1: the paper names the guide's address. */
      (r.guide ? ' Our guide: ' + esc(data.print.site + r.guide) : '') + '</p>';
  }

  /* M3: a call says what it can check and, when several doors share the
     line, whom to ask for about which options. The first call is shown in
     full; later calls are rows that open, with name and number visible. */
  function renderCall(c, first) {
    const have = (c.have || []).length
      ? '<p class="paynav__have-line"><strong>Have at hand:</strong> ' + c.have.map((h, i) => esc(i ? h.charAt(0).toLowerCase() + h.slice(1) : h)).join("; ") + '.</p>' : "";
    /* One line per door behind the line when several share it (whom to
       ask for, about which options); otherwise one "can check" line. */
    const n = (c.checks || []).length;
    const checks = (c.ask_for || []).length
      ? '<p class="paynav__checks"><strong>This call can check ' + n + (n === 1 ? ' option' : ' options') + ' here. Ask for:</strong></p><ul class="paynav__ask-for">' + c.ask_for.map((a) =>
        '<li><strong>' + esc(a.who) + '</strong>' + (a.about.length ? ', about ' + a.about.map(esc).join("; ") : '') + '</li>').join("") + '</ul>'
      : (n ? '<p class="paynav__checks"><strong>This call can check:</strong> ' + c.checks.map(esc).join("; ") + '.</p>' : "");
    const askFor = "";
    const phone = c.phone ? '<p class="paynav__phone">' + phoneLink(c.phone) + (c.phone_note ? ' <span class="paynav__phone-note">' + esc(c.phone_note) + '</span>' : '') + '</p>' : '';
    const body = (first ? phone : (c.phone_note ? '<p class="paynav__phone-note">' + esc(c.phone_note) + '</p>' : '')) +
      checks + ((c.ask_for || []).length ? '' : '<p>' + esc(c.does) + '</p>') + askFor +
      (c.say ? '<p class="paynav__say-h">What to say</p><p class="paynav__say">&ldquo;' + esc(c.say) + '&rdquo;</p>' : '') +
      have +
      '<p class="paynav__links">' + [guideLink(c.guide, "Our guide"), officialLink(c.official)].filter(Boolean).join("") + '</p>';
    if (first) return '<li class="paynav__call paynav__call--first" data-call="' + esc(c.id) + '"><h5>' + esc(c.name) + '</h5>' + body + '</li>';
    return '<li class="paynav__call paynav__call--later" data-call="' + esc(c.id) + '"><details class="more paynav__call-row">' +
      '<summary><span class="paynav__res-title">' + esc(c.name) + '</span>' +
      (c.phone ? '<span class="paynav__phone">' + phoneLink(c.phone) + '</span>' : '') + '</summary>' +
      '<div class="more-body">' + body + '</div></details></li>';
  }

  function renderPlan(data, plan) {
    const calls = plan.calls.map((c, i) => renderCall(c, i === 0)).join("");
    const groups = plan.groups.map((g) =>
      '<section class="paynav__group" data-group="' + esc(g.id) + '"><h4>' + esc(g.title) + '</h4>' +
      g.resources.map((r) => renderResource(r, data)).join("") + '</section>').join("");
    const li = (arr, fn) => arr.length ? '<ul class="paynav__list">' + arr.map(fn).join("") + '</ul>' : "";
    const also = plan.also.length ? '<details class="more paynav__aside" data-block="also"><summary>Also worth asking about (' + plan.also.length + ')</summary><div class="more-body">' +
      li(plan.also, (a) => '<li>' + esc(a.text) + ' ' + [guideLink(a.guide, "Our guide"), officialLink(a.official)].filter(Boolean).join(" ") + '</li>') + '</div></details>' : "";
    /* M2: short lists that are not a next step are closed rows that open. */
    const together = plan.together.length ? '<details class="more paynav__aside" data-block="together"><summary>What can be used together (' + plan.together.length + ')</summary><div class="more-body">' +
      li(plan.together, (p) => '<li>' + esc(p.text) + '</li>') + '</div></details>' : "";
    const cautions = '<section class="paynav__block" data-block="cautions"><h4>Before you sign or pay anyone</h4>' +
      li(plan.cautions.concat([{ text: plan.outside_tool, guide: null, outside: true }]), (c) => '<li' + (c.outside ? ' class="paynav__outside"' : '') + '>' + esc(c.text) + (c.guide ? ' ' + guideLink(c.guide, "Our guide") : '') + '</li>') + '</section>';
    const wnp = plan.will_not_pay.length ? '<details class="more paynav__aside" data-block="will-not-pay"><summary>What will not pay (' + plan.will_not_pay.length + ')</summary><div class="more-body">' +
      li(plan.will_not_pay, (w) => '<li>' + esc(w.text) + (w.guide ? ' ' + guideLink(w.guide, "Our guide") : '') + '</li>') + '</div></details>' : "";
    const dispute = plan.dispute ? '<details class="more paynav__aside" data-block="dispute"><summary>' + esc(plan.dispute.title) + '</summary><div class="more-body">' +
      '<p><strong>' + esc(plan.dispute.name) + '</strong></p>' +
      (plan.dispute.phone ? '<p class="paynav__phone">' + phoneLink(plan.dispute.phone) + '</p>' : '') +
      (plan.dispute.phone_note ? '<p class="paynav__phone-note">' + esc(plan.dispute.phone_note) + '</p>' : '') +
      '<p>' + esc(plan.dispute.does) + '</p><p class="paynav__links">' + [guideLink(plan.dispute.guide, "Our guide"), officialLink(plan.dispute.official)].filter(Boolean).join("") + '</p></div></details>' : "";
    const aside = plan.set_aside.length ? '<details class="more paynav__aside" data-block="set-aside"><summary>Set aside for now (' + plan.set_aside.length + ')</summary><div class="more-body">' +
      li(plan.set_aside, (s) => '<li><strong>' + esc(s.title) + '</strong> ' + esc(s.why) + ' What would change it: ' + esc(s.changes) + '</li>') + '</div></details>' : "";
    const sheet = '<section class="paynav__worksheet" data-block="worksheet"><h4>' + esc(data.print.worksheet_title) + ' (optional)</h4>' +
      '<p>For your own use, on paper. Nothing here is sent anywhere.</p><table>' +
      data.print.worksheet_rows.map((r) => '<tr><th scope="row">' + esc(r) + '</th><td></td></tr>').join("") + '</table></section>';
    return '<p class="paynav__progress">Your plan</p>' +
      '<h3 class="paynav__question" tabindex="-1">' + esc(plan.headline) + '</h3>' +
      (plan.context ? '<p class="paynav__context">' + esc(plan.context) + '</p>' : '') +
      (plan.narrow ? '<p class="paynav__carried paynav__narrow">' + esc(plan.narrow) + ' <button type="button" class="paynav__change" data-pay-change>Change</button></p>' : '') +
      '<section class="paynav__block" data-block="calls"><h4>Start with a free call</h4>' +
      (plan.first_use ? '<p class="paynav__first-use">' + esc(plan.first_use) + '</p>' : '') +
      '<ol class="paynav__calls">' + calls + '</ol>' +
      '</section>' +
      sheet +
      '<section class="paynav__block" data-block="options"><h4 class="paynav__options-h">Your options, by kind of help</h4>' + groups + '</section>' +
      also + cautions + together + wnp + dispute + aside +
      '<div class="paynav__actions">' +
      '<button type="button" class="paynav__print" data-pay-print>Print this plan</button>' +
      '<button type="button" class="paynav__back" data-pay-back>&larr; Back</button>' +
      '<button type="button" class="paynav__restart" data-pay-restart>Start again</button></div>' +
      data.print.footer.map((f) => '<p class="paynav__fine">' + esc(f) + '</p>').join("") +
      /* P1: on paper, where the site and its pages are. */
      '<p class="paynav__print-site">' + esc(data.print.site_line) + '</p>';
  }

  /* ---------- the live widget ---------- */
  let widget = null, step = 0, answers = emptyAnswers();
  const emitted = {};

  /* The arrival channel, read exactly the way app.js's channel() reads it
     (13 Dec 2026, tracking fix): utm_source or ref from the address, else
     the first label of an outside referrer's host, sanitised to at most
     24 of [a-z0-9-]; "direct" otherwise. Read at the moment of the beacon,
     never stored. Without it the tool's starts could not be told apart by
     the post or email that brought the family. */
  function channel(w) {
    try {
      const params = new URLSearchParams(w.location.search);
      let raw = params.get("utm_source") || params.get("ref") || "";
      if (!raw && w.document && w.document.referrer) {
        const host = new URL(w.document.referrer).hostname;
        if (host && host !== w.location.hostname) {
          raw = host.replace(/^www\./, "").split(".")[0];
        }
      }
      const clean = String(raw).toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, 24);
      return clean || "direct";
    } catch (err) {
      return "direct";
    }
  }
  function beaconUrl(name, w) {
    const base = BEACONS[name];
    return base ? base + "?s=" + channel(w) : null;
  }

  function beacon(name) {
    const path = beaconUrl(name, root);
    if (!path || emitted[name]) return;
    emitted[name] = true;
    if (root && typeof root.fetch === "function") {
      try { root.fetch(path, {cache:"no-store",keepalive:true}).catch(() => {}); }
      catch (e) { /* analytics never blocks the tool */ }
    }
  }
  function deps() {
    return root && root.PAY_PLAN && root.PAY_PLAN_BUILD && root.PAY_PLAN_F
      ? { data: root.PAY_PLAN, build: root.PAY_PLAN_BUILD.buildPlan, F: root.PAY_PLAN_F } : null;
  }
  function render(moveFocus) {
    if (!widget) return;
    const d = deps();
    if (!d) return;
    if (step < d.data.questions.length) widget.innerHTML = renderQuestion(d.data, step, answers);
    else widget.innerHTML = renderPlan(d.data, d.build(d.data, d.F, answers));
    /* Focus the new heading only after the visitor did something; on page
       load the widget just appears. */
    if (!moveFocus) return;
    const heading = widget.querySelector(".paynav__question");
    if (!heading) return;
    try { heading.focus({preventScroll:true}); } catch (e) { heading.focus(); }
    keepHeadingVisible(heading);
  }
  function keepHeadingVisible(heading) {
    try {
      const nav = root.document.querySelector("nav");
      const navH = nav ? nav.getBoundingClientRect().height : 0;
      const first = (widget && widget.firstElementChild) || heading;
      const top = Math.min(first.getBoundingClientRect().top, heading.getBoundingClientRect().top);
      if (top < navH + 8) root.scrollBy({top: top - navH - 16, left: 0, behavior: "instant"});
    } catch (e) { /* layout queries are best-effort */ }
  }
  function normalizeCare(level) {
    return Object.prototype.hasOwnProperty.call(FROM_ASSESSMENT, level) ? FROM_ASSESSMENT[level] : null;
  }
  function start(level) {
    if (!widget && root && root.document) widget = root.document.getElementById("paying-nav-widget");
    if (!widget || !deps()) return false;
    answers = emptyAnswers();
    answers.care = normalizeCare(level);
    step = answers.care ? 1 : 0;
    beacon("pay-nav-started"); // also for starts from the assessment result
    render(true);
    return true;
  }
  /* Round 2, R3: the printed plan stands on its own. The calls, the first
     option and the short lists ("Also worth asking about", "What can be used
     together", "What will not pay", the dispute row) print open; every other
     option prints its row with its "How to start"; what the visitor had
     opened prints in full; "Set aside for now" is left off (styles.css).
     preparePrint returns a function that puts back what the visitor had
     open; tools/test_pay_plan_layout.mjs prints through it. */
  const PRINT_OPEN = ["also", "together", "will-not-pay", "dispute"];
  function preparePrint(w) {
    const all = Array.from(w.querySelectorAll("details"));
    const was = all.map((x) => x.open);
    all.forEach((x) => {
      if (x.classList.contains("paynav__call-row") || PRINT_OPEN.includes(x.getAttribute("data-block"))) x.open = true;
    });
    const firstRes = w.querySelector("details.paynav__res");
    if (firstRes) firstRes.open = true;
    root.document.body.classList.add("paynav-printing");
    return function restore() {
      root.document.body.classList.remove("paynav-printing");
      all.forEach((x, i) => { x.open = was[i]; });
    };
  }
  function printPlan() {
    const restore = preparePrint(widget);
    try { root.print(); } catch (e) { /* printing is best-effort */ }
    restore();
  }
  function onClick(event) {
    const d = deps();
    if (!d) return;
    const qs = d.data.questions;
    const choice = event.target.closest("[data-pay-value]");
    if (choice && step < qs.length) {
      const q = qs[step];
      const value = choice.getAttribute("data-pay-value");
      if (!q.choices.some((c) => c.id === value)) return;
      beacon("pay-nav-started");
      if (q.multi) {
        let list = (answers[q.id] || []).slice();
        if (list.includes(value)) list = list.filter((x) => x !== value);
        else if (value === "unsure") list = ["unsure"];
        else {
          list = list.filter((x) => x !== "unsure");
          if (list.length < (q.max_ticks || 6)) list.push(value);
        }
        answers[q.id] = list;
        render(false);
        const again = widget.querySelector('[data-pay-value="' + value + '"]');
        if (again) again.focus();
        return;
      }
      answers[q.id] = value;
      step += 1;
      if (step >= qs.length) beacon("pay-nav-completed");
      render(true);
    } else if (event.target.closest("[data-pay-next]")) {
      step = qs.length;
      beacon("pay-nav-completed");
      render(true);
    } else if (event.target.closest("[data-pay-back]")) {
      step = Math.max(0, step - 1);
      render(true);
    } else if (event.target.closest("[data-pay-change]")) {
      step = 0;
      render(true);
    } else if (event.target.closest("[data-pay-restart]")) {
      answers = emptyAnswers();
      step = 0;
      render(true);
    } else if (event.target.closest("[data-pay-print]")) {
      printPlan();
    }
  }
  function init() {
    if (!root || !root.document) return false;
    widget = root.document.getElementById("paying-nav-widget");
    if (!widget || !deps()) return false;
    answers = emptyAnswers();
    step = 0;
    render(false);
    widget.addEventListener("click", onClick);
    root.document.addEventListener("click", function (event) {
      const link = event.target.closest("[data-pay-nav-care]");
      if (!link) return;
      event.preventDefault();
      start(link.getAttribute("data-pay-nav-care"));
      /* Setting the hash scrolls only when it changes; the second visit
         from the same result page needs the explicit scroll. */
      root.location.hash = "paying-nav";
      const section = root.document.getElementById("paying-nav");
      if (section && typeof section.scrollIntoView === "function") section.scrollIntoView({block:"start"});
    });
    return true;
  }

  const api = { renderQuestion, renderPlan, renderResource, normalizeCare, start, init, preparePrint,
    BEACONS, FROM_ASSESSMENT, PART_LABELS, channel, beaconUrl };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  if (root && root.document) { root.PaymentNavigator = api; init(); }
})(typeof window !== "undefined" ? window : null);
