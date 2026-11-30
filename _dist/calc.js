/* calc.js: the care cost calculator on /guides/senior-care-cost-calculator/
   (ESCG worker, project PJ09, 30 Nov 2026; specification in
   research/care-cost-calculator.md on the drafts branch).

   Everything happens in the visitor's browser. Nothing entered is stored,
   sent or counted: no network request, no beacon, no cookie, no storage.
   The yearly figures are not typed here; the page carries them in data-
   attributes that build-guides.py writes from its F block, so the page, the
   cost guides and this script read one definition each. */
(function () {
  "use strict";

  function clamp(v, lo, hi, dflt) {
    var n = parseFloat(v);
    if (!isFinite(n)) return dflt;
    return Math.min(hi, Math.max(lo, n));
  }

  /* The yearly figure for the chosen care, scaled for hours or days where
     the survey states its basis (44 hours a week; 5 days a week). */
  function yearly(kind, base, hours, days) {
    if (kind === "home") return base * hours / 44;
    if (kind === "day") return base * days / 5;
    return base;
  }

  /* First year and total over the years, the total being the yearly figure
     times the sum of (1 + rise)^k for k = 0 .. years - 1, rounded to the
     dollar once, at the end. */
  function estimate(annual, years, risePct) {
    var r = risePct / 100, total = 0;
    for (var k = 0; k < years; k++) total += annual * Math.pow(1 + r, k);
    return { first: Math.round(annual), total: Math.round(total) };
  }

  function money(n) {
    return "$" + String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { yearly: yearly, estimate: estimate, money: money, clamp: clamp };
  }
  if (typeof document === "undefined") return;

  var box = document.getElementById("costCalc");
  if (!box) return;
  var el = function (id) { return document.getElementById(id); };
  var kind = el("calcKind"), years = el("calcYears"), hours = el("calcHours"),
      days = el("calcDays"), rise = el("calcRise"), out = el("calcOut"),
      hoursWrap = el("calcHoursWrap"), daysWrap = el("calcDaysWrap");

  function update() {
    var opt = kind.options[kind.selectedIndex];
    var k = opt.value;
    hoursWrap.hidden = k !== "home";
    daysWrap.hidden = k !== "day";
    var y = Math.round(clamp(years.value, 1, 10, 3));
    var h = clamp(hours.value, 1, 168, 44);
    var d = Math.round(clamp(days.value, 1, 7, 5));
    var p = clamp(rise.value, 0, 15, 0);
    var base = parseFloat(opt.getAttribute("data-annual"));
    var e = estimate(yearly(k, base, h, d), y, p);
    out.textContent = "First year: " + money(e.first) + ". Over " + y +
      (y === 1 ? " year" : " years") + (p > 0 ? " with a " + p + "% yearly increase" : " with no increase") +
      ": " + money(e.total) + ". " + opt.getAttribute("data-basis");
  }

  [kind, years, hours, days, rise].forEach(function (i) {
    i.addEventListener("input", update);
    i.addEventListener("change", update);
  });
  box.hidden = false;
  update();
})();
