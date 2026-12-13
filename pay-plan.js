/* PAY PLAN: the plan builder (stage 2 of 3, part 1: the logic).
   A pure function from the family's four answers to a plan object. It
   reads pay-plan-data.js and the F figures; it renders nothing, stores
   nothing and sends nothing. Stage 2, part 2 draws the plan on the page.

   Answers: { care: id, married: id, service: id, has: [ids] }. A missing
   answer, "unsure" or "rather_not" never rules a resource out. */
(function (root) {
  "use strict";

  const NEUTRAL = new Set(["unsure", "rather_not"]);

  function given(answers, key) {
    const v = answers ? answers[key] : undefined;
    if (v === undefined || v === null) return null;
    if (Array.isArray(v)) {
      const real = v.filter((x) => !NEUTRAL.has(x));
      return real.length ? real : null;
    }
    return NEUTRAL.has(v) ? null : [v];
  }

  /* Every key of `rule` that the family answered must hold one of its
     answers. Unanswered or neutral keys pass. */
  function matches(rule, answers) {
    for (const key of Object.keys(rule || {})) {
      const g = given(answers, key);
      if (!g) continue;
      if (!g.some((x) => rule[key].includes(x))) return false;
    }
    return true;
  }

  /* A set-aside rule applies only to what the family actually said. */
  function ruledOut(when, answers) {
    const keys = Object.keys(when || {});
    if (!keys.length) return false;
    return keys.every((key) => {
      const g = given(answers, key);
      return !!g && g.some((x) => when[key].includes(x));
    });
  }

  function fill(text, F) {
    if (typeof text !== "string") return text;
    return text.replace(/\{F:([A-Za-z0-9_]+)\}/g, (m, k) => {
      if (!(k in F)) throw new Error("pay-plan: unknown figure " + k);
      return F[k];
    });
  }

  function label(data, qid, cid) {
    const q = data.questions.find((x) => x.id === qid);
    const c = q && q.choices.find((x) => x.id === cid);
    return c ? c.label : cid;
  }

  /* "Why it may fit you": the family's own answers, named. */
  function fitLine(data, res, answers) {
    const bits = [];
    for (const f of res.fit || []) {
      if (f.startsWith("has:")) {
        const id = f.slice(4);
        const g = given(answers, "has");
        if (g && g.includes(id)) { const l = label(data, "has", id); bits.push("ticked " + (/^(A |Life )/.test(l) ? l.charAt(0).toLowerCase() + l.slice(1) : l)); }
      } else {
        const g = given(answers, f);
        if (!g) continue;
        if (f === "care") bits.push("chose " + label(data, "care", g[0]).toLowerCase());
        else if (f === "service") bits.push(g[0] === "self" ? "said the person served" : g[0] === "spouse" ? "said their husband or wife served" : "answered the service question");
        else if (f === "married") bits.push(g[0] === "spouse_home" ? "said a husband or wife will stay at home" : g[0] === "both_need" ? "said both need care" : "said the person is not married");
      }
    }
    if (!bits.length) return "Worth checking whatever the answers: nothing you chose rules it out.";
    return "You " + bits.join(" and ") + ".";
  }

  const COST_CONTEXT = {
    assisted: { key: "al_median", text: "Assisted living in Illinois: a median of {F:al_median} a month (CareScout Cost of Care Survey, 2025)." },
    memory: { key: "al_median", text: "Assisted living in Illinois, before any memory care charge: a median of {F:al_median} a month (CareScout Cost of Care Survey, 2025)." },
    nursing: { key: "nh_semi", text: "A nursing home in Illinois: a median of {F:nh_semi} a month for a shared room (CareScout Cost of Care Survey, 2025)." },
    home: { key: "inhome_hourly", text: "Help at home in Illinois: a median of {F:inhome_hourly} an hour (CareScout Cost of Care Survey, 2025)." },
    adult_day: { key: "adult_day_daily", text: "Adult day in Illinois: a median of {F:adult_day_daily} a day (CareScout Cost of Care Survey, 2025)." },
    rehab: { key: "snf_coins", text: "Rehabilitation in a skilled nursing facility under Original Medicare in 2026: $0 a day for days 1 to 20 after the Part A deductible, then {F:snf_coins} a day for days 21 to 100; from day 101, all costs." }
  };

  function buildPlan(data, F, answers) {
    answers = answers || {};
    const groupOrder = data.groups.map((g) => g.id);
    const asideRules = data.set_aside || [];
    const main = [];
    const aside = [];
    const ordered = data.resources.slice().sort((a, b) =>
      groupOrder.indexOf(a.group) - groupOrder.indexOf(b.group) || a.rank - b.rank);
    const alsoRes = [];
    for (const r of ordered) {
      const rule = asideRules.find((x) => x.resource === r.id && ruledOut(x.when, answers));
      if (rule) {
        /* Set aside only what the family would otherwise have seen: the
           rule's own answers aside, the rest of `show` must hold. */
        const rest = Object.assign({}, answers);
        for (const k of Object.keys(rule.when)) delete rest[k];
        if (matches(r.show, rest)) aside.push({ id: r.id, title: fill(r.parts.what, F), why: rule.why, changes: rule.changes });
        continue;
      }
      if (!matches(r.show, answers)) continue;
      /* "What the person may already have" lists only what the family
         actually ticked: a neutral answer never says they have it. */
      if (r.group === "already" && r.show && r.show.has) {
        const g = given(answers, "has");
        if (!g || !g.some((x) => r.show.has.includes(x))) continue;
      }
      const needs = r.main_requires;
      if (r.also_only || (needs && !Object.keys(needs).every((k) => { const g = given(answers, k); return g && g.some((x) => needs[k].includes(x)); }))) {
        alsoRes.push({ id: r.id, text: fill(r.also_text || r.parts.what, F), guide: r.guide });
        continue;
      }
      main.push(r);
    }
    const shown = main.slice(0, data.caps.main_list);
    const overflow = main.slice(data.caps.main_list);

    /* The calls: the doors behind the listed resources, most used first,
       ties in the order of DOORS. At most caps.calls. */
    const count = new Map();
    for (const r of shown) count.set(r.door, (count.get(r.door) || 0) + 1);
    const doorOrder = data.doors.map((d) => d.id);
    const callRules = data.calls || { not_a_call: [], first_by_care: {} };
    for (const id of callRules.not_a_call) count.delete(id);
    const careAns = given(answers, "care");
    const firstDoor = careAns && callRules.first_by_care[careAns[0]];
    if (firstDoor && count.has(firstDoor)) count.set(firstDoor, 1e6);
    /* Doors that share one telephone number are one call: the first keeps
       it and names the others as "also ask about" (SHIP is reached through
       the Senior HelpLine). */
    const calls = [];
    for (const id of [...count.keys()].sort((a, b) => count.get(b) - count.get(a) || doorOrder.indexOf(a) - doorOrder.indexOf(b))) {
      const d = data.doors.find((x) => x.id === id);
      if (!d) continue;
      const phone = fill(d.phone, F);
      const same = phone && calls.find((c) => c.phone === phone);
      if (same) { same.also_ask.push(d.name); continue; }
      if (calls.length >= data.caps.calls) continue;
      calls.push(Object.assign({}, d, { phone, phone_note: fill(d.phone_note, F), also_ask: [] }));
    }
    if (!calls.length) {
      const h = data.doors.find((d) => d.id === "helpline");
      calls.push(Object.assign({}, h, { phone: fill(h.phone, F), phone_note: fill(h.phone_note, F), also_ask: [] }));
    }

    const ids = new Set(shown.map((r) => r.id));
    const resources = shown.map((r, i) => ({
      id: r.id, group: r.group, open: i < data.caps.open_first,
      tag: data.tags[r.tag], local: r.local || null,
      fit: fitLine(data, r, answers),
      parts: {
        what: fill(r.parts.what, F), helps: fill(r.parts.helps, F),
        worth: fill(r.parts.worth, F), qualifies: fill(r.parts.qualifies, F),
        start: fill(r.parts.start, F)
      },
      call: r.door, guide: r.guide, official: r.official
    }));

    const care = given(answers, "care");
    const ctx = care && COST_CONTEXT[care[0]];
    return {
      headline: resources.length + (resources.length === 1 ? " option" : " options") + " to check. " +
        calls.length + (calls.length === 1 ? " call." : " calls."),
      context: ctx ? fill(ctx.text, F) : null,
      first_call: calls[0],
      calls,
      groups: data.groups.map((g) => ({ id: g.id, title: g.title, resources: resources.filter((r) => r.group === g.id) }))
        .filter((g) => g.resources.length),
      also: overflow.map((r) => ({ id: r.id, text: fill(r.parts.what, F), guide: r.guide })).concat(alsoRes)
        .concat(data.also.filter((a) => matches(a.show, answers)).map((a) => ({ id: a.id, text: fill(a.text, F), guide: a.guide, official: a.official || null }))),
      together: data.pairs.filter((p) => ids.has(p.a) && ids.has(p.b)).map((p) => ({ kind: p.kind, text: fill(p.text, F) })),
      cautions: data.cautions.map((c) => ({ id: c.id, text: fill(c.text, F), guide: c.guide })),
      will_not_pay: data.will_not_pay.filter((w) => matches(w.show, answers)).map((w) => ({ id: w.id, text: fill(w.text, F), guide: w.guide })),
      set_aside: aside,
      outside_tool: data.outside_tool,
      print: data.print
    };
  }

  const API = { buildPlan, matches, ruledOut, fill };
  if (typeof module === "object" && module.exports) module.exports = API;
  else root.PAY_PLAN_BUILD = API;
})(typeof self !== "undefined" ? self : this);
