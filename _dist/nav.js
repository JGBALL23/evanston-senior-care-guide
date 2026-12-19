/* ============================================================
   nav.js — the mobile menu
   Below 880px, styles.css hides every nav link except the CTA
   (".nav__links > a:not(.nav__cta) { display: none }"). On a phone
   that left a logo and a "Start" button, and no way to reach the
   articles at all. This restores them behind a visible Menu button.
   One file, loaded by the homepage AND every generated guide page,
   so the behaviour can never drift between them.
   ============================================================ */
(function () {
  "use strict";

  var toggle = document.getElementById("navToggle");
  var menu = document.getElementById("navMenu");
  if (!toggle || !menu) { return; }

  function setOpen(open) {
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    if (open) {
      menu.removeAttribute("hidden");
    } else {
      menu.setAttribute("hidden", "");
    }
  }

  function isOpen() {
    return toggle.getAttribute("aria-expanded") === "true";
  }

  toggle.addEventListener("click", function (e) {
    e.preventDefault();
    e.stopPropagation();
    setOpen(!isOpen());
  });

  /* tapping a destination closes the menu before the page moves */
  menu.addEventListener("click", function (e) {
    var t = e.target;
    while (t && t !== menu) {
      if (t.tagName === "A") { setOpen(false); return; }
      t = t.parentNode;
    }
  });

  /* tapping anywhere else closes it */
  document.addEventListener("click", function (e) {
    if (!isOpen()) { return; }
    if (menu.contains(e.target) || toggle.contains(e.target)) { return; }
    setOpen(false);
  });

  /* Escape closes it and gives focus back, so a keyboard user is
     never stranded inside a panel they cannot see */
  document.addEventListener("keydown", function (e) {
    if ((e.key === "Escape" || e.keyCode === 27) && isOpen()) {
      setOpen(false);
      toggle.focus();
    }
  });

  /* rotating to landscape must not leave a phone menu open over a
     desktop layout */
  window.addEventListener("resize", function () {
    if (window.innerWidth > 880 && isOpen()) { setOpen(false); }
  });

  setOpen(false);
})();

/* ---------- THE CHANNEL SURVIVES A CLICK FROM A GUIDE ----------
   Guide pages load this file only, so they fire no beacon. A family
   who lands on a guide from a tagged link (a referral email, a post,
   or search) and taps "Ask about a tour here" reloads the homepage with
   no ref and a same-site referrer, and the landing, form and submission
   are all counted as "direct". This carries the SAME short, sanitised
   token app.js would compute (utm_source, else ref, else the external
   referrer's host name; never a path, query or anything personal) onto
   same-site links to the homepage and to other guides.
   Guide pages and the /assisted-living-evanston/ search landing page
   only: on the homepage "/#..." links are same-page jumps, and app.js
   handles its own /? links. A link that already carries a
   tag is left alone, and a broken href never breaks the click.
   12 Dec 2026 (ESCG worker, review PR): ONE EXCEPTION. Nine guides put a
   page tag on the "6 questions" line under the short answer
   (/?ref=g-<guide>#assessment, build-guides.py ANSWER_NEXT). When the
   visitor arrived through a TAGGED link (ref or utm_source: a post, an
   email, a listing), that page tag hid the arrival tag on the most visible
   step, so the per-tag tour-path read counted the step under g-<guide>.
   Such a visitor's own tag now replaces a g- tag; a search or other
   referrer arrival and a direct visit keep the g- tag as before. */
(function () {
  "use strict";
  var LANDINGS = ["/guides/", "/assisted-living-evanston/"];
  function isLanding(p) {
    for (var i = 0; i < LANDINGS.length; i++) {
      if (p.indexOf(LANDINGS[i]) === 0) { return true; }
    }
    return false;
  }
  if (!isLanding(window.location.pathname)) { return; }

  var TAGGED = false;
  function token() {
    try {
      var params = new URLSearchParams(window.location.search);
      var raw = params.get("utm_source") || params.get("ref") || "";
      TAGGED = !!raw;
      if (!raw && document.referrer) {
        var host = new URL(document.referrer).hostname;
        if (host && host !== window.location.hostname) {
          raw = host.replace(/^www\./, "").split(".")[0];
        }
      }
      return String(raw).toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, 24);
    } catch (err) {
      return "";
    }
  }
  var SOURCE = token();
  if (!SOURCE || SOURCE === "direct") { return; }

  document.addEventListener("click", function (e) {
    var t = e.target;
    while (t && t.tagName !== "A") { t = t.parentNode; }
    if (!t) { return; }
    var href = t.getAttribute("href") || "";
    if (href.charAt(0) !== "/" || href.charAt(1) === "/") { return; }
    try {
      var url = new URL(href, window.location.origin);
      if (url.pathname !== "/" && !isLanding(url.pathname)) { return; }
      var own = url.searchParams.get("ref") || "";
      var pageTag = TAGGED && /^g-/.test(own) && !url.searchParams.has("utm_source");
      if (!pageTag && (url.searchParams.has("ref") || url.searchParams.has("utm_source"))) { return; }
      url.searchParams.set("ref", SOURCE);
      t.setAttribute("href", url.pathname + url.search + url.hash);
    } catch (err) { /* a broken href must never break the click */ }
  }, true);
})();

/* Optional email question. Keep all composition in the visitor's mail app.
   Do not include the URL, assessment answers or any tracking parameters. */
(function () {
  "use strict";
  var nav = document.querySelector("nav.nav");
  if (!nav || document.getElementById("guide-question")) return;
  var address = "evanstonseniorcareguide@gmail.com";
  var box = document.createElement("details");
  box.id = "guide-question";
  box.innerHTML = [
    '<summary>Ask a question <span aria-hidden="true">+</span></summary>',
    '<div class="ask-panel">',
    '<p><strong>What would you like to know?</strong><br>Ask about costs, comparing communities or where to start. No tour required.</p>',
    '<p>Your email goes to Joseph at Evanston Senior Care Guide. He replies by email. Please leave out names of people receiving care, medical details and documents. For general questions only, never emergencies.</p>',
    '<a class="ask-compose">Open email app &#8599;</a>',
    '<p>Prefer webmail? Email <span class="ask-address"></span></p>',
    '</div>'
  ].join("");
  box.querySelector(".ask-address").textContent = address;
  box.querySelector("a").href = "mailto:" + address + "?subject=" +
    encodeURIComponent("ESCG question");
  if (navigator.clipboard && navigator.clipboard.writeText) {
    var copy = document.createElement("button");
    copy.type = "button";
    copy.textContent = "Copy email address";
    var status = document.createElement("span");
    status.setAttribute("role", "status");
    copy.addEventListener("click", function () {
      navigator.clipboard.writeText(address).then(function () {
        status.textContent = " Address copied.";
      }, function () {
        status.textContent = " Select the address above to copy it.";
      });
    });
    box.lastElementChild.append(copy, status);
  }
  var sheet = document.createElement("style");
  sheet.textContent = [
    "#guide-question{background:var(--paper-warm,#f5f0e8);color:#16242a;text-align:center;font-size:1rem;line-height:1.5;border-bottom:1px solid #e6e0d5}",
    "#guide-question summary{cursor:pointer;list-style:none;display:inline-flex;align-items:center;gap:.7em;min-height:46px;font-weight:650;color:#783823;padding:0 1em}",
    "#guide-question summary::-webkit-details-marker{display:none}",
    "#guide-question summary span{font-size:1.3em}",
    "#guide-question[open] summary span{transform:rotate(45deg)}",
    "#guide-question :focus-visible{outline:3px solid #16574f;outline-offset:-3px}",
    "#guide-question .ask-panel{max-width:36rem;margin:auto;text-align:left;padding:.5rem 1rem 1.25rem;overflow-wrap:anywhere}",
    "#guide-question p{margin:0 0 .9rem}",
    "#guide-question .ask-address{user-select:all}",
    "#guide-question .ask-compose{display:inline-block;padding:.75rem 1rem;background:#16242a;color:white;border-radius:.55rem;margin-bottom:1rem;text-decoration:underline}",
    "#guide-question .ask-compose:focus-visible{outline-color:white}",
    "#guide-question button{font:inherit;min-height:44px;cursor:pointer;border:1px solid currentColor;color:#783823;background:white;border-radius:.55rem;padding:.4rem .8rem}",
    "@media print{#guide-question{display:none}}"
  ].join("\n");
  document.head.appendChild(sheet);
  nav.insertAdjacentElement("afterend", box);
})();
