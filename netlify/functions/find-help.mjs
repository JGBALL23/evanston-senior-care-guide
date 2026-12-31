/* ============================================================
   FIND-HELP  —  a family asks for help finding a community (/help/)
   ============================================================
   WHAT IT TAKES. Fixed choices (kind of care, towns, timing, a monthly
   range, how it will be paid), one email address, one optional tick for
   a later message, and the consent. No name, no phone number, no free
   text. Anything else is refused, health fields by name.

   WHAT IT DOES, in this order. It writes the request to the site's
   private store and reads it back; it makes the answer (help-answer.mjs)
   from places read before (help-places.mjs); it tells the guide's
   mailbox, with the answer in the message, so that a copy can be sent by
   email (since 30 Dec 2026 the copy is a short note with the complete list
   attached as one document, made by tools/help_list_pdf.mjs from the
   choices' codes that the message carries); it returns the answer to the page. It is never told to
   anyone else: no community, no list.

   WHAT IT NEVER SAYS. It never says "received" before the record can be
   read back, never says the mailbox was told when it was not, and gives
   no answer from records that are too old: then the page gives the day
   by which an answer comes by email instead.

   CONFIGURATION (environment variables of the site)
     FIND_HELP_ENABLED      "true" opens it, and only when every place's record
                            and own site were read by two readers. Anything
                            else: closed, and the page says so before anyone
                            fills it in.
     RESEND_API_KEY, PLAN_VISIT_NOTIFY_TO, PLAN_VISIT_NOTIFY_FROM
                            the same notification route as the tour form.
     FIND_HELP_NOTIFY_TO    optional: another mailbox for these requests.
   ============================================================ */

import { purgeExpired } from "./retention.mjs";
import { answer, note, followUpText, onPage, pageHtml, readTwice, toHtml, words, Stop, TOWNS, CARE, WHEN, BUDGET, PAY } from "./help-answer.mjs";
import { PLACES } from "./help-places.mjs";

const env = (k) => process.env[k] || "";
export const STORE = "help-requests";
export const KEEP_DAYS = 30;

const REJECT_KEYS = ["diagnosis", "condition", "conditions", "medical", "medicalhistory", "history", "medication", "medications",
  "adl", "adls", "memorystatus", "cognition", "mobility", "policynumber", "dob", "dateofbirth", "birthdate", "age", "ssn",
  "answers", "quiz", "assessment", "symptoms", "name", "firstname", "lastname", "phone", "address", "message", "notes"];
const ALLOWED_KEYS = ["care", "towns", "when", "budget", "pay", "email", "followUp", "consent", "website"];

/* The sentence the box shows, stored word for word with each request.
   test_find_help.mjs holds it equal to the one on the page. */
export const CONSENT_STATEMENT = "I am asking Evanston Senior Care Guide for help finding a senior living community. "
  + "It may use what I entered here to answer me by email.";
export const CONSENT_VERSION = "2026-12-28a";

const EMAIL_OK = /^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>"]{2,}$/;
const PAY_WORDS = { own: "own funds", ltci: "long-term care insurance", va: "a veterans' benefit", medicaid: "Medicaid", unsure: "not sure" };

const json = (status, body) => new Response(JSON.stringify(body),
  { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });

/* ---------- days ---------------------------------------------
   Chicago's calendar day, and the end of the next working day. The
   holidays are the federal ones on which nobody should expect a reply. */
const HOLIDAYS = ["2027-01-01", "2027-01-18", "2027-05-31", "2027-06-18", "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24",
  "2027-12-31", "2028-01-17"];
export function chicagoDay(ms) {
  return new Date(ms).toLocaleDateString("en-CA", { timeZone: "America/Chicago" });
}
export function dueDay(ms) {
  let t = Date.parse(chicagoDay(ms) + "T12:00:00Z");
  for (;;) {
    t += 86400000;
    const iso = new Date(t).toISOString().slice(0, 10), dow = new Date(t).getUTCDay();
    if (dow !== 0 && dow !== 6 && !HOLIDAYS.includes(iso)) return iso;
  }
}

/* ---------- validation ------------------------------------- */
export function validate(p) {
  const problems = {}, has = (o, k) => typeof k === "string" && Object.prototype.hasOwnProperty.call(o, k);
  if (!has(CARE, p.care)) problems.care = "Choose the kind of care.";
  const towns = Array.isArray(p.towns) ? [...new Set(p.towns)] : [];
  if (!towns.length || towns.some((t) => !TOWNS.includes(t))) problems.towns = "Choose at least one town.";
  if (!has(WHEN, p.when)) problems.when = "Choose when.";
  if (!has(BUDGET, p.budget)) problems.budget = "Choose a monthly range, or “Not sure”.";
  const pay = Array.isArray(p.pay) ? [...new Set(p.pay)] : [];
  if (!pay.length || pay.some((k) => !PAY.includes(k))) problems.pay = "Choose at least one, or “Not sure”.";
  const email = String(p.email == null ? "" : p.email).replace(/[\u0000-\u001f\u007f]/g, "").trim().slice(0, 120);
  if (!EMAIL_OK.test(email)) problems.email = "Enter the full email address the copy should go to.";
  if (p.consent !== true) problems.consent = "Tick the box so that the guide may answer you.";
  return { problems, request: { care: p.care, towns: towns.sort(), when: p.when, budget: p.budget, pay, email, followUp: p.followUp === true } };
}

/* ---------- the store (Netlify Blobs, as for the tour form) ---- */
function blobsContext() {
  try {
    const c = JSON.parse(Buffer.from(env("NETLIFY_BLOBS_CONTEXT"), "base64").toString("utf8"));
    return c.edgeURL && c.siteID && c.token ? c : null;
  } catch (err) { return null; }
}

async function store(row) {
  const ctx = blobsContext();
  if (!ctx) return "no_store_context";
  const url = `${ctx.edgeURL}/${ctx.siteID}/site:${STORE}/visits/${row.receivedAt.replace(/[:.]/g, "-")}__${row.id}.json`;
  const auth = { authorization: "Bearer " + ctx.token };
  try {
    const put = await fetch(url, { method: "PUT", headers: { "content-type": "application/json", ...auth }, body: JSON.stringify(row) });
    if (!put.ok) return "store_http_" + put.status;
    const back = await fetch(url, { headers: auth });
    if (!back.ok) return "readback_http_" + back.status;
    return (await back.json()).id === row.id ? "ok" : "readback_mismatch";
  } catch (err) { return "store_threw"; }
}

/* ---------- the notification --------------------------------- */
export function notification(row, made, short = null) {
  const r = row.request;
  return [
    "A family asked for help finding a community.",
    "",
    "REPLY TO:     " + r.email,
    "COPY DUE BY:  " + words(row.dueBy) + ", end of day (Chicago)",
    "REFERENCE:    " + row.reference,
    "",
    "KIND OF CARE: " + CARE[r.care],
    "TOWNS:        " + (r.towns.length === TOWNS.length ? "all 17" : r.towns.join(", ")),
    "WHEN:         " + WHEN[r.when],
    "BUDGET:       " + (BUDGET[r.budget] || "not sure"),
    "PAYING WITH:  " + r.pay.map((k) => PAY_WORDS[k]).join(", "),
    "ONE LATER MESSAGE: " + (r.followUp ? "yes, on or after " + words(row.followUpFrom) : "no, not asked for"),
    "",
    made && short ? "The page showed the answer at once. Send the note below by email from the guide's own address, with the complete list attached:"
      + " make it with node tools/help_list_pdf.mjs '" + short.codes + "' " + short.day + " (it writes " + short.file + ")."
      : made ? "The page showed the answer below at once. Send the same text by email from the guide's own address."
      : "THE PAGE SHOWED NO ANSWER: a record it would use was read more than 31 days ago. Read the records again, make the answer and send it by the day above.",
    "",
    "Nothing in this message is copied into a file, a table, a task or a report. The site deletes its own copy of the request",
    "after " + KEEP_DAYS + " days; this message is deleted when the family asks, and at the latest 180 days after the last message.",
    ...(made && short ? ["", "----- the answer -----", "", "Subject: " + short.subject, "Attach: " + short.file, "CODES: " + short.codes, "", short.text]
      : made ? ["", "----- the answer -----", "", "Subject: " + made.subject, "", made.text] : []),
    ...(r.followUp ? ["", "----- the later message, on or after " + words(row.followUpFrom) + " -----", "", (short && short.followUp) || followUpText(r, made ? made.count : null)] : [])
  ].join("\n");
}

async function notify(row, made, short) {
  const key = env("RESEND_API_KEY"), to = env("FIND_HELP_NOTIFY_TO") || env("PLAN_VISIT_NOTIFY_TO"), from = env("PLAN_VISIT_NOTIFY_FROM");
  if (!key || !to || !from) return "not_configured";
  try {
    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { authorization: "Bearer " + key, "content-type": "application/json" },
      body: JSON.stringify({ from, to: [to], reply_to: row.request.email,
        subject: `Help request ${row.reference}: copy due by ${words(row.dueBy)}`, text: notification(row, made, short) })
    });
    if (!res.ok) console.error("find-help: notification rejected, status " + res.status);
    return res.ok ? "sent" : "failed";
  } catch (err) {
    console.error("find-help: notification threw");
    return "failed";
  }
}

/* ---------- handler ------------------------------------------ */
export default async (request) => {
  const open = env("FIND_HELP_ENABLED") === "true" && PLACES.every(readTwice);
  if (request.method === "GET") return json(200, { open });
  if (request.method !== "POST") return json(405, { ok: false, error: "Use POST." });
  if (!open) return json(503, { ok: false, closed: true, error: "The guide is not taking requests right now. Nothing was stored." });

  let p;
  try { p = JSON.parse((await request.text()).slice(0, 5000)); } catch (err) { p = null; }
  if (!p || typeof p !== "object" || Array.isArray(p)) return json(400, { ok: false, error: "Send a JSON object." });
  const keys = Object.keys(p);
  const refused = keys.filter((k) => REJECT_KEYS.includes(k.toLowerCase().replace(/[^a-z]/g, "")) || !ALLOWED_KEYS.includes(k));
  /* "website" is a field no person sees. A program that fills in every field fills it in too. */
  if (refused.length || p.website) return json(422, { ok: false, error: "This form takes its own fields only. Nothing was stored." });

  const { problems, request: r } = validate(p);
  if (Object.keys(problems).length) return json(400, { ok: false, problems });

  const now = Date.now(), receivedAt = new Date(now).toISOString(), id = crypto.randomUUID(), today = chicagoDay(now);
  const row = { id, reference: id.slice(0, 6).toUpperCase(), receivedAt, dueBy: dueDay(now),
    followUpFrom: r.followUp ? new Date(Date.parse(today + "T12:00:00Z") + 14 * 86400000).toISOString().slice(0, 10) : null,
    request: r, consentStatement: CONSENT_STATEMENT, consentVersion: CONSENT_VERSION, consentedAt: receivedAt };

  const stored = await store(row);
  if (stored !== "ok") {
    console.error("find-help: request not stored: " + stored);
    return json(503, { ok: false, error: "Your request could not be saved just now. Nothing was stored." });
  }
  purgeExpired(blobsContext(), STORE, now, KEEP_DAYS).catch(() => {});

  let made = null;
  try { made = answer(PLACES, r, today); } catch (err) {
    if (!(err instanceof Stop)) console.error("find-help: the answer could not be made");
    else console.error("find-help: no answer from the records: " + err.message);
  }
  /* The emailed copy is a short note with the complete list attached (help-answer.mjs, note). */
  let short = null;
  if (made) { try { short = note(PLACES, r, today, made); } catch (err) { console.error("find-help: the note could not be made"); } }
  const told = await notify(row, made, short);
  return json(200, { ok: true, reference: row.reference, dueBy: words(row.dueBy), told: told === "sent",
    answer: made ? { count: made.count, summary: short ? short.summary : [], html: pageHtml(PLACES, r, made) } : null });
};

export const config = { path: "/api/find-help" };
