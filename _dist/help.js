/* The request for help finding a community (/help/).
   Sends the choices on the form to /api/find-help and shows the answer that
   comes back. Nothing is stored in the browser. Six counts, each once a page
   (the privacy notice names them): the page opened, the first choice made,
   the email field reached, the button pressed, the request saved, a link or
   number in the answer followed. Each carries the one-word arrival note
   nav.js reads and nothing else: no answer, no address. */
(function () {
  "use strict";
  var form = document.getElementById("help-form");
  if (!form || !window.fetch) { return; }
  var $ = function (id) { return document.getElementById(id); };
  var FIELDS = ["care", "towns", "when", "budget", "pay", "email", "consent"];
  var marked = {};

  function mark(path) {
    if (marked[path]) { return; }
    marked[path] = true;
    try {
      fetch(path + "?s=" + (window.ESCG_NOTE || "direct"),
        { method: "GET", cache: "no-store", keepalive: true })["catch"](function () {});
    } catch (err) { /* counting must never break the page */ }
  }
  mark("/t/help-view.txt");
  function checked(name) {
    return Array.prototype.map.call(form.querySelectorAll('input[name="' + name + '"]:checked'), function (i) { return i.value; });
  }
  function one(name) { return checked(name)[0] || ""; }

  /* ---------- closed: say so before anyone fills it in ---------- */
  /* 2 Jan 2027: the notice's words live here, not in the page, so that a reader that ignores the
     hidden attribute (a text or answer engine) never reads an open page as closed. */
  function close() {
    var box = $("help-closed");
    box.innerHTML = '<h2 class="kind__h">Requests are paused right now</h2>' +
      '<p class="kind__intro">Nothing you enter here would be answered, so the form is closed. The records stay open: ' +
      '<a href="/senior-living-evanston/">the places in Evanston</a> and ' +
      '<a href="/guides/licensed-assisted-living-evanston-idph-list/">the State&rsquo;s own list</a>.</p>';
    form.hidden = true; box.hidden = false;
  }
  fetch("/api/find-help", { cache: "no-store" }).then(function (r) { return r.json(); })
    .then(function (s) { if (s && s.open === false) { close(); } })["catch"](function () { /* the answer to the request will say */ });

  /* ---------- what a link already knows ---------- */
  try {
    var params = new URLSearchParams(window.location.search);
    ["care", "towns"].forEach(function (name) {
      var want = (params.get(name === "towns" ? "town" : name) || "").toLowerCase();
      Array.prototype.forEach.call(form.querySelectorAll('input[name="' + name + '"]'), function (i) {
        if (want && i.value.toLowerCase() === want) { i.checked = true; }
      });
    });
  } catch (err) { /* a plain page is fine */ }

  /* ---------- all the towns ---------- */
  var all = $("all-towns"), towns = form.querySelectorAll('input[name="towns"]');
  function showAll() { all.setAttribute("aria-pressed", String(checked("towns").length === towns.length)); }
  all.addEventListener("click", function () {
    var on = checked("towns").length !== towns.length;
    Array.prototype.forEach.call(towns, function (i) { i.checked = on; });
    showAll(); clear("towns"); mark("/t/help-started.txt");
  });

  /* ---------- problems, beside the question they are about ---------- */
  function clear(name) {
    var e = $("err-" + name); if (e) { e.hidden = true; e.textContent = ""; }
    var b = $("q-" + name); if (b) { b.classList.remove("help__q--bad"); }
    if (name === "email") { $("help-email").removeAttribute("aria-invalid"); }
  }
  function show(problems) {
    var first = null;
    FIELDS.forEach(function (name) {
      clear(name);
      if (!problems[name]) { return; }
      var e = $("err-" + name); e.textContent = problems[name]; e.hidden = false;
      $("q-" + name).classList.add("help__q--bad");
      if (name === "email") { $("help-email").setAttribute("aria-invalid", "true"); }
      first = first || $("q-" + name).querySelector("input, button");
    });
    if (first) { first.focus({ preventScroll: true }); first.closest(".help__q, #q-consent").scrollIntoView({ block: "start", behavior: "instant" }); }
  }
  form.addEventListener("change", function (e) {
    var name = e.target.name || (e.target.id === "help-consent" ? "consent" : "");
    if (name) { clear(name); }
    if (name === "towns") { showAll(); }
    if (e.target.name) { mark("/t/help-started.txt"); }
  });
  $("help-email").addEventListener("input", function () { mark("/t/help-email.txt"); });
  $("answer-body").addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest("a")) { mark("/t/help-out.txt"); }
  });

  function status(text, bad) {
    $("help-status").textContent = text;
    $("help-status").className = "help__status" + (bad ? " help__status--bad" : "");
  }
  function byMail(text) {
    status(text + " You can write to hello@evanstonseniorcareguide.com instead and name the towns, the kind of care, the timing and the monthly range.", true);
  }

  function done(r, email) {
    $("answer-h").textContent = r.answer
      ? (r.answer.count ? "The places that fit" : "What the record shows")
      : "Your request is in";
    $("answer-when").textContent = (r.answer
      ? "This is the whole answer. A short note with the full list attached comes to " + email + " by the end of " + r.dueBy + "."
      : "The answer comes to " + email + " by the end of " + r.dueBy + ": the records for these towns are being read again first.")
      + (r.told ? "" : " One thing did not work: the guide's mailbox was not told. To be sure of the email, write to hello@evanstonseniorcareguide.com and give the reference below.");
    /* The answer is laid out in the order of the emailed list (help-answer.mjs, pageHtml): the
       finding first, a short table with numbers that dial, the three questions, each place's record behind its name,
       the rest folded away. */
    if (r.answer) { $("answer-body").innerHTML = r.answer.html; }
    else { $("answer-body").hidden = true; }
    $("answer-foot").textContent = "Your reference is " + r.reference + ". To add or change something, or to have your request deleted, write to hello@evanstonseniorcareguide.com and give it. In an emergency, call 911.";
    form.hidden = true;
    var box = $("help-answer"); box.hidden = false;
    box.focus({ preventScroll: true }); box.scrollIntoView({ block: "start", behavior: "instant" });
    mark("/t/help-saved.txt");
  }

  /* ---------- pass the page to a brother or sister ----------
     The reader's own share sheet or, where there is none, the clipboard. The message is the same for everyone:
     no answer, no address, no reference. Nothing is sent or counted by this site. */
  var share = $("help-share"), copy = navigator.clipboard && navigator.clipboard.writeText;
  if (share && (navigator.share || copy)) {
    share.hidden = false;
    $("help-share-btn").addEventListener("click", function () {
      var text = "For us to look at together: a free page that lists the State-licensed assisted living and memory care places in Evanston and 16 towns nearby. Choose the towns, the care and a monthly range, and it shows every place that fits, with its phone number and the starting price it prints: https://evanstonseniorcareguide.com/help/?ref=sib-help";
      if (navigator.share) { navigator.share({ title: "For us to look at together", text: text })["catch"](function () {}); return; }
      navigator.clipboard.writeText(text).then(function () { $("help-share-note").textContent = "Copied. Paste it into a message to them."; })["catch"](function () {});
    });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    mark("/t/help-tried.txt");
    var send = $("help-send"), email = $("help-email").value.trim();
    var body = { care: one("care"), towns: checked("towns"), when: one("when"), budget: one("budget"), pay: checked("pay"),
      email: email, followUp: $("help-later").checked, consent: $("help-consent").checked, website: form.elements.website.value };
    var p = {};
    if (!body.care) { p.care = "Choose the kind of care."; }
    if (!body.towns.length) { p.towns = "Choose at least one town."; }
    if (!body.when) { p.when = "Choose when."; }
    if (!body.budget) { p.budget = "Choose a monthly range, or \u201cNot sure\u201d."; }
    if (!body.pay.length) { p.pay = "Choose at least one, or \u201cNot sure\u201d."; }
    if (!/^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>"]{2,}$/.test(email)) { p.email = "Enter the full email address the copy should go to."; }
    if (!body.consent) { p.consent = "Tick the box so that the guide may answer you."; }
    show(p);
    if (Object.keys(p).length) { status("Some answers are missing. They are marked above.", true); return; }
    send.disabled = true; status("Looking at the records\u2026");
    fetch("/api/find-help", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { return { status: r.status, body: j }; }); })
      .then(function (r) {
        send.disabled = false; status("");
        if (r.body.ok) { done(r.body, email); }
        else if (r.body.problems) { show(r.body.problems); status("Some answers are missing. They are marked above.", true); }
        else if (r.body.closed) { close(); }
        else { byMail(r.body.error || "Your request could not be saved."); }
      })["catch"](function () { send.disabled = false; byMail("Your request did not go through, and nothing was saved."); });
  });
})();
