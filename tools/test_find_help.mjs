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
/* 2 Jan 2027 (ESCG worker ACQ-2118): the newest day an entry was read, not the first entry's: the entries of Des Plaines,
   Niles, Norridge and Park Ridge were read on another day than the others, and a day before their read is no "today". */
const day = [...new Set(PLACES.map((p) => p.read))].sort().pop();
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
  check("one more message is announced only when asked for", /one more message comes in about three days/.test(an({ followUp: true }).text) && !/three days|two weeks/.test(an().text));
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
  check("a license whose last day has passed is shown as the record of its day", (gone.text.match(/That is the record as read on [A-Z][a-z]+ \d+, \d{4}: ask for the license that applies now/g) || []).length === two.filter((p) => p.town === "Glenview" && !p.license_next && gone.text.includes(p.name + "\n")).length && ((x) => (x.text.match(/That is the record as read on/g) || []).length
    /* 2 Jan 2027 (ESCG worker ACQ-2118): on the newest read day a license on the record may already have ended (Arbor
       Terrace Glenview's, 29 Dec 2026); the answer marks exactly those, and no other. */
    === two.filter((p) => base.towns.includes(p.town) && !p.license_next && p.license.to < day && x.text.includes(p.name + "\n")).length)(an()));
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
      if (req.care !== "unsure" && A.BUDGET[req.budget] && ["below", "inside", "above"].includes(g.where) && r.tag !== (g.where === "inside" ? "In" : g.where[0].toUpperCase() + g.where.slice(1)) + " range") bad("a row's range mark is not the answer's own", x.name);
      if (req.care !== "unsure" && g.where === "silent" && r.posted) bad("a row shows a price the answer says is not posted", x.name); }
    if (R.some((r) => r.tag && (req.care === "unsure" || !A.BUDGET[req.budget]))) bad("a range mark without a range");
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
  let n = 0, bad = [], minW = 999, maxW = 0;
  for (const care of Object.keys(A.CARE)) for (const towns of townSets) for (const when of Object.keys(A.WHEN)) for (const budget of Object.keys(A.BUDGET)) for (const followUp of [false, true]) {
    const req = { care, towns, when, budget, pay: ["unsure"], followUp }, id = `${care}/${towns.length}/${when}/${budget}/${followUp}`;
    let made, b; try { made = A.answer(T, req, day); b = A.note(T, req, day, made); } catch (e) { bad.push("build " + id + " " + e.message); continue; }
    n++; minW = Math.min(minW, b.leadWords); maxW = Math.max(maxW, b.leadWords);
    if (b.leadWords < A.NOTE_WORDS.min || b.leadWords > A.NOTE_WORDS.max) bad.push("words " + b.leadWords + " " + id);
    if ((b.lead.match(/\?/g) || []).length !== 1) bad.push("questions " + id);
    if (RANKS.test(b.lead) || b.summary.some((t) => RANKS.test(t))) bad.push("a word that ranks or promises " + id + ": " + (b.lead.match(RANKS) || b.summary.join(" ").match(RANKS))[0]);
    for (const m of b.lead.matchAll(/([A-Z][^.:;]*?) \(from (\$[\d,]+)\)/g)) { const pair = `${m[1].replace(/^.*: /, "").replace(/^and /, "")} (from ${m[2]})`.replace(/^.*(?:, | and )(?=[A-Z])/, ""); if (!made.text.includes(pair)) bad.push("pair not in the answer " + id + " " + pair); }
    if (/Westminster Place/.test(b.lead) || T.filter((p) => p.same_operator).some((p) => b.lead.includes(p.name))) bad.push("names a place of the disclosure sentence " + id);
    if (made.count && !new RegExp(made.count === 2 ? "has both " : `(has all ${made.count} |has the one )`).test(b.lead)) bad.push("count " + id);
    if (/\ball 2\b/.test(b.lead) || (made.count === 1 && /posts no .*price/.test(b.lead) && /posted price/.test(b.lead))) bad.push("a count or a price said two ways " + id);
    for (const t of [A.DEFAULT_LINE, A.SAID + " Full disclosure: " + A.SITE + "/sourcing/#disclosure", "read with AI tools", "reply DELETE", A.TRUST, followUp ? "one more message comes in about three days" : "Nothing more is sent unless you reply."]) if (!b.text.includes(t)) bad.push("missing " + t.slice(0, 30) + " " + id);
    if (!b.text.trim().endsWith(A.DEFAULT_LINE)) bad.push("last line " + id);
    if (JSON.stringify(JSON.parse(b.codes)) !== JSON.stringify({ care, towns: [...towns].sort(), when, budget, pay: ["unsure"], followUp })) bad.push("codes " + id);
    docCheck(D.build(req, day, T), req, id);
    pageCheck(req, made, id);
  }
  check("the note: 960 choices built, 50 to 80 words before the signature, one question, the required lines", n === 960 && bad.length === 0 && A.NOTE_WORDS.min === 50 && A.NOTE_WORDS.max === 80, `${n} built, words ${minW}-${maxW}; ` + bad.slice(0, 4).join(" | "));
  check("the page's answer for each of the 960: every line, fact, link and number of the answer, no ranking word", pageBad.length === 0, pageBad.length + ": " + pageBad.slice(0, 3).join(" | "));
  check("the list of each of the 960: every fact and link of the answer, the range marks the answer's own, the disclosure, no ranking word", docBad.length === 0, docBad.length + ": " + docBad.slice(0, 3).join(" | "));
  {
    const none = A.note(T, { care: "memory", towns: ["Bannockburn"], when: "soon", budget: "u5", pay: ["medicaid"], followUp: false }, day);
    check("no place in the towns chosen: the page's summary names the other towns itself", none.summary.some((x) => /other towns this guide covers: [A-Z]/.test(x)) && !none.summary.some((x) => /attached|list below names/.test(x)), none.summary.join(" "));
  }
  /* ---- ACQ-2116 (2 Jan 2027): the note's subject names only chosen towns with a match; the sentence about the
     attachment names a chosen town with none. Every pair of towns, both kinds of care. ---- */
  {
    let pn = 0, pBad = [];
    for (const care of ["assisted", "memory"]) for (let i = 0; i < A.TOWNS.length; i++) for (let j = i + 1; j < A.TOWNS.length; j++) {
      const towns = [A.TOWNS[i], A.TOWNS[j]], req = { care, towns, when: "soon", budget: "5to7", pay: ["own"], followUp: false }, id = care + "/" + towns.join("+");
      let b; try { b = A.note(T, req, day); } catch (e) { pBad.push("build " + id + " " + e.message); continue; }
      pn++;
      const have = towns.filter((t) => T.some((p) => p.town === t && b.listed.some((x) => x.name === p.name))), none = towns.filter((t) => !have.includes(t));
      if (JSON.stringify([...b.placeTowns].sort()) !== JSON.stringify([...have].sort())) pBad.push("placeTowns " + id);
      if (!b.listed.length) continue;
      for (const t of none) if (b.subject.includes(t)) pBad.push("subject names a town with none " + id + ": " + b.subject);
      for (const t of have) if (!b.subject.includes(t)) pBad.push("subject leaves out a town with a match " + id + ": " + b.subject);
      if (none.length && !b.lead.includes("; none is in " + none[0] + ".")) pBad.push("the attachment sentence does not say which town has none " + id);
      if (!none.length && /; none is in /.test(b.lead)) pBad.push("says none where every town has one " + id);
      if (b.leadWords < A.NOTE_WORDS.min || b.leadWords > A.NOTE_WORDS.max) pBad.push("words " + b.leadWords + " " + id);
    }
    check("every pair of towns, assisted and memory care: the subject names only towns with a match, the note names the town with none", pn === A.TOWNS.length * (A.TOWNS.length - 1) && pBad.length === 0, pn + " built; " + pBad.slice(0, 3).join(" | "));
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
      const shouldName = care !== "unsure" && !!A.BUDGET[budget] && made.count > 1 && inside.length >= 1 && inside.length <= 2 && !inside.some((x) => own(x.name));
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
    /* 1 Jan 2027: the later message after about three days, by the kind of care; one question, no answer needed. */
    for (const care of Object.keys(A.CARE)) { const fu = A.followUpLead(care), fw = A.wordCount(fu), ft = A.followUpText(care);
      check("the later message (" + care + "): inside NOTE_WORDS, one question, names the permission, wants no answer, signature, the default line", fw >= A.NOTE_WORDS.min && fw <= A.NOTE_WORDS.max
        && (fu.match(/\?/g) || []).length === 1 && fu.includes("A few days ago you asked for " + A.FOLLOW_UP_KIND[care] + " and said I could write once more.")
        && fu.includes("If you are all set, there is no need to reply.") && ft.endsWith("\n\nWarmly,\nJoseph Gonzales\nFounder, Evanston Senior Care Guide\n\n" + A.DEFAULT_LINE + "\n") && !/two weeks/.test(ft), fw + " words"); }
    const dek = (readFileSync(join(ROOT, "help/index.html"), "utf8").match(/<p class="hub__dek">([^<]*)<\/p>/) || [])[1] || "";
    const sentences = dek.replace(/&rsquo;/g, "'").split(/(?<=\.) /);
    check("the first paragraph of /help/: short sentences (at most 25 words), what to do, what shows, and when", sentences.length >= 3 && sentences.every((x) => A.wordCount(x) <= 25)
      && /five short questions/.test(dek) && /email address/.test(dek) && /phone number/.test(dek) && /starting price/.test(dek) && /State.{1,7}s record/.test(dek)
      && /on this page at once/.test(dek), sentences.map((x) => A.wordCount(x)).join(","));
  }
  /* 2 Jan 2027: the exception (the answer by email while the records are being read again) stands beside the email box. */
  check("beside the email box: the note and the exception, both by the end of the next working day", /<p class="help__hint" id="hint-email">[^<]*end of the next working day\. While its records are being read again, the answer comes by email by then instead\.<\/p>/
    .test(readFileSync(join(ROOT, "help/index.html"), "utf8")));
  check("a word that ranks or promises fails the test", RANKS.test("This is the best place for your mother.") && RANKS.test("We recommend two of them.") && !RANKS.test("There are 4 State-licensed places for assisted living in Evanston."));
  /* 30 Dec 2026 (ACQ-2066): the later message was shortened to the note's own limits (it read "... and allowed one later
     message. This is it. Did the list help? ..." in 83 words); this assertion pins the new opening word for word, and the
     check after it holds the limits, the one question and the four assurances.
     30 Dec 2026 (ACQ-2070): its one question is now the owner's invitation (A.OFFER), in place of "Did the list help? One
     word is enough: ..."; "a list of senior living places" became "a list of places" to stay inside NOTE_WORDS. The
     assertion pins the new opening word for word; the four assurances are held by the check above, unchanged. */
  check("the later message is word for word", A.followUpLead("memory") === "Hi there,\n\nA few days ago you asked for a memory care list and said I could write once more.\n\nHow is the search going? If it would help, I can narrow the list, explain the costs, or put together questions for the places you are considering. A few words is enough. If you are all set, there is no need to reply.");
  { const h = readFileSync(join(ROOT, "help/index.html"), "utf8"), pv = readFileSync(join(ROOT, "staged/privacy.html"), "utf8").replace(/\s+/g, " ");
    check("the box, its words and the privacy page say the same: three days, one message, not ticked before", h.includes('<input type="checkbox" id="help-later" /><span>You may write to me once more, in about three days, to help me narrow the list. (Optional)</span>')
      && pv.includes("one is sent about three days later (about two weeks later if you asked before January 1, 2027), and no more.")); }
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
      if (times(b.text, A.OFFER) !== 1 || !b.lead.endsWith(A.OFFER_MAIL) || (b.lead.match(/\?/g) || []).length !== 1) bad.push("note " + id);
      if (b.leadWords < A.NOTE_WORDS.min || b.leadWords > A.NOTE_WORDS.max) bad.push("note words " + b.leadWords + " " + id);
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
    check("the invitation over the 960: once in the note as its one question, once on the list's first page, once in the page's answer after the table", n === 960 && bad.length === 0, `${n} built; ` + bad.slice(0, 4).join(" | "));
    check("the later message carries its own question, not the invitation", Object.keys(A.CARE).every((c) => times(A.followUpText(c), A.OFFER) === 0));
    /* 2 Jan 2027: the four ticks became one short paragraph, so that on a phone the first question stands on the first screen. */
    const hp = readFileSync(join(ROOT, "help/index.html"), "utf8"), facts = (hp.match(/<p class="help__promise">([\s\S]*?)<\/p>/) || ["", ""])[1];
    check("before the form, with what it costs and asks: help comparing can be asked for, nothing depends on it", times(hp, A.OFFER_FORM) === 1 && facts.endsWith(A.OFFER_FORM) && /^<strong>Free\. No name, no phone number, no calls\.<\/strong> Your request is passed to no community\./.test(facts) && hp.indexOf(A.OFFER_FORM) < hp.indexOf('<form id="help-form"'));
    check("the order of the list stands in the form, above the button", /alphabetical order\. Nothing is ranked\.<\/p>\s*<p><button/.test(hp));
    check("before the first question: at most 80 words with the disclosure", A.wordCount(hp.slice(hp.indexOf('<p class="hub__dek">'), hp.indexOf('<div id="help-closed"')).replace(/<[^>]+>/g, " ")) <= 80, String(A.wordCount(hp.slice(hp.indexOf('<p class="hub__dek">'), hp.indexOf('<div id="help-closed"')).replace(/<[^>]+>/g, " "))));
    check("the invitation's words promise nothing more and rank nothing", ![A.OFFER, A.OFFER_MAIL, A.OFFER_LIST, A.OFFER_FORM].some((x) => RANKS.test(x) || /\b(today|now|soon|only|hurry|last|few|deadline|spots?|openings?)\b/i.test(x)));
  }
  reset(); const r = await (await post(good)).json();
  const live = stops(() => A.answer(two, base, F.chicagoDay(Date.now()))) === "";
  if (live) {
    const t = mails[0].text, nt = A.note(T, { ...base, followUp: true }, F.chicagoDay(Date.now()));
    check("the mailbox gets the note under 'the answer', the file to attach and the choices as codes", t.includes("----- the answer -----") && t.includes("Attach: " + nt.file) && /^Your-(memory-care|assisted-living|senior-living)-list-\d{4}-\d\d-\d\d\.pdf$/.test(nt.file) && /CODES: \{"care":/.test(t) && t.includes(nt.lead) && !t.includes("ASK EACH ONE FIRST") && t.includes("node tools/help_list_pdf.mjs '"));
    check("the document is made for the Chicago day of the note and its file", t.includes("node tools/help_list_pdf.mjs '" + nt.codes + "' " + F.chicagoDay(Date.now()) + " (it writes " + nt.file + ")") && nt.day === F.chicagoDay(Date.now()));
    check("the codes hold the choices and nothing of the person", !/family@|reference|[0-9A-F]{6}"/.test(t.match(/CODES: (.*)/)[1]));
    check("asked for, the later message is in the mail with its day", t.includes("----- the later message, on or after ") && t.includes(A.followUpText(base.care).trim()));
    { const d0 = Date.parse(F.chicagoDay(Date.now()) + "T12:00:00Z"), d3 = new Date(d0 + 3 * 86400000).toISOString().slice(0, 10); check("its day is the third after the request", t.includes("on or after " + A.words(d3) + " -----")); }
    check("the page gets the same summary first", Array.isArray(r.answer.summary) && r.answer.summary.length >= 2 && r.answer.summary.every((x) => nt.lead.includes(x.replace("The list below", "The attached list").replace("the list below names", "the attached page names"))));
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
