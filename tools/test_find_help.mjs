/* Offline test of the request for help: the answer (help-answer.mjs), the
   function (find-help.mjs) with a stand-in for the store and the mail
   service, and the page /help/ in a phone-sized browser against both.

   Run:  node tools/test_find_help.mjs      (after node tools/build_help.mjs and python3 build-guides.py)

   Touches no live site and sends nothing: every request ends in this process.
   It proves what the code does with the entries of data/help-places.json. It
   does not prove that an entry is right, that a mail arrives, or that a
   family finds the answer useful. */
import { createServer } from "node:http";
import { cpSync, existsSync, mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, extname, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const A = await import(join(ROOT, "netlify/functions/help-answer.mjs"));
const REAL = await import(join(ROOT, "netlify/functions/find-help.mjs"));
const { PLACES } = await import(join(ROOT, "netlify/functions/help-places.mjs"));
/* The function under test is a copy whose entries are all marked as read twice: whether the real ones are is checked on its own. */
const COPY = mkdtempSync(join(tmpdir(), "find-help-"));
cpSync(join(ROOT, "netlify/functions"), COPY, { recursive: true });
writeFileSync(join(COPY, "help-places.mjs"), "export const PLACES = " + JSON.stringify(PLACES.map((p) => ({ ...p, read_by: ["a", "b"], own_site_by: ["a", "b"], ltc_by: ["a", "b"] }))) + ";");
const F = await import(join(COPY, "find-help.mjs"));
let pass = 0, fail = 0;
function check(name, ok, detail = "") {
  ok ? pass++ : fail++;
  console.log(`${ok ? "PASS" : "FAIL"}  ${name.padEnd(74)} ${ok ? "" : detail}`);
}
const stops = (f) => { try { f(); return ""; } catch (e) { return e instanceof A.Stop ? e.message || "stop" : "threw " + e; } };

/* ---- 1. THE ENTRIES ---- */
const data = JSON.parse(readFileSync(join(ROOT, "data/help-places.json"), "utf8"));
check("the function's places are the data file's", JSON.stringify(PLACES) === JSON.stringify(data));
check("every entry has the fields an answer prints", PLACES.length >= 20 && PLACES.every((p) => p.name && A.TOWNS.includes(p.town) && p.address
  && /^\(\d{3}\) \d{3}-\d{4}$/.test(p.phone) && /^(Active|Probationary|Unrestricted)$/.test(p.license.status) && p.license.from < p.license.to
  && (A.isSheltered(p) ? (Number.isInteger(p.beds) && p.beds > 0 && p.license.status === "Unrestricted") : p.license.status !== "Unrestricted") && ["Yes", "No"].includes(p.program)
  && /^\d{4}-\d\d-\d\d$/.test(p.read) && (p.page || p.type_in) && (p.contact === null || /^https:\/\//.test(p.contact))));
check("a price names the page it was read on, and is a number a month", PLACES.every((p) => !p.price || (/^https:\/\//.test(p.price.url) && p.price.read
  && ["assisted", "memory"].every((k) => !p.price[k] || (Number.isInteger(p.price[k][0]) && p.price[k][0] > 1000 && p.price[k][0] < 40000)))));
check("no entry holds a person's name or a mail address", !/administrator|@|\bMr\b|\bMrs\b|\bDr\./i.test(JSON.stringify(PLACES)));

/* ---- 2. THE ANSWER ---- */
const day = PLACES[0].read;
const two = PLACES.map((p) => ({ ...p, read_by: ["a", "b"], own_site_by: ["a", "b"], ltc_by: ["a", "b"] }));
const base = { care: "assisted", towns: ["Evanston", "Glenview", "Wilmette"], when: "soon", budget: "5to7", pay: ["own"] };
const an = (over = {}, places = two, today = day) => A.answer(places, { ...base, ...over }, today);
{
  let missing = [], order = [], uneven = [], n = 0;
  for (const care of ["assisted", "memory", "unsure"]) for (const towns of [...A.TOWNS.map((t) => [t]), A.TOWNS, base.towns]) {
    const a = an({ care, towns }); n++;
    const here = two.filter((p) => towns.includes(p.town));
    here.forEach((p) => { if (!a.text.includes(p.name)) missing.push(care + " " + p.name); });
    a.secs.filter((s) => s.places).forEach((s) => {
      const names = s.places.map((p) => A.sortKey(p.name));
      if (JSON.stringify(names) !== JSON.stringify([...names].sort())) order.push(s.h);
      s.places.forEach((p) => { const kinds = p.lines.map((l) => l.k).filter((k) => !k.startsWith("Also "));
        if (kinds.join("|") !== "Address|Phone|Starting price it prints|Price read|Licensed for|License|Last yearly State inspection|Inspection reports|Its own site") uneven.push(p.name + ": " + kinds.join("|")); });
    });
    const t = a.secs.filter((s) => s.places).map((s) => s.h);
    if (JSON.stringify(t) !== JSON.stringify([...t].sort())) order.push("towns");
  }
  check(`every licensed place in the towns named is in the answer (${n} answers)`, missing.length === 0, missing.slice(0, 3).join("; "));
  check("towns and places stand in alphabetical order", order.length === 0, order.slice(0, 3).join("; "));
  check("every place has the same lines in the same order", uneven.length === 0, uneven.slice(0, 2).join("; "));
}
{
  const a = an();
  const range = a.secs.find((s) => /^Starting prices/.test(s.h || "")).lines.join(" ");
  const has = two.filter((p) => base.towns.includes(p.town) && p.price && p.price.assisted);
  check("every published price stands against the range as a number, by name", has.length > 0 && has.every((p) => {
    const n = p.price.assisted[0], word = n < 5000 ? "below" : n > 7500 ? "above" : "inside";
    return new RegExp(`starts ${word} your range: [^.]*${p.name.replace(/[()]/g, "\\$&")} \\(from \\$${n.toLocaleString("en-US")}\\)`).test(range);
  }), range);
  check("a place that publishes no price is said to publish none", two.filter((p) => a.text.includes(p.name + "\n") && !(p.price && p.price.assisted)).every((p) => range.includes(p.name)));
  {
    const wide = an({ towns: A.TOWNS }), r = wide.secs.find((s) => /^Starting prices/.test(s.h || "")).lines.join(" ");
    const loose = two.filter((p) => wide.text.includes(p.name + "\n") && p.price && p.price.other && !p.price.assisted);
    check("a price printed without its kind of care is shown as that, not as no price", loose.length > 0 && loose.every((p) =>
      new RegExp(`printed without saying for which kind of care: [^.]*${p.name.replace(/[()]/g, "\\$&")} \\(from \\$${p.price.other.toLocaleString("en-US")}\\)`).test(r)
      && !new RegExp(`No price printed for assisted living: [^.]*${p.name.replace(/[()]/g, "\\$&")}`).test(r)), r);
  }
  /* A place's own address can hold such a word; the guide's own words are what is tested. */
  check("no ranking or recommending word", !/\b(best|top|leading|great|excellent|ideal|perfect|we recommend|our pick)\b/i.test(a.text.replace(/https:\/\/\S+/g, "")));
  check("no promise of an opening, a visit or a saving", !/\b(guarantee|available now|has an opening|we will arrange|we can arrange|save you)\b/i.test(a.text.replace("No public record shows who has an opening today.", "")));
  check("the email carries the disclosure once, the default line once and how it was made", a.text.split(A.SAID).length === 2 && a.text.split(A.DEFAULT_LINE).length === 2 && /Every fact about a place was read twice/.test(a.text));
  const page = A.toHtml(A.onPage(a.secs), false, true);
  check("the page's version leaves those to the page, and marks the links to a place's own site", !page.includes("works at Westminster") && (page.match(/data-own-site/g) || []).length === two.filter((p) => a.text.includes(p.name + "\n") && p.contact).length + two.filter((p) => a.text.includes(p.name + "\n") && p.price).length);
  const blocks = a.text.split("\n\n").filter((b) => /\nAddress: /.test(b));
  check("every starting price is dated and sourced: the day it was read and the page it stands on", blocks.length === a.count && blocks.every((b) =>
    /\nStarting price it prints: /.test(b) && (/\nPrice read: on its own page https:\/\/\S+, [A-Z][a-z]+ \d+, \d{4}\n/.test(b) || /\nPrice read: no site of its own was found \(looked [A-Z][a-z]+ \d+, \d{4}\)\n/.test(b))));
  check("the answer says whose address and phone it prints", /Address and phone are those of the State's license record, and a place's own site may print another number or its campus address\./.test(a.text));
  check("a starting price is called one and set apart from the total", a.text.includes(A.NOT_TOTAL) && !/\bPrice it publishes\b|\bwhat they charge\b/i.test(a.text) && /Question 2 below asks for the total/.test(a.text));
  const lim = a.secs.find((s) => s.h === "What this list cannot tell you").lines;
  check("the answer says what it cannot tell, which places are on it, and that nothing was passed on", A.LIMITS.every((l) => lim.includes(l)) && lim.includes(A.RULE.replace("these towns", "the towns you chose")) && lim.includes(A.NOT_PASSED)
    && /passed to no community/.test(A.toHtml(A.onPage(a.secs), false, true)));
  check("a number to call is a link that calls it", (page.match(/href="tel:\+1\d{10}"/g) || []).length === two.filter((p) => a.text.includes(p.name + "\n")).length);
  check("the answer says when its facts were read", /The facts were read on [A-Z][a-z]+ \d+, \d{4}\./.test(a.text));
  check("the HTML loads nothing and runs nothing", !/<(img|script|iframe|link|style)|src=|on\w+=/i.test(a.html));
  const late = two.filter((p) => p.last_annual && (Date.parse(p.read) - Date.parse(p.last_annual)) / 864e5 > 366);
  const all = an({ care: "unsure", towns: A.TOWNS }).text;
  check("a yearly inspection more than a year old is said to be, for every place alike", late.length > 0 && (all.match(/ask whether there has been a later one/gi) || []).length === late.length
    && (all.match(/later one\. The State's lookup also lists visits made for other reasons/g) || []).length === late.length, String(late.length));
}
{
  const m = an({ pay: ["medicaid"] }), i = m.secs.findIndex((s) => s.h === "Paying"), j = m.secs.findIndex((s) => s.places);
  check("Medicaid alone: what it does not pay for comes before the list", i > 0 && i < j && /does not pay in a licensed assisted living place/.test(m.text));
  check("one more message is announced only when asked for", /one more message comes in about two weeks/.test(an({ followUp: true }).text) && !/two weeks/.test(an().text));
  const none = an({ care: "memory", towns: ["Glencoe", "Kenilworth"] });
  check("towns without a licensed place: the answer says so", none.count === 0 && /shows no licensed place with a memory care program there/.test(none.text));
}
check("one reading only, of the record, of a place's own site or of its campus record: no answer", ["read_by", "own_site_by", "ltc_by"].every((k) => /one reading/.test(stops(() => an({ towns: A.TOWNS }, two.map((p) => ({ ...p, [k]: ["a"] })))))));
{
  /* THE RULE. A sheltered care license (long term care, sheltered care only) puts a place on the list like an assisted living license does. */
  const sh = two.filter(A.isSheltered), g = an({ towns: ["Glenview"] }), nA = an({ towns: ["Northbrook"] }), nM = an({ care: "memory", towns: ["Northbrook"] });
  check("the data holds places of both license kinds, and each says which", sh.length >= 2 && sh.every((p) => p.beds > 0) && two.some((p) => !A.isSheltered(p)));
  const open = sh.find((p) => !p.memory_only && p.town === "Glenview"), mem = sh.find((p) => p.memory_only && p.town === "Northbrook");
  check("a sheltered care place is listed with its license kind and its beds", !!open && g.text.includes(open.name + "\n") && new RegExp(`Licensed for: ${open.beds} sheltered care beds`).test(g.text) && /\nLicense: sheltered care, unrestricted, /.test(g.text)
    && /places licensed for assisted living or sheltered care there/.test(g.text) && g.text.includes(A.SHELTERED));
  check("an answer without one says nothing about sheltered care licenses", !an({ towns: ["Evanston"] }).text.includes(A.SHELTERED) && /\nLicense: assisted living, (active|probationary), /.test(an({ towns: ["Evanston"] }).text));
  check("a place that is for memory care only is left out of assisted living, with the reason, and listed for memory care", !!mem && !nA.text.includes(mem.name + "\n") && new RegExp("Left out, because they are for memory care only: [^.]*" + mem.name).test(nA.text) && nM.text.includes(mem.name + "\n"));
  const withNext = two.find((p) => p.license_next), later = new Date(Date.parse(withNext.license.to) + 3 * 864e5).toISOString().slice(0, 10);
  const fresh = two.map((p) => ({ ...p, read: withNext.license.to }));
  check("where the record already shows the next license, that one is printed once the first has ended", new RegExp(`${withNext.name}\n[^]*?License: [a-z ]+, [a-z]+, ${A.words(withNext.license_next.from)} to ${A.words(withNext.license_next.to)}\n`).test(A.answer(fresh, { ...base, towns: [withNext.town] }, later).text));
}
check("a record older than 31 days: no answer", /was read/.test(stops(() => an({}, two, new Date(Date.parse(day) + 32 * 864e5).toISOString().slice(0, 10)))));
{
  const gone = an({}, two.map((p) => (p.town === "Glenview" ? { ...p, license: { ...p.license, to: new Date(Date.parse(day) + 864e5).toISOString().slice(0, 10) } } : p)), new Date(Date.parse(day) + 5 * 864e5).toISOString().slice(0, 10));
  check("a license whose last day has passed is shown as the record of its day", (gone.text.match(/That is the record as read on [A-Z][a-z]+ \d+, \d{4}: ask for the license that applies now/g) || []).length === two.filter((p) => p.town === "Glenview" && !p.license_next && gone.text.includes(p.name + "\n")).length && !/That is the record as read/.test(an().text));
  const line = "Lake Forest Place and Westminster Place have the same operator.";
  check("an answer with the operator's other place says so, on the page too", !an().text.includes(line) && ((x) => x.text.split(line).length === 2 && A.toHtml(A.onPage(x.secs), false, true).includes(line))(an({ care: "unsure", towns: ["Lake Forest"] })));
}
check("a town that is not on the form: no answer", stops(() => an({ towns: ["Chicago"] })) !== "");

/* ---- 3. THE FUNCTION, with a store and a mail service of our own ---- */
const realFetch = globalThis.fetch;
let blobs, mails, storeOk, mailOk;
const reset = () => { blobs = new Map(); mails = []; storeOk = true; mailOk = true; };
globalThis.fetch = async (url, o = {}) => {
  const u = String(url), method = o.method || "GET";
  if (u.startsWith("https://edge.test/")) {
    if (!storeOk) return new Response("no", { status: 500 });
    if (method === "PUT") { blobs.set(u, o.body); return new Response("", { status: 200 }); }
    if (method === "DELETE") { blobs.delete(u); return new Response("", { status: 200 }); }
    if (u.includes("?prefix=")) return Response.json({ blobs: [...blobs.keys()].filter((k) => k.includes("/visits/")).map((k) => ({ key: k.slice(k.indexOf("visits/")) })) });
    return blobs.has(u) ? new Response(blobs.get(u), { status: 200 }) : new Response("", { status: 404 });
  }
  if (u === "https://api.resend.com/emails") { mails.push(JSON.parse(o.body)); return new Response("{}", { status: mailOk ? 200 : 500 }); }
  return realFetch(url, o);
};
process.env.NETLIFY_BLOBS_CONTEXT = Buffer.from(JSON.stringify({ edgeURL: "https://edge.test", siteID: "s", token: "t" })).toString("base64");
process.env.RESEND_API_KEY = "test"; process.env.PLAN_VISIT_NOTIFY_TO = "box@example.org"; process.env.PLAN_VISIT_NOTIFY_FROM = "from@example.org";
const good = { ...base, email: "family@example.org", followUp: true, consent: true, website: "" };
const post = (body) => F.default(new Request("https://x.test/api/find-help", { method: "POST", body: typeof body === "string" ? body : JSON.stringify(body) }));
const log = console.error; console.error = () => {};
reset();
delete process.env.FIND_HELP_ENABLED;
check("closed unless switched on: it says so and stores nothing", (await (await F.default(new Request("https://x.test/api/find-help"))).json()).open === false
  && (await post(good)).status === 503 && blobs.size === 0 && mails.length === 0);
process.env.FIND_HELP_ENABLED = "true";
{
  const twice = PLACES.every(A.readTwice), g = (await (await REAL.default(new Request("https://x.test/api/find-help"))).json()).open;
  check(twice ? "every entry was read twice, so the switch opens it" : "switched on, it stays closed while an entry was read once", g === twice);
}
{
  const r = await post(good), j = await r.json();
  const stored = [...blobs.entries()].filter(([k]) => k.includes("/visits/")).map(([, v]) => JSON.parse(v));
  const live = stops(() => A.answer(two, base, F.chicagoDay(Date.now()))) === "";
  check("a good request is stored, read back and answered or dated", r.status === 200 && j.ok && stored.length === 1 && /^[0-9A-F]{6}$/.test(j.reference) && (live ? j.answer.count > 0 : j.answer === null) && /\d{4}$/.test(j.dueBy));
  check("the record holds the choices, the consent word for word and its version", JSON.stringify(Object.keys(stored[0].request).sort()) === JSON.stringify(["budget", "care", "email", "followUp", "pay", "towns", "when"])
    && stored[0].consentStatement === F.CONSENT_STATEMENT && stored[0].consentVersion === F.CONSENT_VERSION);
  check("the mailbox is told: whom to answer, by when, the choices and the text to send", mails.length === 1 && mails[0].reply_to === "family@example.org" && mails[0].to[0] === "box@example.org"
    && /COPY DUE BY/.test(mails[0].text) && /ONE LATER MESSAGE: yes/.test(mails[0].text) && (live ? mails[0].text.includes(A.SAID) : /THE PAGE SHOWED NO ANSWER/.test(mails[0].text)));
  check("the mail's subject carries no choice and no address", !/assisted|memory|Evanston|family@|\$/.test(mails[0].subject), mails[0].subject);
}
{
  /* Records read more than 31 days ago: the request is saved, the page shows no answer, and the mailbox is told the one reason. */
  const OLDCOPY = mkdtempSync(join(tmpdir(), "find-help-old-")); cpSync(join(ROOT, "netlify/functions"), OLDCOPY, { recursive: true });
  const longAgo = new Date(Date.now() - 45 * 864e5).toISOString().slice(0, 10);
  writeFileSync(join(OLDCOPY, "help-places.mjs"), "export const PLACES = " + JSON.stringify(PLACES.map((p) => ({ ...p, read: longAgo, read_by: ["a", "b"], own_site_by: ["a", "b"], ltc_by: ["a", "b"] }))) + ";");
  const OLD = await import(join(OLDCOPY, "find-help.mjs"));
  reset();
  const r = await OLD.default(new Request("https://x.test/api/find-help", { method: "POST", body: JSON.stringify(good) })), j = await r.json();
  check("old records: the request is saved, no answer is shown, and the mailbox gets the one reason there is", r.status === 200 && j.ok && j.answer === null
    && [...blobs.keys()].filter((k) => k.includes("/visits/")).length === 1 && mails.length === 1
    && /THE PAGE SHOWED NO ANSWER: a record it would use was read more than 31 days ago\./.test(mails[0].text) && !/license has ended/.test(mails[0].text), mails[0] && mails[0].text.slice(0, 400));
  rmSync(OLDCOPY, { recursive: true, force: true });
}
const refused = async (body, status) => { reset(); const r = await post(body); return r.status === status && blobs.size === 0 && mails.length === 0; };
for (const k of ["name", "phone", "diagnosis", "notes", "dob", "extra"]) check(`a field it does not take is refused: ${k}`, await refused({ ...good, [k]: "x" }, 422));
check("the field no person sees, filled in: refused", await refused({ ...good, website: "http://spam.example" }, 422));
for (const [k, v] of [["care", "best"], ["care", "constructor"], ["towns", []], ["towns", ["Chicago"]], ["towns", "Evanston"], ["when", ""], ["budget", "1"], ["pay", []], ["pay", ["cash"]], ["email", "family@"], ["email", "a@b.co, c@d.co"], ["consent", "yes"], ["consent", false]])
  check(`a wrong ${k} is refused: ${JSON.stringify(v)}`, await refused({ ...good, [k]: v }, 400));
check("not JSON: refused", await refused("hello", 400));
{
  reset(); storeOk = false; const r = await post(good), j = await r.json();
  check("the store fails: it says nothing was stored, and tells nobody", r.status === 503 && /Nothing was stored/.test(j.error) && mails.length === 0);
  reset(); mailOk = false; const s = await (await post(good)).json();
  check("the mail fails: the request is kept, and the page is told the mailbox was not", s.ok && s.told === false && [...blobs.keys()].some((k) => k.includes("/visits/")));
}
check("due by the end of the next working day, weekends and holidays skipped", F.dueDay(Date.parse("2026-12-28T15:00:00Z")) === "2026-12-29" && F.dueDay(Date.parse("2026-12-31T15:00:00Z")) === "2027-01-04"
  && F.dueDay(Date.parse("2027-01-09T15:00:00Z")) === "2027-01-11" && F.dueDay(Date.parse("2027-01-15T23:00:00Z")) === "2027-01-19" && F.dueDay(Date.parse("2027-01-12T03:00:00Z")) === "2027-01-12");
{
  reset(); const old = "https://edge.test/s/site:" + F.STORE + "/visits/2026-01-02T03-04-05-678Z__aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa.json"; blobs.set(old, "{}");
  await post(good); await new Promise((ok) => setTimeout(ok, 50));
  check("a request older than 30 days is deleted when the next one comes", !blobs.has(old) && F.KEEP_DAYS === 30);
  const D = await import(join(ROOT, "netlify/functions/retention-daily.mjs")); blobs.set(old, "{}"); const l = console.log; console.log = () => {}; await D.default(); console.log = l;
  check("and by the daily run", !blobs.has(old));
}


/* ---- 3b. THE SHORT NOTE AND THE LIST (30 Dec 2026, ACQ-2051; version 2, ACQ-2056): the prototype's matrix, the words that
   rank or promise, the document's facts and links against the answer, the mail ---- */
{
  const T = PLACES.map((p) => ({ ...p, read_by: ["a", "b"], own_site_by: ["a", "b"], ltc_by: ["a", "b"] }));
  const day = (() => { const r = [...new Set(T.map((p) => p.read))].sort().pop(); return r; })();
  const townSets = [["Evanston"], ["Evanston", "Glenview"], ["Deerfield", "Evanston", "Lake Forest", "Morton Grove"], ["Glenview", "Lincolnwood", "Morton Grove", "Northbrook", "Skokie", "Wilmette"], A.TOWNS, ["Bannockburn"], ["Lake Forest"], ["Winnetka", "Kenilworth"]];
  const RANKS = /\b(best|top|recommend(ed|s)?|perfect|guarantee[ds]?|ideal|great fit|we chose|our pick|should choose|must|urgent|act now|limited|promise[ds]?|ensure[ds]?|introduc(e|tion)|placement|place you|arrange)\b/i;
  const D = await import(join(ROOT, "tools/help_list_pdf.mjs"));
  const un = (h) => h.replace(/<style>[\s\S]*?<\/style>/, "").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/\s+/g, " ");
  const GROUP = /^(Assisted living|Memory care) starts (below|inside|above) your range: |^(Assisted living|Memory care), starting prices: |^A starting price printed without saying for which kind of care: |^No price printed for /;
  /* Every price wording of every place is one the document understands (a wording it does not know is shown as the site words it). */
  const loose = [];
  for (const p of T) for (const care of Object.keys(A.CARE)) { const m = A.answer(T, { care, towns: [p.town], when: "soon", budget: "unsure", pay: ["own"], followUp: false }, day); for (const s of m.secs.filter((s) => s.places)) for (const q of s.places) { const v = q.lines.find((l) => l.k === "Starting price it prints").v; if (!D.parsePrice(v).covered) loose.push(q.name + ": " + v); } }
  check("the document understands every price wording of the entries", loose.length === 0, loose.slice(0, 2).join(" | "));
  const docBad = [];
  /* The document's checks of the prototype's version 2, for one answer and its document. */
  function docCheck(b, req, id) {
    const bad = (k, d) => docBad.push(k + " " + id + (d ? ": " + d : ""));
    const h = D.html(b, { nofonts: true }), text = un(h), low = text.toLowerCase(), has = (q) => { q = String(q).replace(/\s+/g, " ").trim(); return !q || low.includes(q.toLowerCase()); }, R = D.rows(b);
    for (const s of b.made.secs.filter((s) => !s.mail)) {
      for (let t of s.lines || []) {
        if (s.h === "Starting prices, as each place prints them" && GROUP.test(t)) continue;
        t = t.replace("Every one of them is below,", "Every one of them is listed here,").replace("Question 2 below", "Question 2 on the first page").replace(/^\d+\. /, "").replace(/ Three questions by phone save visits:$/, "");
        for (const part of t.split(/https:\/\/[^\s)]+[^\s).,]/)) if (part.trim().length > 3 && !has(part)) bad("a line of the answer missing from the document", part.trim().slice(0, 70));
        for (const u of t.match(/https:\/\/[^\s)]+[^\s).,]/g) || []) if (!h.includes(`href="${u}"`)) bad("a link of the answer missing from the document", u);
      }
      for (const p of s.places || []) {
        if (!has(p.name)) bad("a place missing", p.name);
        for (const l of p.lines) {
          if (["Address", "Starting price it prints", "Licensed for", "Also licensed", "Also there", "License", "Last yearly State inspection"].includes(l.k)) for (const q of String(l.v).split(". ")) if (!has(q.replace(/\.$/, ""))) bad("a fact of a place missing from the document", p.name + " / " + l.k);
          if (l.k === "Phone" && (!has(l.v) || !h.includes(`href="tel:+1${l.v.replace(/\D/g, "")}"`))) bad("a phone or its link missing", p.name);
          if (l.k === "Price read" && !has((l.after || "").replace(/^, /, ""))) bad("the day a price was read is missing", p.name);
          if (l.k === "Inspection reports") { const m = (l.after || "").match(/type "([^"]+)"/); if (m && !text.includes(`Search “${m[1]}”`)) bad("the lookup hint is missing", p.name); }
          if (l.u && !h.includes(`href="${l.u.replace(/&/g, "&amp;")}"`)) bad("a link of a place missing", p.name + " / " + l.k);
        }
      }
    }
    for (const g of b.groups) for (const x of g.items) { const r = R.find((r) => r.name === x.name); if (!r) { bad("a priced place has no row", x.name); continue; }
      if (x.from && !r.main.join(" ").includes(x.from)) bad("a row does not show the posted amount", x.name + " " + x.from);
      /* 30 Dec 2026 (ACQ-2081): the top range has no upper end, so no row is marked against it. Before: every range. */
      if (req.care !== "unsure" && A.BUDGET[req.budget] && req.budget !== "o10" && ["below", "inside", "above"].includes(g.where) && r.tag !== (g.where === "inside" ? "In" : g.where[0].toUpperCase() + g.where.slice(1)) + " range") bad("a row's range mark is not the answer's own", x.name);
      if (req.care !== "unsure" && g.where === "silent" && r.posted) bad("a row shows a price the answer says is not posted", x.name); }
    if (R.some((r) => r.tag && (req.care === "unsure" || !A.BUDGET[req.budget] || req.budget === "o10"))) bad("a range mark without a range (or with the top range)");
    for (const t of b.fine) for (const part of t.replace(/ Full disclosure: https:\S+$/, "").split(/https:\/\/\S+/)) if (part.trim().length > 3 && !text.includes(part.replace(/\s+/g, " ").trim())) bad("a required line missing from the document");
    if (b.listed.length && !/Three questions for your first call/.test(text)) bad("no questions block");
    /* 30 Dec 2026 (ACQ-2070): the owner's own invitation (A.OFFER) now stands once on the list's first page; outside it,
       the document still may not offer to narrow the list. Before: any "narrow" failed. */
    if (/narrow/i.test(text.split(A.OFFER.replace(/'/g, "&#39;")).join(" ").split(A.OFFER).join(" "))) bad("the document offers to narrow the list");
    { const rowsPosted = R.filter((r) => r.mine).length, m = text.match(/(\w+) posts? (?:an? )?(assisted living |memory care )price;/); if (req.care !== "unsure" && m && (/^no$/i.test(m[1]) || m[1].toLowerCase() !== (rowsPosted <= 12 ? ["no","one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve"][rowsPosted] : String(rowsPosted)))) bad("page 1 counts a price of another kind", m[0]); }
    if (/\ball two\b|\bNo post/.test(text)) bad("'all two' or 'No post' in the document");
    for (const r of R) if (r.main.length > 1 && r.note.some((t) => !/^(Assisted living|Memory care): |^Its page does not say|^A community/.test(t) && !/^Ask for/.test(t))) bad("a note under two prices that names neither kind", r.name + ": " + r.note.join(" "));
    if (/\ba (assisted|eleven|eight|[aeiou])/i.test(b.note.lead + " " + text.replace(/a apartment|a opening/g, ""))) bad("a wrong article");
    if (b.listed.some((p) => T.find((x) => x.name === p.name).same_operator) !== /works at Westminster Place\. Lake Forest Place and Westminster Place have the same operator\./.test(text)) bad("the sentence on the shared operator is wrong");
    if (!/Disclosure: the author of this guide works at Westminster Place\./.test(text)) bad("the disclosure sentence is missing from the document");
    if (RANKS.test(text.replace(/Nothing here is a recommendation|Nothing here is ranked or recommended/g, "").replace(/https?:\S+|evanstonseniorcareguide\.com\S*/g, "").replace(/independent living/g, ""))) bad("a word that ranks or promises in the document", (text.match(RANKS) || [""])[0]);
  }
  /* The page's answer (pageHtml, ACQ-2057): every line, fact, link and number of onPage(secs) is in it, word for word. */
  const pageBad = [];
  function pageCheck(req, made, id) {
    const h = A.pageHtml(T, req, made), text = un(h).toLowerCase(), has = (q) => { q = String(q).replace(/\s+/g, " ").trim().toLowerCase(); return !q || text.includes(q); };
    for (const s of A.onPage(made.secs)) {
      for (const t of s.lines || []) {
        if (s.h === "Starting prices, as each place prints them" && GROUP.test(t) && made.count) continue;
        for (const part of t.replace(/^\d+\. /, "").replace(/ Three questions by phone save visits:$/, "").split(/https:\/\/[^\s)]+[^\s).,]/)) if (part.trim().length > 3 && !has(part)) pageBad.push(id + ": " + part.trim().slice(0, 60));
        for (const u of t.match(/https:\/\/[^\s)]+[^\s).,]/g) || []) if (!h.includes(`href="${u}"`)) pageBad.push(id + ": link " + u);
      }
      for (const p of s.places || []) for (const l of p.lines) {
        if (!has(l.v) || (l.after && !has(l.after))) pageBad.push(id + ": " + p.name + " / " + l.k);
        if (l.u && !h.includes(`href="${l.u.replace(/&/g, "&amp;")}"`)) pageBad.push(id + ": " + p.name + " link " + l.k);
        if (l.tel && (h.match(new RegExp(`href="tel:\\+1${l.v.replace(/\D/g, "")}"`, "g")) || []).length < 2) pageBad.push(id + ": " + p.name + " phone not in the table and the record");
      }
    }
    { const e40 = (x) => x.slice(0, 40).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
      const secs = A.onPage(made.secs), t = h.indexOf('class="ha__table"'), more = h.indexOf('class="ha__more"');
      const early = secs.filter((x) => !x.places && !x.h && x !== secs[0] && !/reply DELETE/.test(x.lines[0])).flatMap((x) => x.lines).concat(secs[1] && secs[1].h === "Paying" ? secs[1].lines : []);
      for (const line of early) { const at = h.indexOf(e40(line)); if (made.count && (at < 0 || at > (t < 0 ? more : t))) pageBad.push(id + ": shown only in the fold: " + line.slice(0, 50)); }
      const gk = h.slice(more), pay = gk.indexOf(">Paying<"), next = gk.indexOf("<h4", pay + 1);
      if (pay >= 0 && early.some((line) => { const i = gk.indexOf(e40(line)); return i > pay && (next < 0 || i < next) && !(secs[1] && secs[1].h === "Paying" && secs[1].lines.includes(line)); })) pageBad.push(id + ": a line under the wrong heading"); }
    if (/\b(best|top|recommend(ed|s)?|perfect|ideal)\b/i.test(un(h).replace(/Nothing here is (a recommendation|ranked or recommended)/g, ""))) pageBad.push(id + ": a ranking word");
  }
  /* ---- 3c. THE NOTE, VERSION 3 (30 Dec 2026, ACQ-2076, key help-note-v3-20261230): the checks of
     ops/proposals/help-note-v3-2026-12-30.md, for each of the 960 choices. The tables below are the proposal's own words,
     written out here so that the note is held against them and not against itself. ---- */
  const HI = { u5: 5000, "5to7": 7500, "7to10": 10000, o10: 1e9 };
  const KEY = { "assisted living": "assisted", "memory care": "memory" };
  const CHOICES = ["location", "affordability", "the level of care", "State inspection results", "the size of the community"];
  const QS = {
    /* Release check of #621: only the table's own question for this row. Before: two more ("Would that town work ...",
       "Is there a town outside these ..."), which are not in the proposal's table. */
    town: ["Would one of those towns work for you? Reply with its name and I'll send that list."],
    medicaid: ["Would it help to see how the Supportive Living Program works, or are you comparing private-pay options too?"],
    care: ["Would it help to walk through which level of care fits, or to compare costs first?"],
    "price-unknown": ["Would it help to have the questions to ask about price on a first call, or is location the bigger concern right now?"],
    limited: (all, pay) => { const how = pay.includes("va") ? "at how VA benefits might help with the cost" : pay.includes("ltci") ? "at what to ask your long-term care insurer" : "at ways families pay for care";
      return [all ? `Would it help more to see what those prices include, or to look ${how}?` : `Would it help to look at nearby towns, or ${how}?`]; },
    /* Release check of #621: the town's name, the town of the one place. Before: "these towns" where several were chosen. */
    one: (town) => [`Would you like to see nearby towns too, or is staying in ${town} the priority?`],
    urgent: (c) => [`What matters most right now — ${c[0]}, ${c[1]}, or how soon a move could happen?`],
    default: (c) => [`What's most important to your family right now — ${c[0]}, ${c[1]}, or ${c[2]}?`]
  };
  const ACKS = { 0: () => "I know this search can feel overwhelming, and I'm happy to help make it easier.",
    1: () => "I know finding the right community for someone you love can feel overwhelming. I'm happy to help make that search easier.",
    2: (req) => req.care === "unsure" ? "I know it's hard to search before you know which kind of care fits. I'm happy to help make that easier."
      : ["later", "learning"].includes(req.when) ? `Looking into ${A.CARE[req.care]} ahead of time gives you room to compare, and I'm happy to help make that search easier.`
      : `I know finding the right ${req.care === "memory" ? "memory care" : "assisted living community"} for someone you love can feel overwhelming. I'm happy to help make that search easier.` };
  const SUITS = /\b(suitable|suits?|good|better|best|recommend\w*|ideal|perfect|top|ranked|first choice|right for)\b/i;
  const ASKED = /\b(budget|which towns?|what towns?|move date|when (?:do|would|will) you|how (?:will|would|do) you pay|which kind of care|what kind of care)\b/i;
  const HEALTH = /\b(health|diagnos\w*|medical|medication|conditions?|dementia|alzheimer\w*|memory loss|falls?|mobility|symptoms?)\b/i;
  const OFFERS = /\b(introduc\w*|tours?|call from|have (?:them|a place|the place) call|pass(?:ing)? on|your details|contact (?:you|them)|put you in touch|arrange\w*)\b/i;
  /* One bracket after the amount: "(studio)", "(not stated as monthly)" or "(studio, not stated as monthly)" (release check of #621). */
  const BULLET = /^- (.+?)(?:, ([A-Z][A-Za-z ]+))? — (from )?(\$[\d,]+)(\/month)?(?: \((?:(?!not stated)([a-z ]+?)(?:, |(?=\))))?(not stated as monthly)?\))?(?:, plus a (\$[\d,]+) (community (?:service )?fee))?$/;
  const own3 = (name) => name === "Westminster Place" || !!(T.find((p) => p.name === name) || {}).same_operator;
  const v3 = { named: 0, over: 0, q: {}, seen: { noPrice: 0, limited: 0, now: 0, unsure: 0 } };
  function noteV3(b, made, req, id, bad) {
    const no = (k, d) => bad.push(k + " " + id + (d ? ": " + d : ""));
    /* 30 Dec 2026 (ACQ-2081): the top range (over $10,000 a month) is no band the note measures against. */
    const n = made.count, all = req.towns.length === A.TOWNS.length, band = !!A.BUDGET[req.budget] && req.budget !== "o10", paras = b.lead.split("\n\n");
    if (req.budget === "o10" && /\b(your range|within|inside|below|under) |over \$10,000/.test(b.lead)) no("the top range: the note says nothing of inside or below", b.lead);
    /* the frame */
    if (paras[0] !== "Hi there,") no("the greeting");
    if (!b.text.startsWith(b.lead + "\n\nWarmly,\n" + b.sign.join("\n") + "\n\n" + b.reply + "\n\n" + A.TRUST + "\n\n")) no("the frame");
    if (b.text.includes(A.OFFER)) no("the invitation in the note (the tailored question replaces it)");
    /* the acknowledgment: one of the three, the fullest only by what they told us */
    if (paras[1] !== ACKS[b.used.ack](req)) no("the acknowledgment", paras[1]);
    /* the words: 50 to 80 before Warmly; over 80 only in the shortest form, where a fee or a third place is stated */
    /* 31 Dec 2026 (ACQ-2094, step a): the mixed form (Medicaid with own funds) has its own limit, NOTE_WORDS.mixed (100). */
    const mixedLead = /\n\nOne thing to know: /.test(b.lead);
    if (b.leadWords !== A.wordCount(b.lead) || b.leadWords < A.NOTE_WORDS.min || b.leadWords > (mixedLead ? A.NOTE_WORDS.mixed : A.NOTE_WORDS.flex)) no("words " + b.leadWords);
    /* 31 Dec 2026 (ACQ-2091, ACQ-2094): Medicaid with own funds (its own sentence and the short acknowledgment) may take the note to 100. */
    if (b.leadWords > A.NOTE_WORDS.max && mixedLead) { v3.over++; if (!b.used.flex || b.used.ack !== 0 || b.leadWords > A.NOTE_WORDS.mixed) no("Medicaid with own funds over 100 or not in the short form", b.leadWords); }
    else if (b.leadWords > A.NOTE_WORDS.max) { v3.over++; if (!b.used.flex || b.used.ack !== 0 || b.used.units || !(b.bullets === 3 || /, plus a \$/.test(b.lead))) no("over 80 words without a fee or a third place to state", b.leadWords); }
    /* exactly one question, the last paragraph, and the first row of the table that applies */
    const q = paras[paras.length - 1];
    if ((b.lead.match(/\?/g) || []).length !== 1 || !q.includes("?") || q !== b.question) no("not one question at the end");
    const kinds = req.care === "unsure" ? ["assisted living", "memory care"] : [A.CARE[req.care]];
    const priced = b.groups.filter((g) => ["below", "inside", "above", "printed"].includes(g.where) && kinds.includes(g.kind)).flatMap((g) => g.items);
    const at = (w) => b.groups.filter((g) => g.where === w && kinds.includes(g.kind)).flatMap((g) => g.items);
    const noPrice = n > 0 && !priced.length, limited = req.care !== "unsure" && band && n > 0 && !at("inside").length && !at("below").length && at("above").length > 0;
    const medicaid = n > 0 && (req.pay || []).includes("medicaid");
    /* 30 Dec 2026 (ACQ-2081, the proposal refreshed after the first request answered in this form): location always;
       affordability not with the top range; the way of paying named (insurance, then VA) takes the third place unless the
       move is as soon as possible. Before: location left out with all 17 towns, and nothing for the way of paying. */
    const base3 = CHOICES.filter((c) => !(c === "affordability" && req.budget === "o10") && !(c === "the level of care" && req.care !== "assisted"));
    const pays3 = req.pay || [], third3 = req.when === "now" ? "" : pays3.includes("ltci") ? "how your long-term care insurance fits in" : pays3.includes("va") ? "how VA benefits might help" : "";
    const left = third3 ? base3.slice(0, 2).concat([third3]) : base3.slice(0, 3);
    const key = !n ? "town" : medicaid ? "medicaid" : req.care === "unsure" ? "care" : noPrice ? "price-unknown" : limited ? "limited" : n === 1 && !all ? "one" : req.when === "now" ? "urgent" : "default";
    const want = { limited: () => QS.limited(all, req.pay || []), one: () => QS.one((b.listed[0] || {}).town), urgent: () => QS.urgent(left), default: () => QS.default(left) }[key];
    if (!(want ? want() : QS[key]).includes(q)) no("the question is not the table's row " + key, q);
    v3.q[key] = (v3.q[key] || 0) + 1;
    if (ASKED.test(q) || HEALTH.test(q) || OFFERS.test(q)) no("the question asks what the form asked, about health, or offers what the guide does not do", q);
    /* 30 Dec 2026 (ACQ-2081): location is offered with all 17 towns too (ticking every town does not say where the person
       would rather be); affordability is never offered with the top range. Before: location never with all 17 towns. */
    if (req.budget === "o10" && /\baffordability\b/.test(q)) no("asks about affordability with the top range");
    if (req.care !== "assisted" && /the level of care,/.test(q)) no("offers the level of care where it is not asked about");
    if (req.when !== "now" && /how soon a move/.test(q)) no("asks how soon where the move is not as soon as possible");
    /* the four situations */
    if (noPrice && !medicaid) { v3.seen.noPrice++; if (!/first thing to ask/.test(b.lead) || /\$/.test(b.lead)) no("no price published: not said plainly"); }
    /* Release check of #621: held for one place too. Before: only n > 1 (a single place above the range was named with its amount). */
    if (limited && !medicaid) { v3.seen.limited++; if (n === 1) v3.seen.limitedOne = (v3.seen.limitedOne || 0) + 1; const low = at("above").map((x) => x.from).sort((x, y) => +x.replace(/\D/g, "") - +y.replace(/\D/g, ""))[0];
      if (!new RegExp(`(the lowest published is|its published starting price is) \\${low}( a month| \\(not stated as monthly\\))`).test(b.lead) || b.bullets
        || at("above").some((x) => b.lead.includes(x.name) || (T.find((p) => p.name === x.name).short && b.lead.includes(T.find((p) => p.name === x.name).short)))) no("nothing inside the range: the lowest amount, without a name"); }
    if (req.when === "now" && n) v3.seen.now++;
    if (req.care === "unsure" && n) { v3.seen.unsure++; if (/(assisted living|memory care) (communities|community) publish/.test(b.lead)) no("the kind of care not known: a kind of care is assumed");
      /* Release check of #621: each starting price stands with its kind of care. */
      for (const m of b.lead.matchAll(/\$[\d,]+( a month| \(not stated as monthly\))?/g)) if (!/^ for (assisted living|memory care)/.test(b.lead.slice(m.index + m[0].length)) && !medicaid) no("the kind of care not known: a price without its kind of care", m[0]); }
    /* Release check of #621: a published price is claimed only where one is published; the verb agrees with "One of". */
    if (/published (starting )?prices?\b/.test(b.lead.replace(/doesn't publish[^.;]*|None of the \d+ publishes[^.;]*|its published starting price is|the lowest published is/g, "")) && !priced.length) no("claims a published price where none is published");
    /* 30 Dec 2026 (ACQ-2081): "It's" or "They're" by the number of places marked, those below the range included. */
    if (/One of the \d+ publishes[^.]*range\. They're/.test(b.lead)) no("'They're' after 'One of the' with one place marked");
    if (/below it\. It's marked/.test(b.lead)) no("'It's' with more than one place marked");
    if (/\) \(/.test(b.lead)) no("two brackets in a row");
    /* what their own choices found: at most three places named, alphabetical, each against its own line */
    const lines = b.lead.split("\n").filter((l) => /^- /.test(l));
    if (lines.length !== b.bullets || lines.length > 3) no("more than three places named");
    const named = [];
    for (const l of lines) {
      const m = l.match(BULLET); if (!m) { no("a place's line has another form", l); continue; }
      const p = T.find((x) => (x.short || x.name) === m[1]); if (!p) { no("a named place is not a record", m[1]); continue; }
      named.push(p.name);
      if (!b.listed.some((x) => x.name === p.name && x.town === p.town) || (m[2] ? m[2] !== p.town : !m[1].includes(p.town))) no("a place's town", l);
      const k = kinds.map((x) => KEY[x]).find((x) => p.price && p.price[x] && "$" + p.price[x][0].toLocaleString("en-US") === m[4]);
      if (!k) { no("a place's price is not its own", l); continue; }
      const [amt, note, period] = p.price[k], month = period !== "";
      if (!!m[5] !== month || !!m[3] !== !month || !!m[7] !== !month) no("/month where the place's line does not say a month, or not where it does", l);
      if (m[6] && m[6] !== String(note || "").split("; ")[0]) no("a unit that is not the place's own", l);
      const fee = (String(note || "").match(/a community fee of (\$[\d,]+)/) || [])[1] || (p.price.fee ? "$" + p.price.fee.toLocaleString("en-US") : "");
      if ((m[8] || "") !== fee) no("a fee its own line states is not named, or one it does not state is", l);
      if (!band || amt > HI[req.budget]) no("a named place's price is not inside or below the range", l);
    }
    if (named.length) v3.named++;
    if (JSON.stringify(named) !== JSON.stringify([...named].sort((x, y) => x.localeCompare(y)))) no("the places are not in alphabetical order");
    const aff = at("inside").concat(at("below"));
    if (named.length && (aff.length > 3 || aff.some((x) => own3(x.name)) || named.length !== aff.length)) no("names places where the counts are due");
    /* Westminster Place and a place marked same_operator: never named */
    if (/Westminster Place/.test(b.lead) || T.filter((p) => p.same_operator).some((p) => b.lead.includes(p.name) || (p.short && b.lead.includes(p.short)))) no("names a place of the disclosure sentence");
    /* every figure is the answer's own; fees and care costs wherever a price is stated; the whole list attached */
    for (const a of b.lead.match(/\$[\d,]+/g) || []) if (!made.text.includes(a)) no("an amount not in the answer", a);
    if (/\$/.test(b.lead) && !b.lead.includes("Additional fees and care costs may apply.")) no("a price without 'Additional fees and care costs may apply.'");
    if (!(n >= 2 ? new RegExp(`I've attached ${n === 2 ? "both" : "all " + n} options`) : n === 1 ? /I've attached (its details|the one licensed community there)/ : /the attached page/).test(b.lead)) no("does not say the whole list is attached");
    if (RANKS.test(b.lead) || SUITS.test(b.lead) || b.summary.some((t) => RANKS.test(t) || SUITS.test(t))) no("a word that ranks, promises or calls a place suitable", (b.lead + " " + b.summary.join(" ")).match(RANKS) || (b.lead + " " + b.summary.join(" ")).match(SUITS));
    /* the page's summary: the note's sentences of fact, as sentences, with every named place and figure */
    const sum = b.summary.join(" ");
    if (!b.summary.length || b.summary.some((t) => /\n|^- |\?|attach|Hi there|Warmly/.test(t) || !/[.]$/.test(t))) no("the summary does not read as sentences of fact", sum);
    for (const l of lines) { const m = l.match(BULLET); if (m) for (const x of [m[1], m[4], m[8]].filter(Boolean)) if (!sum.includes(x)) no("the summary leaves out a named place's fact", x); }
    const back = (t) => t.replace(/^The list below has /, "I've attached ").replace("(details below)", "(details attached)").replace("is in the list below.", "is on the attached page.")
      .replace("marked in the list below.", "marked on the attached list.").replace("The list below says", "The attached page says");
    for (const t of b.summary) if (!/other towns this guide covers: /.test(t) && !(lines.length && /: .*\)\.$/.test(t)) && !b.lead.includes(back(t))) no("a summary sentence that is not the note's", t);
    if (b.followUp !== A.followUpText(req, n)) no("the later message is not built from the request");
  }
  let n = 0, bad = [], minW = 999, maxW = 0;
  for (const care of Object.keys(A.CARE)) for (const towns of townSets) for (const when of Object.keys(A.WHEN)) for (const budget of Object.keys(A.BUDGET)) for (const followUp of [false, true]) {
    const req = { care, towns, when, budget, pay: ["unsure"], followUp }, id = `${care}/${towns.length}/${when}/${budget}/${followUp}`;
    let made, b; try { made = A.answer(T, req, day); b = A.note(T, req, day, made); } catch (e) { bad.push("build " + id + " " + e.message); continue; }
    n++; minW = Math.min(minW, b.leadWords); maxW = Math.max(maxW, b.leadWords);
    noteV3(b, made, req, id, bad);
    for (const t of [A.DEFAULT_LINE, A.SAID + " Full disclosure: " + A.SITE + "/sourcing/#disclosure", "read with AI tools", "reply DELETE", A.TRUST, followUp ? "one more message comes in about two weeks" : "Nothing more is sent unless you reply."]) if (!b.text.includes(t)) bad.push("missing " + t.slice(0, 30) + " " + id);
    if (!b.text.trim().endsWith(A.DEFAULT_LINE)) bad.push("last line " + id);
    if (JSON.stringify(JSON.parse(b.codes)) !== JSON.stringify({ care, towns: [...towns].sort(), when, budget, pay: ["unsure"], followUp })) bad.push("codes " + id);
    docCheck(D.build(req, day, T), req, id);
    pageCheck(req, made, id);
  }
  check("the note (version 3): 960 choices built, 50 to 80 words before Warmly (to 92 only for a fee or a third place), the checks of the proposal", n === 960 && bad.length === 0 && A.NOTE_WORDS.min === 50 && A.NOTE_WORDS.max === 80 && A.NOTE_WORDS.flex === 92, `${n} built, words ${minW}-${maxW}; ` + bad.slice(0, 4).join(" | "));
  check("the note (version 3): the four situations are among the 960 and each gets its own words and question (no price published; nothing inside the range; as soon as possible; kind of care not known)",
    Object.values(v3.seen).every((x) => x > 0) && v3.q["price-unknown"] > 0 && v3.q.limited > 0 && v3.q.urgent > 0 && v3.q.care > 0 && v3.named > 0, JSON.stringify(v3));
  {
    /* The ways of paying the 960 do not vary (they ask "not sure"): the same checks with each other way, where Medicaid
       and VA benefits or long-term care insurance change the question or the facts that stand first. */
    let pn = 0, mixedSeen = 0; const pBad = [], steps = { named: 0, count: 0, fallback: 0, over92: 0 };
    /* The amounts the ordinary note (own funds alone) states, and the same for the form with Medicaid: the finding is the same one. */
    const dollars = (t) => [...t.replace(/ (?:under \$[\d,]+|between \$[\d,]+ and \$[\d,]+) a month/g, "").matchAll(/\$[\d,]+/g)].map((m) => m[0]);
    const ordinaryFinding = (req) => A.note(T, { ...req, pay: req.pay.filter((x) => x !== "medicaid") }, day).lead.split("\n\n").slice(2, -1).join("\n\n");
    for (const pay of [["own"], ["va"], ["ltci"], ["medicaid"], ["medicaid", "own"]]) for (const care of Object.keys(A.CARE)) for (const towns of townSets) for (const when of Object.keys(A.WHEN)) for (const budget of Object.keys(A.BUDGET)) {
      const req = { care, towns, when, budget, pay, followUp: false }, id = `${pay.join("+")}/${care}/${towns.length}/${when}/${budget}`;
      let made, b; try { made = A.answer(T, req, day); b = A.note(T, req, day, made); } catch (e) { pBad.push("build " + id + " " + e.message); continue; }
      pn++; noteV3(b, made, req, id, pBad);
      if (b.used.mixedOver && b.used.mixedOver.length === 2) steps.fallback++;
      /* 31 Dec 2026 (ACQ-2091): Medicaid with own funds and a range keeps the ordinary finding, then the one sentence on
         Medicaid, then the Medicaid question, with the short acknowledgment, within 92 words; where that would be over 92
         (or with Medicaid alone, or no range) the fact stands first as before. */
      const mixedForm = /\n\nOne thing to know: /.test(b.lead);
      if (mixedForm) {
        const ps = b.lead.split("\n\n");
        /* ACQ-2094: (a2) the count form names no place and states no amount, and only where the named form was over 100. */
        const counted = !!b.used.count, COUNT = /^(One community publishes a starting price (within|below|within or below) your range; it is|(Two|Three) communities publish a starting price (within|below|within or below) your range; they are) marked in the attached list\. Additional fees and care costs may apply\. I've attached (both|all \d+) options\.$/;
        if (!(pay.includes("own") && A.BUDGET[budget]) || ps.length !== 5 || ps[1] !== "I know this search can feel overwhelming, and I'm happy to help make it easier." || ps[3] !== A.MEDICAID_TOO || ps[4] !== QS.medicaid[0] || b.leadWords > A.NOTE_WORDS.mixed
          || (counted ? !COUNT.test(ps[2]) || /\$/.test(ps[2]) || b.bullets || !(b.used.mixedOver && b.used.mixedOver.length === 1 && b.used.mixedOver[0] > A.NOTE_WORDS.mixed)
            : JSON.stringify(dollars(ps[2])) !== JSON.stringify(dollars(ordinaryFinding(req))) || !/(Additional fees and care costs may apply\. )?I've attached (both|all \d+) options\.$|I've attached its details\.$/.test(ps[2])))
          pBad.push("Medicaid with own funds: ordinary finding (or its count form), one sentence, the Medicaid question " + id + ": " + JSON.stringify(ps[2]));
        if (counted) steps.count++; else steps.named++;
        if (b.leadWords > A.NOTE_WORDS.flex) steps.over92++;
        mixedSeen++;
      } else if (made.count && pay.includes("medicaid") && pay.includes("own") && A.BUDGET[budget] && b.used.mixedOver && !(b.used.mixedOver.length === 2 && b.used.mixedOver.every((w) => w > A.NOTE_WORDS.mixed))) {
        /* ACQ-2094 (c): the Medicaid-first form only where the count form was over 100 too. */
        pBad.push("Medicaid with own funds: fell back while a mixed form fitted " + id + " " + JSON.stringify(b.used.mixedOver));
      } else if (made.count && pay.includes("medicaid") && (b.bullets || !/^Hi there,\n\n[^\n]+\n\nOne thing to know first: Illinois Medicaid doesn't pay in licensed assisted living\./.test(b.lead) || /\$/.test(b.lead))) pBad.push("Medicaid: its fact first, no place named, no price summed up " + id);
    }
    check("Medicaid with own funds and a range (ACQ-2091): the ordinary finding, then one sentence on Medicaid, then its question, in the short form", mixedSeen > 0, mixedSeen + " in that form");
    /* 31 Dec 2026 (ACQ-2094), one check for each step of the mixed form. */
    check("mixed form (b): the shorter Medicaid sentence, 14 words, nothing else reworded", A.MEDICAID_TOO === "One thing to know: Illinois Medicaid doesn't pay in licensed assisted living (details attached)." && A.wordCount(A.MEDICAID_TOO) === 14);
    check("mixed form (a): its limit is 100 words before Warmly, for this form only (the other limits unchanged)", A.NOTE_WORDS.mixed === 100 && A.NOTE_WORDS.flex === 92 && A.NOTE_WORDS.max === 80 && steps.named > 0, JSON.stringify(steps));
    /* (a2) and (c) on fixed cases (reader check of 0310681, 31 Dec 2026: the grid above holds no count-form note). The case
       the reader named takes the count form at 100; with the limit lowered for the test only, the same request shows
       each step: named form over the limit -> count form; count form over it too -> the Medicaid-first form. */
    const ACASE = { care: "assisted", towns: ["Deerfield", "Lake Bluff", "Lincolnwood"], when: "soon", budget: "7to10", pay: ["medicaid", "own"], followUp: false };
    const COUNTED = /^Hi there,\n\nI know this search can feel overwhelming, and I'm happy to help make it easier\.\n\n(One community publishes a starting price (within|below|within or below) your range; it is|(Two|Three) communities publish a starting price (within|below|within or below) your range; they are) marked in the attached list\. /;
    const named = (b) => T.some((p) => b.lead.includes(p.short || p.name)) || /\$/.test(b.lead) || b.bullets > 0;
    const c1 = A.note(T, ACASE, day);
    const ok1 = !!c1.used.count && COUNTED.test(c1.lead) && !named(c1) && c1.leadWords <= A.NOTE_WORDS.mixed && c1.lead.split("\n\n")[3] === A.MEDICAID_TOO && c1.used.mixedOver && c1.used.mixedOver[0] > A.NOTE_WORDS.mixed;
    check("mixed form (a2), fixed case: a note over 100 with names takes the count form, which names no place and states no amount", ok1, c1.leadWords + " words; " + JSON.stringify(c1.used) + " " + JSON.stringify(c1.lead.split("\n\n")[2]));
    const keep = A.NOTE_WORDS.mixed; let ok2 = false, ok3 = false, info = "";
    try {
      /* a limit between the count form and the named form: the case that named a place now counts */
      const g = { ...ACASE, towns: ["Evanston", "Morton Grove"], budget: "u5" }, full = A.note(T, g, day);
      /* lower the limit word by word until the named form (its unit dropped first) no longer fits */
      let c2 = full; for (let w = full.leadWords - 1; w > 40 && !c2.used.count; w--) { A.NOTE_WORDS.mixed = w; c2 = A.note(T, g, day); if (!c2.used.count && !/\n\nOne thing to know: /.test(c2.lead)) break; }
      ok2 = !full.used.count && full.bullets > 0 && !!c2.used.count && COUNTED.test(c2.lead) && !named(c2);
      /* (c) a limit below the count form: the Medicaid-first form, and only then */
      A.NOTE_WORDS.mixed = c2.leadWords - 1; const c3 = A.note(T, g, day);
      ok3 = /^Hi there,\n\n[^\n]+\n\nOne thing to know first: Illinois Medicaid doesn't pay in licensed assisted living\./.test(c3.lead) && !/\n\nOne thing to know: /.test(c3.lead) && c3.used.mixedOver && c3.used.mixedOver.length === 2 && c3.used.mixedOver.every((w) => w > A.NOTE_WORDS.mixed) && !/\$/.test(c3.lead);
      info = [full.leadWords, c2.leadWords, JSON.stringify(c3.used.mixedOver)].join(" / ");
    } finally { A.NOTE_WORDS.mixed = keep; }
    check("mixed form (a2), by the limit: the named form over the limit gives way to the count form", ok2, info);
    check("mixed form (c), by the limit: only a note whose count form is over the limit too takes the Medicaid-first form", ok3 && A.NOTE_WORDS.mixed === 100, info);
    check("mixed form: the grid's own counts (named, count, fallback, over 92)", steps.named > 0 && steps.fallback === 0, JSON.stringify(steps));
    check("the note (version 3) with each way of paying (2,400 more): Medicaid's fact first and no place named; VA or insurance in the question", pn === 2400 && pBad.length === 0, `${pn} built; ` + pBad.slice(0, 3).join(" | "));
  }
  {
    /* Release check of #621 (30 Dec 2026): each town alone, each kind of care, range and way of paying, and the same with
       Westminster Place given a test price inside the $5,000 to $7,500 range, so that the rules on one place, on Medicaid
       with one place, on "One of the ..." and on a place of the disclosure sentence are reached. */
    let sn = 0; const sBad = [], before = v3.seen.limitedOne || 0;
    const T2 = T.map((p) => (p.name === "Westminster Place" ? { ...p, price: { ...p.price, assisted: [6000, ""] } } : p));
    for (const [places, tag] of [[T, "live"], [T2, "test price"]]) for (const town of A.TOWNS) for (const care of Object.keys(A.CARE)) for (const budget of Object.keys(A.BUDGET)) for (const pay of [["own"], ["medicaid"]]) {
      const req = { care, towns: [town], when: "soon", budget, pay, followUp: false }, id = `${tag}/${town}/${care}/${budget}/${pay}`;
      let made, b; try { made = A.answer(places, req, day); b = A.note(places, req, day, made); } catch (e) { sBad.push("build " + id + " " + e.message); continue; }
      sn++; noteV3(b, made, req, id, sBad);
    }
    const lf = A.note(T, { care: "assisted", towns: ["Lake Forest"], when: "soon", budget: "5to7", pay: ["medicaid"], followUp: false }, day);
    const df = A.note(T, { care: "assisted", towns: ["Deerfield"], when: "soon", budget: "u5", pay: ["own"], followUp: false }, day);
    const wp = A.note(T2, { care: "assisted", towns: ["Evanston"], when: "soon", budget: "5to7", pay: ["own"], followUp: false }, day);
    check("one place, Medicaid, no price published: no price is claimed (assisted living, Lake Forest), in the note and the page's summary", !/published price/.test(lf.lead + lf.summary.join(" ")) && lf.lead.includes("I've attached the one licensed community there, with its State record."));
    check("one place whose only price is above the range: the amount without the name (assisted living, Deerfield, under $5,000)", !/Weinberg/.test(df.lead + df.summary.join(" ")) && /its published starting price is \$7,875 \(not stated as monthly\)/.test(df.lead) && df.question === "Would it help to look at nearby towns, or at ways families pay for care?");
    check("'One of the 4 ...' is followed by 'It's marked', and the place of the disclosure sentence is not named", /One of the 4 publishes an assisted living starting price within your range\. It's marked on the attached list\./.test(wp.lead) && !/Westminster/.test(wp.lead));
    check("each town alone, live and with a test price (1,020): the checks of the proposal, one place above the range included", sn === 1020 && sBad.length === 0 && (v3.seen.limitedOne || 0) > before, `${sn} built; ` + sBad.slice(0, 3).join(" | "));
  }
  {
    /* 30 Dec 2026 (ACQ-2081): the proposal refreshed after the first request answered in this form. The top range has no
       upper end: count and span in the note, no row marked, the plain count on the page; the way of paying named takes
       the third place of the question; affordability is not offered with the top range. */
    const o = { care: "assisted", towns: A.TOWNS, when: "soon", budget: "o10", pay: ["own"], followUp: false }, bo = A.note(T, o, day);
    const ho = A.pageHtml(T, o, A.answer(T, o, day));
    check("the top range: count and span in the note, nothing of inside or below, no row marked, the plain count on the page",
      bo.lead.includes("Eight of the 19 publish assisted living starting prices, from $4,800 to $7,875; the others you'll need to ask.") && !/your range|within|below|over \$10,000/.test(bo.lead)
      && bo.question === "What's most important to your family right now — location, the level of care, or State inspection results?"
      && !/<span class="ha__tag">/.test(ho) && /<div class="ha__finding"><strong>We found assisted living starting prices on eight of the 19 sites\./.test(ho));
    const bl = A.note(T, { care: "memory", towns: ["Evanston"], when: "later", budget: "o10", pay: ["ltci"], followUp: false }, day);
    const bv = A.note(T, { care: "assisted", towns: A.TOWNS, when: "soon", budget: "5to7", pay: ["va"], followUp: false }, day);
    check("the way of paying named takes the third place (insurance; VA), location always offered",
      bl.question === "What's most important to your family right now — location, State inspection results, or how your long-term care insurance fits in?"
      && bv.question === "What's most important to your family right now — location, affordability, or how VA benefits might help?");
  }
  {
    /* The six examples of the proposal (made on 30 Dec 2026 from the live records), word for word, with their word counts. */
    const EX = {
    A: [80, "Subject: Your assisted living list: 19 communities in Evanston and the North Shore\n\nHi there,\n\nI know finding the right assisted living community for someone you love can feel overwhelming. I'm happy to help make that search easier.\n\nTwo assisted living communities publish starting prices under $5,000 a month:\n- Montclair, Morton Grove — $4,800/month (studio), plus a $5,500 community fee\n- Sunrise of Highland Park — $4,900/month (studio)\nAdditional fees and care costs may apply. I've attached all 19 options for comparison.\n\nWhat matters most right now — location, affordability, or how soon a move could happen?\n\nWarmly,\nJoseph Gonzales\nEvanston Senior Care Guide"],
    B: [80, "Subject: Your assisted living list: 3 communities in Northbrook\n\nHi there,\n\nI know finding the right assisted living community for someone you love can feel overwhelming. I'm happy to help make that search easier.\n\nNone of the 3 publishes an assisted living price, so price is the first thing to ask each one. I've attached all 3 options for comparison, with phone numbers you can tap.\n\nWould it help to have the questions to ask about price on a first call, or is location the bigger concern right now?\n\nWarmly,\nJoseph Gonzales\nEvanston Senior Care Guide"],
    C: [76, "Subject: Your memory care list: 19 communities in Evanston and the North Shore\n\nHi there,\n\nI know this search can feel overwhelming, and I'm happy to help make it easier.\n\nNone of the 19 publishes a memory care starting price under $5,000 a month; the lowest published is $6,999 a month, and ten don't publish one. Additional fees and care costs may apply. I've attached all 19 options for comparison.\n\nWould it help more to see what those prices include, or to look at ways families pay for care?\n\nWarmly,\nJoseph Gonzales\nEvanston Senior Care Guide"],
    D: [78, "Subject: Your assisted living or memory care list: 5 communities in Evanston, Skokie and Wilmette\n\nHi there,\n\nI know it's hard to search before you know which kind of care fits. I'm happy to help make that easier.\n\nPublished starting prices begin at $7,575 for assisted living and $10,995 for memory care (neither stated as monthly); three of the 5 don't publish one. Additional fees and care costs may apply. I've attached all 5 options for comparison.\n\nWould it help to walk through which level of care fits, or to compare costs first?\n\nWarmly,\nJoseph Gonzales\nEvanston Senior Care Guide"],
    E: [77, "Subject: Your assisted living list: 19 communities in Evanston and the North Shore\n\nHi there,\n\nLooking into assisted living ahead of time gives you room to compare, and I'm happy to help make that search easier.\n\nEight of the 19 publish assisted living starting prices, from $4,800 to $7,875; the others you'll need to ask. Additional fees and care costs may apply. I've attached all 19 options for comparison, with phone numbers you can tap.\n\nWhat's most important to your family right now — location, affordability, or the level of care?\n\nWarmly,\nJoseph Gonzales\nEvanston Senior Care Guide"],
    F: [78, "Subject: Your assisted living list: 4 communities in Evanston, Skokie and Wilmette\n\nHi there,\n\nI know finding the right assisted living community for someone you love can feel overwhelming. I'm happy to help make that search easier.\n\nOne thing to know first: Illinois Medicaid doesn't pay in licensed assisted living. Its route is the Supportive Living Program, in other buildings (details attached).\n\nI've attached all 4 options with their published starting prices.\n\nWould it help to see how the Supportive Living Program works, or are you comparing private-pay options too?\n\nWarmly,\nJoseph Gonzales\nEvanston Senior Care Guide"],
    /* 31 Dec 2026 (ACQ-2091): example G, Medicaid named together with own funds, from the live records; the shorter
       Medicaid sentence of ACQ-2094 (80 words in place of 87). */
    G: [80, "Subject: Your assisted living list: 6 communities in Evanston and Morton Grove\n\nHi there,\n\nI know this search can feel overwhelming, and I'm happy to help make it easier.\n\nOne community publishes a starting price within your range:\n- Montclair, Morton Grove — $4,800/month (studio), plus a $5,500 community fee\nAdditional fees and care costs may apply. I've attached all 6 options.\n\nOne thing to know: Illinois Medicaid doesn't pay in licensed assisted living (details attached).\n\nWould it help to see how the Supportive Living Program works, or are you comparing private-pay options too?\n\nWarmly,\nJoseph Gonzales\nEvanston Senior Care Guide"],
    };
    const REQ = { G: { care: "assisted", towns: ["Evanston", "Morton Grove"], when: "soon", budget: "u5", pay: ["medicaid", "own"] }, A: { care: "assisted", towns: A.TOWNS, when: "now", budget: "u5", pay: ["own"] }, B: { care: "assisted", towns: ["Northbrook"], when: "soon", budget: "5to7", pay: ["own"] },
      C: { care: "memory", towns: A.TOWNS, when: "soon", budget: "u5", pay: ["own"] }, D: { care: "unsure", towns: ["Evanston", "Skokie", "Wilmette"], when: "soon", budget: "unsure", pay: ["own"] },
      E: { care: "assisted", towns: A.TOWNS, when: "learning", budget: "unsure", pay: ["own"] }, F: { care: "assisted", towns: ["Evanston", "Skokie", "Wilmette"], when: "soon", budget: "5to7", pay: ["medicaid"] } };
    const off = [];
    for (const [k, [w, want]] of Object.entries(EX)) {
      const b = A.note(T, { ...REQ[k], followUp: false }, day), got = "Subject: " + b.subject + "\n\n" + b.lead + "\n\nWarmly,\n" + b.sign.join("\n");
      if (got !== want || b.leadWords !== w) off.push(k + " (" + b.leadWords + " words): " + (got.split("\n").find((l, i) => l !== want.split("\n")[i]) || ""));
    }
    check("the note (version 3): the seven examples of the proposal come out word for word, with their word counts", off.length === 0, off.join(" | "));
  }
  {
    /* The later message (version 3, the proposal's draft): built from the request, one question, never a second message. */
    const fBad = [];
    for (const care of Object.keys(A.CARE)) for (const k of [0, 1, 2, 3, 19, null]) {
      const req = { care, towns: ["Evanston"], when: "soon", budget: "unsure", pay: ["own"] }, lead = k === null ? A.FOLLOW_UP : A.followUpLead(req, k), text = k === null ? A.followUpText() : A.followUpText(req, k), w = A.wordCount(lead), id = care + "/" + k;
      if (w < A.NOTE_WORDS.min || w > A.NOTE_WORDS.max) fBad.push("words " + w + " " + id);
      if (!lead.startsWith("Hi there,\n\nTwo weeks ago I sent you ") || !/, and you said I could write once\. I hope the search is going well\.\n\n/.test(lead)) fBad.push("the opening " + id);
      if ((lead.match(/\?/g) || []).length !== 1 || !/^Where do things stand now — /m.test(lead)) fBad.push("not one question " + id);
      if (k !== null && !lead.includes(k === 0 ? `for ${A.CARE[care]} in the towns you chose` : k === 1 ? `the one ${A.CARE[care]} community` : `the list of ${k} ${A.CARE[care]} communities`)) fBad.push("not built from the request " + id);
      if (text !== lead + "\n\nWarmly,\n" + A.SIGN.join("\n") + "\n\nNothing else is sent unless you reply, and your reply goes to no community.\n\n" + A.DEFAULT_LINE + "\n") fBad.push("the frame and the required lines " + id);
      if (text.includes(A.OFFER) || HEALTH.test(lead) || OFFERS.test(lead) || ASKED.test(lead) || RANKS.test(lead) || SUITS.test(lead) || /\b(again|another message|next message|second message)\b/i.test(text)) fBad.push("a word it may not hold " + id);
    }
    check("the later message (version 3): built from the request, 50 to 80 words before Warmly, one question, the one message agreed to, no community, the default line", fBad.length === 0, fBad.slice(0, 3).join(" | "));
    check("the later message is the proposal's draft word for word", A.followUpLead({ care: "assisted" }, 19) === "Hi there,\n\nTwo weeks ago I sent you the list of 19 assisted living communities, and you said I could write once. I hope the search is going well.\n\nWhere do things stand now — still comparing, visited a place, or made a choice? If it would help, tell me which two or three you're weighing and I'll put them side by side on one page.");
    check("a dash or a bullet mark standing alone is not a word", A.wordCount("- Montclair, Morton Grove — $4,800/month • a") === 5);
  }
  check("the page's answer for each of the 960: every line, fact, link and number of the answer, no ranking word", pageBad.length === 0, pageBad.length + ": " + pageBad.slice(0, 3).join(" | "));
  check("the list of each of the 960: every fact and link of the answer, the range marks the answer's own, the disclosure, no ranking word", docBad.length === 0, docBad.length + ": " + docBad.slice(0, 3).join(" | "));
  {
    const none = A.note(T, { care: "memory", towns: ["Bannockburn"], when: "soon", budget: "u5", pay: ["medicaid"], followUp: false }, day);
    check("no place in the towns chosen: the page's summary names the other towns itself", none.summary.some((x) => /other towns this guide covers: [A-Z]/.test(x)) && !none.summary.some((x) => /attached|list below names/.test(x)), none.summary.join(" "));
  }
  /* ---- ACQ-2066 (30 Dec 2026): the finding names what it counts; the later message inside the note's limits ---- */
  {
    let fn = 0, fBad = [], namedSeen = 0, withheld = 0;
    const own = (name) => name === "Westminster Place" || !!(T.find((p) => p.name === name) || {}).same_operator;
    const headOf = (h, re) => ((h.match(re) || [])[1] || "").replace(/&amp;/g, "&").replace(/&#39;|&rsquo;/g, "'");
    for (const care of Object.keys(A.CARE)) for (const towns of townSets) for (const when of Object.keys(A.WHEN)) for (const budget of Object.keys(A.BUDGET)) for (const followUp of [false, true]) {
      const req = { care, towns, when, budget, pay: ["unsure"], followUp }, id = `${care}/${towns.length}/${when}/${budget}/${followUp}`;
      let made, b; try { made = A.answer(T, req, day); b = A.note(T, req, day, made); } catch (e) { continue; }
      fn++;
      if (!made.count) continue;
      const inside = b.groups.filter((g) => g.where === "inside").flatMap((g) => g.items);
      /* 30 Dec 2026 (ACQ-2081): with the top range the finding gives the plain count. */
      const shouldName = care !== "unsure" && !!A.BUDGET[budget] && budget !== "o10" && made.count > 1 && inside.length >= 1 && inside.length <= 2 && !inside.some((x) => own(x.name));
      const page = headOf(A.pageHtml(T, req, made), /<div class="ha__finding"><strong>([^<]*)<\/strong>/);
      const list = headOf(D.html(D.build(req, day, T)), /<div class="call"><b>([^<]*)<\/b>/);
      for (const [where, h] of [["page", page], ["list", list]]) {
        const pairs = [...h.matchAll(/([A-Z][^:,(]*?) \(from (\$[\d,]+)\)/g)].map((m) => ({ name: m[1].replace(/^and /, ""), from: m[2] }));
        if (pairs.length > 2) fBad.push(where + " names more than two " + id);
        if (pairs.some((x) => own(x.name))) fBad.push(where + " names a place of the disclosure sentence " + id);
        if (pairs.some((x) => !inside.some((y) => y.name === x.name && y.from === x.from))) fBad.push(where + " names a place or price not inside the range " + id + ": " + h);
        if (shouldName && pairs.length !== inside.length) fBad.push(where + " does not name the places inside the range " + id + ": " + h);
        if (!shouldName && pairs.length) fBad.push(where + " names places when the count alone is due " + id + ": " + h);
      }
      if (shouldName) namedSeen++; else if (inside.length && inside.some((x) => own(x.name))) withheld++;
    }
    check("the finding, page and list, over the 960: at most two named, only places inside the range, never Westminster Place or its operator's", fn === 960 && fBad.length === 0 && namedSeen > 0, `${fn} built, ${namedSeen} named, ${withheld} withheld; ` + fBad.slice(0, 3).join(" | "));
    const cell = (name, own) => ({ name, town: "Evanston", phone: "", main: ["$5,000 a month to start"], note: [], tag: "In range", from: "$5,000", posted: true, mine: true, own });
    const fr = { care: "assisted", budget: "5to7" };
    check("the finding names one or two places inside the range, and gives the count alone when one is Westminster Place or its operator's",
      A.finding([cell("A Place", false), cell("B Place", false), { ...cell("C Place", false), tag: "", from: "" }], fr, 3).head === "Two of the three post a starting price inside your range: A Place (from $5,000) and B Place (from $5,000)."
      && A.finding([cell("A Place", false), cell("Westminster Place", true), { ...cell("C Place", false), tag: "", from: "" }], fr, 3).head === "Two of the three post a starting price inside your range."
      && A.finding([cell("A Place", false), cell("B Place", false), cell("C Place", false)], fr, 4).head === "Three of the four post a starting price inside your range.");
    /* 30 Dec 2026 (ACQ-2076): the later message is version 3 (the proposal's draft, built from the request); its words,
       its one question and its required lines are held by "the later message (version 3)" above. Before: "said I could
       write to you once, so this is that one message", the default line between the message and the signature. */
    const fu = A.followUpText({ care: "memory" }, 7), fw = A.wordCount(A.followUpLead({ care: "memory" }, 7));
    check("the later message: inside NOTE_WORDS, one question, the one message agreed to, nothing else unless they reply, no community, the default line",
      fw >= A.NOTE_WORDS.min && fw <= A.NOTE_WORDS.max && (fu.match(/\?/g) || []).length === 1 && /you said I could write once/.test(fu)
      && fu.includes("Nothing else is sent unless you reply") && fu.includes("your reply goes to no community") && fu.endsWith("\n\n" + A.DEFAULT_LINE + "\n") && !/This is it\./.test(fu), fw + " words");
    const dek = (readFileSync(join(ROOT, "help/index.html"), "utf8").match(/<p class="hub__dek">([^<]*)<\/p>/) || [])[1] || "";
    const sentences = dek.replace(/&rsquo;/g, "'").split(/(?<=\.) /);
    check("the first paragraph of /help/: short sentences (at most 25 words), what to do, what shows, and when", sentences.length >= 3 && sentences.every((x) => A.wordCount(x) <= 25)
      && /five short questions/.test(dek) && /email address/.test(dek) && /phone number/.test(dek) && /starting price/.test(dek) && /State.{1,7}s record/.test(dek)
      && /on this page at once/.test(dek) && /end of the next working day/.test(dek), sentences.map((x) => A.wordCount(x)).join(","));
  }
  check("a word that ranks or promises fails the test", RANKS.test("This is the best place for your mother.") && RANKS.test("We recommend two of them.") && !RANKS.test("There are 4 State-licensed places for assisted living in Evanston."));
  /* 30 Dec 2026 (ACQ-2066): the later message was shortened to the note's own limits (it read "... and allowed one later
     message. This is it. Did the list help? ..." in 83 words); this assertion pins the new opening word for word, and the
     check after it holds the limits, the one question and the four assurances.
     30 Dec 2026 (ACQ-2070): its one question is now the owner's invitation (A.OFFER), in place of "Did the list help? One
     word is enough: ..."; "a list of senior living places" became "a list of places" to stay inside NOTE_WORDS. The
     assertion pins the new opening word for word; the four assurances are held by the check above, unchanged.
     30 Dec 2026 (ACQ-2076): version 3, the proposal's draft: "Hi there," / two weeks ago, the list, write once / one
     question / "Warmly," and the signature / the required lines. Before: the opening "Hello, two weeks ago you asked ...",
     the invitation and the one-word replies, the default line before the signature. */
  check("the later message is word for word, with the signature and the default line", A.followUpText({ care: "assisted" }, 19) === A.followUpLead({ care: "assisted" }, 19) + "\n\nWarmly,\nJoseph Gonzales\nEvanston Senior Care Guide\n\nNothing else is sent unless you reply, and your reply goes to no community.\n\n" + A.DEFAULT_LINE + "\n"
    && A.followUpText().startsWith("Hi there,\n\nTwo weeks ago I sent you the list you asked for, and you said I could write once."));
  /* ---- ACQ-2070 (30 Dec 2026): the invitation to ask for help comparing, once on each of the five things a family sees ---- */
  {
    const D = await import(join(ROOT, "tools/help_list_pdf.mjs"));
    const times = (h, s) => h.split(s).length - 1;
    const strip = (h) => h.replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/\s+/g, " ");
    let n = 0, bad = [];
    for (const care of Object.keys(A.CARE)) for (const towns of townSets) for (const when of Object.keys(A.WHEN)) for (const budget of Object.keys(A.BUDGET)) for (const followUp of [false, true]) {
      const req = { care, towns, when, budget, pay: ["unsure"], followUp }, id = `${care}/${towns.length}/${when}/${budget}/${followUp}`;
      let made, b, doc, page; try { made = A.answer(T, req, day); b = A.note(T, req, day, made); doc = D.html(D.build(req, day, T)); page = A.pageHtml(T, req, made); } catch (e) { bad.push("build " + id + " " + e.message); continue; }
      n++;
      /* 30 Dec 2026 (ACQ-2076): in the note (version 3) the tailored question replaces the invitation. Before: the note
         held A.OFFER once and ended with A.OFFER_MAIL, inside NOTE_WORDS.max. */
      if (times(b.text, A.OFFER) !== 0 || b.lead.endsWith(b.question) !== true || (b.lead.match(/\?/g) || []).length !== 1) bad.push("note " + id);
      if (b.leadWords < A.NOTE_WORDS.min || b.leadWords > A.NOTE_WORDS.flex) bad.push("note words " + b.leadWords + " " + id);
      if (b.summary.some((x) => x.includes(A.OFFER))) bad.push("the page summary repeats the note's question " + id);
      const first = doc.split('class="pb"')[0];
      if (times(doc, A.OFFER) !== 1 || times(first, A.OFFER) !== 1 || !first.includes(`<div class="offer"><b>${A.OFFER}</b><span>${A.OFFER_LIST}</span></div>`) || /Questions\? Reply/.test(doc)) bad.push("list " + id);
      const mail = `href="mailto:${A.OFFER_ADDRESS}?subject=Help%20comparing"`;
      if (times(page, A.OFFER) !== 1 || times(page, mail) !== 1 || !page.includes(`<p class="ha__offer-q">${A.OFFER}</p>`)) bad.push("page " + id);
      const tb = page.indexOf('class="ha__table"'), of = page.indexOf('class="ha__offer"'), q = page.indexOf('class="ha__q"');
      if (made.count && !(tb >= 0 && of > tb && (q < 0 || of < q))) bad.push("page order " + id);
      if (/<(form|button|input)\b/.test(page)) bad.push("the answer holds a control " + id);
      if (RANKS.test(strip(page).replace(/Nothing here is (a recommendation|ranked or recommended)/g, ""))) bad.push("ranking word on the page " + id);
    }
    check("the invitation over the 960: not in the note (its own question instead), once on the list's first page, once in the page's answer after the table", n === 960 && bad.length === 0, `${n} built; ` + bad.slice(0, 4).join(" | "));
    /* 30 Dec 2026 (ACQ-2076): the later message (version 3) asks the draft's own question. Before: it held A.OFFER once. */
    check("the invitation in the later message: not there (its own one question), inside NOTE_WORDS", times(A.followUpText(), A.OFFER) === 0 && (A.FOLLOW_UP.match(/\?/g) || []).length === 1 && A.wordCount(A.FOLLOW_UP) <= A.NOTE_WORDS.max && A.wordCount(A.FOLLOW_UP) >= A.NOTE_WORDS.min, A.wordCount(A.FOLLOW_UP) + " words");
    const hp = readFileSync(join(ROOT, "help/index.html"), "utf8"), facts = (hp.match(/<ul class="help__facts">([\s\S]*?)<\/ul>/) || ["", ""])[1];
    check("one line before the form, with the three ticks: help comparing can be asked for, nothing depends on it", times(hp, A.OFFER_FORM) === 1 && facts.includes(`<li>${A.OFFER_FORM}</li>`) && (facts.match(/<li>/g) || []).length === 4 && hp.indexOf(A.OFFER_FORM) < hp.indexOf('<form id="help-form"'));
    check("the invitation's words promise nothing more and rank nothing", ![A.OFFER, A.OFFER_MAIL, A.OFFER_LIST, A.OFFER_FORM].some((x) => RANKS.test(x) || /\b(today|now|soon|only|hurry|last|few|deadline|spots?|openings?)\b/i.test(x)));
  }
  reset(); const r = await (await post(good)).json();
  const live = stops(() => A.answer(two, base, F.chicagoDay(Date.now()))) === "";
  if (live) {
    const t = mails[0].text, nt = A.note(T, { ...base, followUp: true }, F.chicagoDay(Date.now()));
    check("the mailbox gets the note under 'the answer', the file to attach and the choices as codes", t.includes("----- the answer -----") && t.includes("Attach: " + nt.file) && /^Your-(memory-care|assisted-living|senior-living)-list-\d{4}-\d\d-\d\d\.pdf$/.test(nt.file) && /CODES: \{"care":/.test(t) && t.includes(nt.lead) && !t.includes("ASK EACH ONE FIRST") && t.includes("node tools/help_list_pdf.mjs '"));
    check("the document is made for the Chicago day of the note and its file", t.includes("node tools/help_list_pdf.mjs '" + nt.codes + "' " + F.chicagoDay(Date.now()) + " (it writes " + nt.file + ")") && nt.day === F.chicagoDay(Date.now()));
    check("the codes hold the choices and nothing of the person", !/family@|reference|[0-9A-F]{6}"/.test(t.match(/CODES: (.*)/)[1]));
    /* 30 Dec 2026 (ACQ-2076): the mailbox now carries the later message built from the request (kind of care, number of
       places), the same text note() returns as followUp. Before: the generic A.FOLLOW_UP. */
    check("asked for, the later message is in the mail with its day", t.includes("----- the later message, on or after ") && t.includes(nt.followUp) && nt.followUp !== A.followUpText());
    /* 30 Dec 2026 (ACQ-2076): the summary is the note's sentences of fact (version 3); where the note has one line per
       place, the summary names them in its sentence. Before: every summary sentence, with "The list below" read as "The
       attached list", stood in the note as it is. */
    check("the page gets the same summary first", Array.isArray(r.answer.summary) && r.answer.summary.length >= 2 && JSON.stringify(r.answer.summary) === JSON.stringify(nt.summary)
      && r.answer.summary.every((x) => /[.]$/.test(x) && !/\n|\?|attach/.test(x) && (nt.lead.includes(x.replace(/^The list below has /, "I've attached ")) || /: .*\)\.$/.test(x))));
  } else check("records too old today: the note is not tested through the function", true);
}

/* ---- 4. THE PAGE ---- */
const html = readFileSync(join(ROOT, "_dist/help/index.html"), "utf8"), flat = html.replace(/\s+/g, " ");
check("the page and the build are the same file", html === readFileSync(join(ROOT, "help/index.html"), "utf8"));
check("the box shows the consent the function stores", flat.includes("<span>" + F.CONSENT_STATEMENT.replace(/'/g, "&rsquo;") + "</span>"));
check("no field for a name, a phone number or free words", !/<textarea|type="tel"|name="(?:first|last|phone|name|message)/i.test(html) && (html.match(/type="email"/g) || []).length === 1);
check("both ticks start empty", !/id="help-(?:later|consent)"[^>]*checked/.test(html));
check("the page says which places are on the list, what the list cannot tell, and that nothing is passed on", flat.includes(A.RULE.replace(/'/g, "&rsquo;")) && A.LIMITS.every((l) => flat.includes(l.replace(/'/g, "&rsquo;")))
  && flat.includes(A.NOT_TOTAL) && /Your request is passed to no community\./.test(flat) && /It is passed to no community\./.test(flat));
const notice = readFileSync(join(ROOT, "_dist/privacy.html"), "utf8").replace(/\s+/g, " ");
check("the privacy notice names the six counts, says nothing is passed to a community, and gives the 30 days", /six steps: the page being opened, the first choice, the email field being reached, the button being pressed, the request being saved, and a link or phone number in the answer being followed/.test(notice)
  && /Passing anything to a community would take your own separate permission, naming that community\. This guide does not ask for it, and the form has no box for it\./.test(notice) && notice.includes(`deletes it there automatically after ${F.KEEP_DAYS} days`));
{
  const js = readFileSync(join(ROOT, "help.js"), "utf8"), sent = [...js.matchAll(/mark\("\/t\/(help-[a-z]+)\.txt"\)/g)].map((m) => m[1]);
  check("the script sends those six counts and no other", JSON.stringify([...new Set(sent)].sort()) === JSON.stringify(["help-email", "help-out", "help-saved", "help-started", "help-tried", "help-view"]) && !/localStorage|sessionStorage|document\.cookie|indexedDB/.test(js));
}

const { chromium } = createRequire(import.meta.url)("playwright");
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".txt": "text/plain", ".png": "image/png", ".ico": "image/x-icon" };
const dist = join(ROOT, "_dist"), marks = [];
let posted = [];
const server = createServer(async (req, res) => {
  const u = new URL(req.url, "http://x");
  if (u.pathname === "/api/find-help") {
    let body = ""; for await (const c of req) body += c;
    if (req.method === "POST") posted.push(JSON.parse(body));
    const r = await F.default(new Request("http://x" + req.url, { method: req.method, ...(req.method === "POST" ? { body } : {}) }));
    res.writeHead(r.status, { "Content-Type": "application/json" }); return res.end(await r.text());
  }
  if (u.pathname.startsWith("/t/")) marks.push(u.pathname.slice(3) + u.search);
  let f = join(dist, decodeURIComponent(u.pathname)); if (u.pathname.endsWith("/")) f = join(f, "index.html");
  if (!f.startsWith(dist) || !existsSync(f) || statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": TYPES[extname(f)] || "application/octet-stream" }); res.end(readFileSync(f));
});
await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
const BASE = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch();
async function open(path) {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  await ctx.route((u) => !u.href.startsWith(BASE), (r) => r.abort());
  const page = await ctx.newPage(), errors = []; page.on("pageerror", (e) => errors.push(String(e)));
  await page.goto(BASE + path, { waitUntil: "load" }); await page.waitForTimeout(250);
  return { ctx, page, errors };
}
reset();
{
  const { ctx, page, errors } = await open("/help/?care=memory&ref=harness-tag");
  check("a link can bring the kind of care", await page.isChecked('input[name="care"][value="memory"]'));
  check("no sideways scroll on a phone", await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  const small = await page.$$eval(".help__opt span, .help__all, #help-send, #help-email", (e) => e.map((x) => x.getBoundingClientRect().height).filter((h) => h < 48).length);
  check("every choice, the field and the button are at least 48px high", small === 0, String(small));
  await page.click("#help-send"); await page.waitForTimeout(200);
  const bad = await page.$$eval(".help__err:not([hidden])", (e) => e.map((x) => x.id.slice(4)));
  check("an incomplete form names each missing answer beside its question", JSON.stringify(bad) === JSON.stringify(["towns", "when", "budget", "pay", "email", "consent"]), bad.join());
  check("and sends nothing", posted.length === 0);
  check("the first missing answer has the focus and is on screen", await page.evaluate(() => { const a = document.activeElement, r = document.querySelector("#q-towns").getBoundingClientRect(); return a.name === "towns" && r.top >= 0 && r.top < innerHeight; }));
  for (const t of ["Glenview", "Northbrook"]) await page.click(`.help__opt:has(input[value="${t}"])`);
  for (const s of ['input[name="when"][value="now"]', 'input[name="budget"][value="7to10"]', 'input[name="pay"][value="own"]']) await page.click(`.help__opt:has(${s})`);
  await page.fill("#help-email", "family@example.org"); await page.click("#help-consent");
  check("a filled answer clears its message", (await page.$$(".help__err:not([hidden])")).length <= 1);
  await page.click("#help-send"); await page.waitForSelector("#help-answer:not([hidden])");
  check("the request sent is the choices, the address and the two ticks, nothing else", posted.length === 1 && JSON.stringify(Object.keys(posted[0]).sort()) === JSON.stringify(["budget", "care", "consent", "email", "followUp", "pay", "towns", "website", "when"]) && posted[0].website === "" && posted[0].followUp === false);
  const live = stops(() => A.answer(two, base, F.chicagoDay(Date.now()))) === "";
  const seen = await page.evaluate(() => ({ h: document.querySelector("#answer-h").textContent, when: document.querySelector("#answer-when").textContent, body: document.querySelector("#answer-body").innerText, foot: document.querySelector("#answer-foot").textContent, form: document.querySelector("#help-form").checkVisibility(), top: document.querySelector("#help-answer").getBoundingClientRect().top }));
  check("the answer, or the day it comes, shows in place of the form", !seen.form && seen.top >= 0 && seen.top < 300 && (live ? seen.h === "The places that fit" && /Emerald Place/.test(seen.body) : /Your request is in/.test(seen.h)), JSON.stringify([seen.h, seen.top]));
  check("it says where the copy goes, by when, and gives the reference", /family@example\.org by the end of \w+ \d+, \d{4}/.test(seen.when) && /Your reference is [0-9A-F]{6}/.test(seen.foot), seen.when);
  check("the copy is said to be a short note with the full list attached", live ? /A short note with the full list attached comes to family@example\.org/.test(seen.when) : true, seen.when);
  check("the answer on the screen starts with the finding, then the table with numbers that dial, the three questions, each place folded", live ? await page.evaluate(() => {
    const b = document.querySelector("#answer-body .ha"); if (!b) return false;
    const kids = [...b.children].map((e) => e.className || e.tagName.toLowerCase());
    const f = b.querySelector(".ha__finding"), t = b.querySelector(".ha__table"), q = b.querySelector(".ha__q"), d = b.querySelectorAll("details.ha__place");
    return kids[0] === "ha__count" && kids[1] === "ha__finding" && !!t && f.compareDocumentPosition(t) & 4 && t.compareDocumentPosition(q) & 4
      && t.querySelectorAll('a[href^="tel:+1"]').length === t.querySelectorAll("tbody tr").length && d.length === t.querySelectorAll("tbody tr").length
      && [...d].every((x) => !x.open) && !b.querySelector("details.ha__more").open; }) : true);
  check("the answer at 390 px: nothing wider than the screen, every link and number at least 44 px high", live ? await page.evaluate(() => {
    document.querySelectorAll("#answer-body details").forEach((d) => (d.open = true));
    const wide = document.documentElement.scrollWidth > innerWidth;
    const low = [...document.querySelectorAll("#answer-body a, #answer-body summary")].filter((a) => a.getBoundingClientRect().height < 44);
    document.querySelectorAll("#answer-body details").forEach((d) => (d.open = false));
    return !wide && low.length === 0; }) : true);
  check("the page shows the author's work once", (await page.evaluate(() => (document.body.innerText.match(/works at Westminster Place/g) || []).length)) === 1);
  await page.evaluate(() => { const a = document.querySelector("#answer-body a"); a.addEventListener("click", (e) => e.preventDefault()); a.click(); a.click(); });
  await page.waitForTimeout(150);
  const steps = marks.filter((m) => m.startsWith("help-")).sort();
  check("six counts, each once, with the arrival note and no answer in them", JSON.stringify(steps) === JSON.stringify(["email", "out", "saved", "started", "tried", "view"].map((n) => `help-${n}.txt?s=harness-tag`)), steps.join(" "));
  check("nothing but the note travels with a count", marks.every((m) => /^[a-z0-9-]+\.txt\?s=[a-z0-9-]+$/.test(m)), marks.join(" "));
  check("no page error", errors.length === 0, errors.join(" | "));
  await ctx.close();
}
{
  const { ctx, page } = await open("/help/");
  await page.click("#all-towns");
  check("one button chooses all the towns, and again none", (await page.$$('input[name="towns"]:checked')).length === A.TOWNS.length && await page.click("#all-towns").then(async () => (await page.$$('input[name="towns"]:checked')).length === 0));
  await ctx.close();
}
{
  process.env.FIND_HELP_ENABLED = "false";
  const { ctx, page } = await open("/help/");
  await page.waitForTimeout(200);
  check("switched off: the page says so and shows no form", await page.evaluate(() => document.querySelector("#help-closed").checkVisibility() && !document.querySelector("#help-form").checkVisibility()));
  await ctx.close();
}
/* ---- 5. THE DOCUMENT (tools/help_list_pdf.mjs): a rendered one, like the other sheets' tests ---- */
{
  const { execFileSync } = await import("node:child_process");
  const T = PLACES.map((p) => ({ ...p, read_by: ["a", "b"], own_site_by: ["a", "b"], ltc_by: ["a", "b"] })), day = [...new Set(T.map((p) => p.read))].sort().pop();
  const D = await import(join(ROOT, "tools/help_list_pdf.mjs"));
  const out = mkdtempSync(join(tmpdir(), "help-list-"));
  let okAll = true, why = "";
  for (const req of [{ care: "assisted", towns: ["Evanston"], when: "now", budget: "5to7", pay: ["own"], followUp: false }, { care: "unsure", towns: A.TOWNS, when: "learning", budget: "unsure", pay: ["unsure"], followUp: true }, { care: "memory", towns: ["Bannockburn"], when: "soon", budget: "u5", pay: ["medicaid"], followUp: false }]) {
    let b; try { b = D.build(D.request(JSON.stringify(req)), day); } catch (e) { if (e instanceof A.Stop) { why = "records not read twice on this branch: " + e.message; continue; } throw e; }
    const file = join(out, b.file); await D.pdf(b, file);
    const info = execFileSync("pdfinfo", [file]).toString(), text = execFileSync("pdftotext", ["-layout", file, "-"]).toString().replace(/\s+/g, " ");
    const places = b.made.secs.filter((s) => s.places).flatMap((s) => s.places.map((p) => p.name));
    const ok = /Tagged:\s+yes/.test(info) && /612 x 792/.test(info) && places.every((x) => text.includes(x)) && text.includes("passed to no community") && text.includes(A.SAID) && text.includes(A.DEFAULT_LINE)
      && (!places.length || (text.includes("Three questions for your first call") && text.includes("Addresses and State records") && /Tap a phone number to call/.test(text))) && text.includes("Good to know")
      && !/@|reference/i.test(text.replace(/hello@evanstonseniorcareguide\.com/g, ""));
    if (!ok) { okAll = false; why += " " + req.care + "/" + req.towns.length; }
  }
  rmSync(out, { recursive: true, force: true });
  check("the document: tagged, Letter, every place, the safeguards, the summary page first, nothing of the person", okAll, why);
  check("the document tool refuses a field the form does not have", (() => { try { D.request('{"care":"assisted","towns":["Evanston"],"when":"now","budget":"5to7","pay":["own"],"followUp":false,"email":"a@b.co"}'); return false; } catch (e) { return true; } })());
}
await browser.close(); server.close(); console.error = log; rmSync(COPY, { recursive: true, force: true });
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
