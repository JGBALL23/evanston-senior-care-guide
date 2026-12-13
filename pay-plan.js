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

  function firstSentence(text) {
    const m = String(text || "").match(/^.*?[.?!](?=\s|$)/);
    return m ? m[0] : String(text || "");
  }

  /* Strict: the family gave one of these answers (a neutral answer or no
     answer does not count). */
  function said(answers, rule) {
    return Object.keys(rule || {}).every((k) => { const g = given(answers, k); return !!g && g.some((x) => rule[k].includes(x)); });
  }

  /* A name inside a sentence: "Your ..." and "A ..." lose the capital. */
  function inSentence(name) {
    return /^(Your|A) /.test(name) ? name.charAt(0).toLowerCase() + name.slice(1) : name;
  }

  function buildPlan(data, F, answers) {
    answers = answers || {};
    const caps = data.caps;
    const groupOrder = data.groups.map((g) => g.id);
    const asideRules = data.set_aside || [];
    const main = [];
    const aside = [];
    const ordered = data.resources.slice().sort((a, b) =>
      groupOrder.indexOf(a.group) - groupOrder.indexOf(b.group) || a.rank - b.rank);
    const alsoRes = [];
    const rowText = (r) => fill(r.also_text || (r.name + ": " + r.gist), F);
    for (const r of ordered) {
      const rule = asideRules.find((x) => x.resource === r.id && ruledOut(x.when, answers));
      if (rule) {
        /* Set aside only what the family would otherwise have seen: the
           rule's own answers aside, the rest of `show` must hold. */
        const rest = Object.assign({}, answers);
        for (const k of Object.keys(rule.when)) delete rest[k];
        if (matches(r.show, rest)) aside.push({ id: r.id, title: r.name, why: rule.why, changes: rule.changes });
        continue;
      }
      if (!matches(r.show, answers)) continue;
      /* "What the person may already have" lists only what the family
         actually ticked: a neutral answer never says they have it. */
      if (r.group === "already" && r.show && r.show.has) {
        const g = given(answers, "has");
        if (!g || !g.some((x) => r.show.has.includes(x))) continue;
      }
      if (r.also_requires && !said(answers, r.also_requires)) continue;
      if (r.also_only || (r.main_requires && !said(answers, r.main_requires))) {
        alsoRes.push({ id: r.id, text: rowText(r), guide: r.guide });
        continue;
      }
      main.push(r);
    }

    /* NOT SURE (supervising review, 13 Dec, M10): when the kind of help is
       "Not sure", only what the person already has and the broad programs,
       at most caps.not_sure_main, and a line that asks for the first answer. */
    const notSure = answers.care === "unsure";
    let listed = main;
    if (notSure) listed = main.filter((r) => r.group === "already" || r.broad).slice(0, caps.not_sure_main);
    const shown = listed.slice(0, caps.main_list);
    const overflow = notSure ? [] : listed.slice(caps.main_list);

    /* THE CALLS (M3). Doors that share one telephone number are one call,
       named after the line, with one "Ask for" line per door behind it.
       Every call lists the options on this plan that it can check. Order:
       the call behind the first option comes first; after a hospital stay
       the discharge planner leads, and otherwise it comes last. */
    const callRules = data.calls || { not_a_call: [], first_by_care: {} };
    const careAns = given(answers, "care");
    const leadDoor = careAns && callRules.first_by_care[careAns[0]];
    const calls = [];
    shown.forEach((r, i) => {
      /* What the person already has is started with its own insurer, plan
         or care team (M3(d)), not through these calls; nor is what no call
         can check (round 2, R2: the questions to ask before signing). */
      if (r.own_first || r.no_call || callRules.not_a_call.includes(r.door)) return;
      const d = data.doors.find((x) => x.id === r.door);
      if (!d) return;
      const phone = fill(d.phone, F);
      const key = phone || ("door:" + d.id);
      let c = calls.find((x) => x.key === key);
      if (!c) { c = { key, pos: i, doors: [] }; calls.push(c); }
      let entry = c.doors.find((x) => x.id === d.id);
      if (!entry) { entry = { id: d.id, pos: i, names: [] }; c.doors.push(entry); }
      entry.names.push(inSentence(r.name));
    });
    const rankOf = (c) => c.doors.some((x) => x.id === leadDoor) ? -1
      : (c.doors.some((x) => x.id === "discharge") ? 1e6 + c.pos : c.pos);
    calls.sort((a, b) => rankOf(a) - rankOf(b));
    if (!calls.length) calls.push({ key: "helpline", pos: 0, doors: [{ id: "helpline", pos: 0, names: [] }] });
    const care = careAns ? careAns[0] : null;
    const scriptFor = (d) => {
      const s = (d.say_by_care || []).find((x) => care && x.care.includes(care));
      return s ? s.say : d.say;
    };
    const callObjs = calls.slice(0, caps.calls).map((c) => {
      const doors = c.doors.map((e) => data.doors.find((x) => x.id === e.id));
      /* The call carries the line's own name: the Senior HelpLine when the
         number is the HelpLine's, otherwise the first door's. */
      const line = c.doors.length > 1 ? (data.doors.find((x) => x.id === "helpline" && fill(x.phone, F) === c.key) || doors[0]) : doors[0];
      const checks = [];
      for (const e of c.doors) for (const n of e.names) if (!checks.includes(n)) checks.push(n);
      return Object.assign({}, line, {
        phone: fill(line.phone, F), phone_note: fill(line.phone_note, F),
        say: fill(scriptFor(line), F),
        checks,
        ask_for: c.doors.length > 1 ? c.doors.map((e) => {
          const d = data.doors.find((x) => x.id === e.id);
          return { who: d.ask_for || d.name, about: e.names };
        }) : []
      });
    });

    const ids = new Set(shown.map((r) => r.id));
    const resources = shown.map((r, i) => ({
      id: r.id, group: r.group, open: i < caps.open_first,
      name: r.name, gist: r.gist,
      tag: data.tags[r.tag], local: r.local || null,
      fit: fitLine(data, r, answers),
      parts: {
        what: fill(r.parts.what, F), helps: fill(r.parts.helps, F),
        worth: fill(r.parts.worth, F), qualifies: fill(r.parts.qualifies, F),
        start: fill(r.parts.start, F)
      },
      call: r.door, guide: r.guide, official: r.official
    }));

    /* M3(d): when the first option is something the person already has and
       its first step is not a call to a door, say so above the calls. */
    const lead = shown[0];
    const first_use = lead && lead.own_first
      ? "First, use what the person already has: " + inSentence(lead.name) + ". " + firstSentence(fill(lead.parts.start, F)) : null;

    const dispute = data.dispute && said(answers, data.dispute.show) ? (() => {
      const d = data.doors.find((x) => x.id === data.dispute.door);
      return Object.assign({}, d, { title: data.dispute.title, phone: fill(d.phone, F), phone_note: fill(d.phone_note, F) });
    })() : null;

    const ctx = care && COST_CONTEXT[care];
    const also = overflow.map((r) => ({ id: r.id, text: rowText(r), guide: r.guide })).concat(alsoRes)
      .concat(data.also.filter((a) => matches(a.show, answers)).map((a) => ({ id: a.id, text: fill(a.text, F), guide: a.guide, official: a.official || null })))
      .slice(0, caps.also);
    return {
      headline: resources.length + (resources.length === 1 ? " option" : " options") + " to check. " +
        callObjs.length + (callObjs.length === 1 ? " call." : " calls."),
      context: ctx ? fill(ctx.text, F) : null,
      narrow: notSure ? data.not_sure_line : null,
      first_use,
      first_call: callObjs[0],
      calls: callObjs,
      groups: data.groups.map((g) => ({ id: g.id, title: g.title, resources: resources.filter((r) => r.group === g.id) }))
        .filter((g) => g.resources.length),
      also,
      together: data.pairs.filter((p) => ids.has(p.a) && ids.has(p.b)).map((p) => ({ kind: p.kind, text: fill(p.text, F) })),
      /* Round 2, R1: a caution with `show` reaches only those answers. */
      cautions: data.cautions.filter((c) => matches(c.show, answers)).map((c) => ({ id: c.id, text: fill(c.text, F), guide: c.guide })),
      will_not_pay: data.will_not_pay.filter((w) => matches(w.show, answers) && (!w.only_with || also.some((a) => a.id === w.only_with) || ids.has(w.only_with)))
        .map((w) => ({ id: w.id, text: fill(w.text, F), guide: w.guide })),
      dispute,
      set_aside: aside,
      outside_tool: data.outside_tool,
      print: data.print
    };
  }

  const API = { buildPlan, matches, ruledOut, fill, firstSentence };
  if (typeof module === "object" && module.exports) module.exports = API;
  else root.PAY_PLAN_BUILD = API;
})(typeof self !== "undefined" ? self : this);
