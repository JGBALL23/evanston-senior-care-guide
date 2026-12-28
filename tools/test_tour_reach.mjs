/* Offline regression test: what the page DOES around the tour form.

   Run:  node tools/test_tour_reach.mjs     (serves _dist on 127.0.0.1)

   Why it exists. On 9 December 2026 one labelled submission was put through
   the live site end to end, on the owner's word. The chain worked. Four
   things around it did not, and test.js can only read source for them:

     1. a finished result had no way to the tour form but scrolling about
        three phone screens, and the "Ask about a tour" links reloaded the
        page and threw the result away (the inquiry then said "assessment
        not taken" about someone who had taken it);
     2. after a save on a 390x844 phone the confirmation headline was 236px
        above the visible screen;
     3. "form view" and "Westminster card view" were marked the instant a
        result rendered, so they counted results, not views; the no-need
        result was not marked at all;
     4. the rehabilitation rule could not fire for the lowest medical answer.

   Uses the preinstalled Playwright Chromium. Touches no live site and sends
   nothing anywhere: the page is served from _dist, the tally files come from
   the local server, and the one POST the form makes is answered here, inside
   the test. It proves what the page shows and requests, nothing about people. */
import { createServer } from "node:http";
import { existsSync, readFileSync, statSync } from "node:fs";
import { join, extname, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const HARNESS_UA = "ESCG-harness/1 (automated test; +https://evanstonseniorcareguide.com/)";
const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const { chromium } = createRequire(import.meta.url)("playwright");

const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript",
  ".txt": "text/plain", ".png": "image/png", ".ico": "image/x-icon", ".svg": "image/svg+xml" };
function serveDist() {
  const dist = join(ROOT, "_dist");
  const server = createServer((req, res) => {
    let p = decodeURIComponent(new URL(req.url, "http://x").pathname);
    if (p.endsWith("/")) p += "index.html";
    let f = join(dist, p);
    if (!f.startsWith(dist)) { res.writeHead(403); return res.end(); }
    if (existsSync(f) && statSync(f).isDirectory()) f = join(f, "index.html");
    if (!existsSync(f)) { res.writeHead(404); return res.end("not found"); }
    res.writeHead(200, { "Content-Type": TYPES[extname(f)] || "application/octet-stream", "Cache-Control": "no-store" });
    res.end(readFileSync(f));
  });
  return new Promise((ok) => server.listen(0, "127.0.0.1", () => ok(server)));
}

let pass = 0, fail = 0;
function check(name, ok, detail = "") {
  ok ? pass++ : fail++;
  console.log(`${ok ? "PASS" : "FAIL"}  ${name.padEnd(74)} ${detail}`);
}

const server = await serveDist();
const BASE = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch();

const PHONE = { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true };
const DESKTOP = { viewport: { width: 1366, height: 900 } };
const ASSISTED = [2, 0, 1, 1, 0, 3];
const SAVED = { ok: true, submissionId: "00000000-0000-4000-8000-0000000000aa",
  receivedAt: "2026-12-09T02:06:14.928Z", stored: true, verified: true, notification: "sent" };

/* reducedMotion makes every scroll instant (the stylesheet honours it), so a
   position read after an action is the final position, not a frame of a glide. */
async function open(path, device, { noObserver = false } = {}) {
  const ctx = await browser.newContext({ userAgent: HARNESS_UA, reducedMotion: "reduce", ...device });
  if (noObserver) await ctx.addInitScript(() => { delete window.IntersectionObserver; });
  const page = await ctx.newPage();
  const marks = [], posts = [], errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  page.on("request", (r) => {
    const u = new URL(r.url());
    if (u.pathname.startsWith("/t/")) marks.push(u.pathname.slice(3).replace(/\.txt$/, ""));
  });
  await page.route("**/api/plan-visit", async (route) => {
    let body = null; try { body = JSON.parse(route.request().postData() || "null"); } catch (e) { body = null; }
    posts.push(body);
    await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(SAVED) });
  });
  await page.goto(BASE + path, { waitUntil: "load" });
  return { ctx, page, marks, posts, errors };
}
const settle = (page, ms = 450) => page.waitForTimeout(ms);
const count = (marks, name) => marks.filter((m) => m === name).length;
async function finish(page, picks, audience = "parent") {
  await page.click(`#quiz [data-aud="${audience}"]`);
  for (const i of picks) await page.click(`#quiz .opt[data-i="${i}"]`);
  await page.waitForSelector("#quiz .res__name");
  await settle(page);
}
const state = (page) => page.evaluate(() => {
  const nav = document.getElementById("nav");
  const navH = nav ? nav.getBoundingClientRect().height : 0;
  const box = (sel) => { const e = document.querySelector(sel); if (!e) return null;
    const r = e.getBoundingClientRect(); return { top: Math.round(r.top), bottom: Math.round(r.bottom), h: Math.round(r.height) }; };
  const first = box('#plan-form [name="firstName"]');
  return {
    navH: Math.round(navH), vh: window.innerHeight, url: location.pathname + location.search + location.hash,
    name: (document.querySelector("#quiz .res__name") || {}).innerText || null,
    level: typeof resultLevelId === "undefined" ? null : resultLevelId,
    section: box("#plan-visit"), first,
    firstHalfSeen: first ? (Math.min(first.bottom, window.innerHeight) - Math.max(first.top, navH)) >= first.h / 2 : false,
    done: box("#plan-form .plan__done-h"),
    focusOnDone: !!document.activeElement && document.activeElement.classList.contains("plan__done-h")
  };
});
const showFirstField = async (page) => {
  await page.evaluate(() => document.querySelector('#plan-form [name="firstName"]').scrollIntoView({ block: "center" }));
  await settle(page);
};
async function fillAndSend(page) {
  await page.fill('#plan-form [name="firstName"]', "TEST-DO-NOT-CONTACT");
  await page.fill('#plan-form [name="lastName"]', "HARNESS");
  await page.fill('#plan-form [name="email"]', "harness@example.invalid");
  await page.check("#plan-consent");
  await page.locator("#plan-form .plan__submit").scrollIntoViewIfNeeded();
  await page.click("#plan-form .plan__submit");
  await page.waitForSelector("#plan-form .plan__done-h");
  await settle(page);
}

/* ---- 1. A RESULT ON A PHONE: NOTHING IS "SEEN" UNTIL IT IS ON SCREEN ---- */
{
  const { ctx, page, marks, errors } = await open("/", PHONE);
  await finish(page, ASSISTED);
  let s = await state(page);
  check("a result renders with its form further down the page", s.name === "Assisted Living" && s.first && s.first.top > s.vh,
    `first field ${s.first ? s.first.top : "?"}px down a ${s.vh}px screen`);
  check("rendering a result makes the result mark", count(marks, "result-assisted") === 1, marks.join(" "));
  check("rendering a result is NOT a form view", count(marks, "plan-visit-form-view") === 0, marks.join(" "));
  check("rendering a result is NOT a Westminster card view", count(marks, "westminster-card-view") === 0);
  check("an assessment visitor never gets the direct-inquiry mark", count(marks, "direct-inquiry-form-view") === 0);
  /* 27 Dec 2026: the card and the form sit in one row that is closed until the visitor asks. */
  const row0 = await page.evaluate(() => {
    const d = document.querySelector("#quiz #ask-tour-row");
    const vis = (e) => !!e && typeof e.checkVisibility === "function" && e.checkVisibility();
    return { has: !!d, open: !!d && d.open, summary: d ? d.querySelector("summary").innerText.trim() : null,
      cardIn: !!d && !!d.querySelector(".wp"), formIn: !!d && !!d.querySelector("#plan-form"),
      cardOut: document.querySelectorAll("#quiz .wp").length - (d ? d.querySelectorAll(".wp").length : 0),
      cardSeen: vis(document.querySelector("#quiz .wp")), formSeen: vis(document.querySelector("#plan-form")),
      shown: Array.from(document.querySelectorAll("#quiz *")).filter((e) => vis(e) && e.children.length === 0).map((e) => e.textContent).join(" ") };
  });
  check("the result has one row for the tour, closed", row0.has && !row0.open, JSON.stringify({ has: row0.has, open: row0.open }));
  check("the row's label is 'Ask about a tour' and nothing more", row0.summary === "Ask about a tour", String(row0.summary));
  check("the card and the form are inside that row, and nowhere else in the result", row0.cardIn && row0.formIn && row0.cardOut === 0);
  check("neither the card nor the form is shown until the visitor asks", !row0.cardSeen && !row0.formSeen);
  check("the result as shown names no community", !/westminster|presbyterian/i.test(row0.shown), (row0.shown.match(/.{0,40}westminster.{0,40}/i) || [""])[0]);

  const link = page.locator("#quiz .res__next-tour");
  check("the result carries one button to the tour form", (await link.count()) === 1 &&
    (await link.getAttribute("href")) === "#plan-visit" && (await link.innerText()).trim() === "Ask about a tour");
  const lb = await link.boundingBox();
  check("that button is on the first screen of the result and thumb-sized", !!lb && lb.y < s.vh && lb.height >= 48,
    lb ? `top ${Math.round(lb.y)}px, ${Math.round(lb.height)}px high` : "missing");
  await link.click();
  await settle(page);
  s = await state(page);
  check("pressing it brings the form section to the top of the screen, below the bar",
    s.section && s.section.top >= s.navH && s.section.top <= s.navH + 60, `section top ${s.section ? s.section.top : "?"}px, bar ${s.navH}px`);
  check("the result is still there afterwards", s.name === "Assisted Living" && s.level === "assisted", `${s.name} / ${s.level}`);
  check("pressing it opens the row, and the card states the disclosure",
    await page.evaluate(() => { const d = document.querySelector("#ask-tour-row"); const c = document.querySelector("#quiz .wp");
      return !!d && d.open && !!c && c.checkVisibility() && /Disclosure: the author of this guide works at Westminster Place\. Full disclosure/.test(c.innerText.replace(/\s+/g, " ")); }));
  /* 27 Dec 2026: the label names no community, so what opens under it has to:
     the community by name and the author's employment, both shown, both
     before the button that sends anything. */
  const opened = await page.evaluate(() => {
    const row = document.querySelector("#ask-tour-row"); const send = row.querySelector("#plan-form .plan__submit");
    const flat = (e) => (e ? e.innerText.replace(/\s+/g, " ").trim() : "");
    const before = (e) => !!e && !!send && !!(e.compareDocumentPosition(send) & Node.DOCUMENT_POSITION_FOLLOWING);
    const seen = (e) => !!e && e.checkVisibility();
    const name = row.querySelector(".wp__name"), disc = row.querySelector(".wp__disclosure");
    const h = row.querySelector("#plan-visit .plan__h"), fd = row.querySelector("#plan-visit .plan__disclose");
    return { name: flat(name), nameOk: seen(name) && before(name), disc: flat(disc), discOk: seen(disc) && before(disc),
      h: flat(h), hOk: seen(h) && before(h), fd: flat(fd), fdOk: seen(fd) && before(fd), send: seen(send) };
  });
  check("opened: the community is named before the send button, in the card and in the form's heading",
    opened.send && opened.nameOk && opened.name === "Westminster Place" && opened.hOk && opened.h === "Ask Westminster Place about a tour",
    JSON.stringify([opened.name, opened.h]));
  /* 28 Dec 2026: said once in what is open. The card has it, so the form under
     it does not say it again; the form standing alone does (section 4). */
  check("opened: the author's employment is disclosed once before the send button, at the top of the row",
    opened.discOk && opened.disc === "Disclosure: the author of this guide works at Westminster Place. Full disclosure" &&
    opened.fdOk && /^This isn\u2019t an official Westminster site/.test(opened.fd) &&
    await page.evaluate(() => (document.querySelector("#ask-tour-row").innerText.match(/works at Westminster Place|I work at/g) || []).length) === 1,
    JSON.stringify([opened.disc.slice(0, 50), opened.fd.slice(0, 60)]));
  check("a form view is counted exactly when the first field is half on screen",
    count(marks, "plan-visit-form-view") === (s.firstHalfSeen ? 1 : 0),
    `first field ${s.firstHalfSeen ? "on" : "not yet on"} screen, ${count(marks, "plan-visit-form-view")} mark(s)`);
  await showFirstField(page);
  check("with the first field on screen the form view is counted once", count(marks, "plan-visit-form-view") === 1);
  await page.evaluate(() => window.scrollTo(0, 0)); await settle(page);
  await showFirstField(page);
  check("scrolling away and back does not count it again", count(marks, "plan-visit-form-view") === 1);
  /* Every scroll in this run is an instant jump, and none of them has put
     the card on screen yet: it sits above the form section. */
  check("the Westminster card is still uncounted while it has not been on screen",
    count(marks, "westminster-card-view") === 0, `${count(marks, "westminster-card-view")} mark(s)`);
  await page.evaluate(() => document.querySelector("#quiz .wp").scrollIntoView({ block: "start" })); await settle(page);
  check("the Westminster card is counted once when it is on screen", count(marks, "westminster-card-view") === 1);
  check("no page error on the result path", errors.length === 0, errors.join(" | "));
  await ctx.close();
}

/* ---- 2. A TOUR LINK KEEPS A FINISHED RESULT, AND THE SAVE IS VISIBLE ---- */
for (const [label, device] of [["phone", PHONE], ["desktop", DESKTOP]]) {
  const { ctx, page, marks, posts, errors } = await open("/?ref=harness-tag", device);
  await finish(page, ASSISTED);
  const tour = page.locator('a[href^="/?tour="]').first();
  check(`${label}: the page has an "Ask about a tour" link outside the result`, (await tour.count()) === 1 &&
    !(await tour.evaluate((a) => !!a.closest("#quiz"))));
  await tour.scrollIntoViewIfNeeded();
  await tour.click();
  await settle(page, 700);
  let s = await state(page);
  check(`${label}: with a result on the page that link does not reload it`,
    count(marks, "landed") === 1 && s.url.indexOf("tour=") === -1, `${count(marks, "landed")} load(s), ${s.url}`);
  check(`${label}: the finished result survives the link`, s.name === "Assisted Living" && s.level === "assisted", `${s.name} / ${s.level}`);
  check(`${label}: the link lands on the form section instead`,
    s.section && s.section.top >= s.navH && s.section.top <= s.navH + 60, `section top ${s.section ? s.section.top : "?"}px`);
  await fillAndSend(page);
  check(`${label}: the inquiry carries the assessment result, not "direct"`,
    posts.length === 1 && posts[0].careLevel === "assisted" && posts[0].interest === "assisted", JSON.stringify(posts[0] || {}).slice(0, 120));
  s = await state(page);
  check(`${label}: after the save the confirmation headline is on screen, below the bar`,
    s.done && s.done.top >= s.navH && s.done.bottom <= s.vh * 0.6, `headline ${s.done ? s.done.top : "?"}px to ${s.done ? s.done.bottom : "?"}px, bar ${s.navH}px, screen ${s.vh}px`);
  check(`${label}: focus is on the confirmation headline`, s.focusOnDone);
  const order = ["plan-visit-form-view", "plan-visit-submitted", "plan-visit-saved", "inquiry-submitted"].map((m) => marks.indexOf(m));
  check(`${label}: form view, submitted, saved and the inquiry mark each happen once, in that order`,
    order.every((i) => i !== -1) && order.join(",") === [...order].sort((a, b) => a - b).join(",") &&
    ["plan-visit-form-view", "plan-visit-submitted", "plan-visit-saved", "inquiry-submitted"].every((m) => count(marks, m) === 1),
    order.join(","));
  check(`${label}: no page error`, errors.length === 0, errors.join(" | "));
  await ctx.close();
}

/* ---- 3. WITH NO RESULT TO KEEP, THE TOUR LINK STILL OPENS THE DIRECT FORM ---- */
{
  const { ctx, page, marks } = await open("/", PHONE);
  const tour = page.locator('a[href^="/?tour="]').first();
  await tour.scrollIntoViewIfNeeded();
  await Promise.all([page.waitForNavigation({ waitUntil: "load" }), tour.click()]);
  await page.waitForSelector("#plan-form");
  await settle(page, 900);
  let s = await state(page);
  check("with no result the tour link reloads into the form with no assessment",
    /tour=form/.test(s.url) && /#plan-visit$/.test(s.url) && s.level === "direct" && s.name === "No assessment needed", `${s.url} / ${s.level}`);
  check("the direct form is brought to the top of the screen", s.section && s.section.top >= 0 && s.section.top <= s.navH + 80, `section top ${s.section ? s.section.top : "?"}px`);
  check("on a phone neither form mark is made before a field is on screen",
    s.firstHalfSeen || (count(marks, "direct-inquiry-form-view") === 0 && count(marks, "plan-visit-form-view") === 0),
    `first field at ${s.first ? s.first.top : "?"}px of ${s.vh}px; marks ${marks.filter((m) => /form-view/.test(m)).join(" ") || "none"}`);
  await showFirstField(page);
  check("with the first field on screen both form marks are made once",
    count(marks, "direct-inquiry-form-view") === 1 && count(marks, "plan-visit-form-view") === 1, marks.filter((m) => /form-view/.test(m)).join(" "));
  await ctx.close();
}
{
  const { ctx, page, marks } = await open("/?tour=memory#plan-visit", DESKTOP);
  await page.waitForSelector("#plan-form"); await settle(page, 900);
  const s = await state(page);
  check("on a desktop a tour link shows the fields at once, and both marks follow",
    s.firstHalfSeen && count(marks, "direct-inquiry-form-view") === 1 && count(marks, "plan-visit-form-view") === 1 &&
    count(marks, "guide-choice-tour") === 1, `first field ${s.first ? s.first.top : "?"}px; ${marks.join(" ")}`);
  await ctx.close();
}

/* ---- 4. WITHOUT AN OBSERVER NOTHING IS OVER-COUNTED AND THE ORDER STILL HOLDS ---- */
{
  const { ctx, page, marks, errors } = await open("/", PHONE, { noObserver: true });
  await finish(page, ASSISTED);
  check("no observer: a result still counts no form view and no card view",
    count(marks, "plan-visit-form-view") === 0 && count(marks, "westminster-card-view") === 0, marks.join(" "));
  await page.click("#quiz .res__next-tour"); await settle(page);
  await fillAndSend(page);
  const order = ["plan-visit-form-view", "plan-visit-submitted", "plan-visit-saved"].map((m) => marks.indexOf(m));
  check("no observer: using the form counts as seeing it, before the submit mark",
    order.every((i) => i !== -1) && order[0] < order[1] && order[1] < order[2] && count(marks, "plan-visit-form-view") === 1, order.join(","));
  const s = await state(page);
  check("no observer: the confirmation is still brought on screen", s.done && s.done.top >= s.navH && s.done.bottom <= s.vh * 0.6,
    `headline ${s.done ? s.done.top : "?"}px`);
  check("no observer: no page error", errors.length === 0, errors.join(" | "));
  await ctx.close();
}

/* ---- 4b. THE ROW OPENS BY ITS OWN HEADING TOO, AND ONLY THEN ARE CARD AND FORM COUNTED ---- */
{
  const { ctx, page, marks, errors } = await open("/", DESKTOP);
  await finish(page, ASSISTED);
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight)); await settle(page);
  await page.evaluate(() => window.scrollTo(0, 0)); await settle(page);
  check("scrolling the whole closed result counts neither the card nor the form",
    count(marks, "westminster-card-view") === 0 && count(marks, "plan-visit-form-view") === 0, marks.join(" "));
  await page.locator("#ask-tour-row > summary").scrollIntoViewIfNeeded();
  await page.click("#ask-tour-row > summary"); await settle(page);
  check("pressing the row's heading opens it", await page.evaluate(() => document.querySelector("#ask-tour-row").open));
  await page.evaluate(() => document.querySelector("#quiz .wp").scrollIntoView({ block: "start" })); await settle(page);
  check("the card is counted once it is open and on screen", count(marks, "westminster-card-view") === 1, `${count(marks, "westminster-card-view")} mark(s)`);
  await showFirstField(page);
  check("the form view is counted once its first field is on screen", count(marks, "plan-visit-form-view") === 1);
  check("the address did not change (no jump was made)", new URL(page.url()).hash !== "#plan-visit", page.url());
  check("opening by the heading: no page error", errors.length === 0, errors.join(" | "));
  await ctx.close();
}
{
  const { ctx, page, marks } = await open("/", PHONE);
  await finish(page, [0, 0, 0, 0, 0, 0], "self");
  const st = await page.evaluate(() => { const d = document.querySelector("#quiz #ask-tour-row");
    const vis = (e) => !!e && e.checkVisibility();
    return { has: !!d, open: !!d && d.open,
      shown: Array.from(document.querySelectorAll("#quiz *")).filter((e) => vis(e) && e.children.length === 0).map((e) => e.textContent).join(" ") }; });
  check("the no-need result has the same closed row and names no community", st.has && !st.open && !/westminster|presbyterian/i.test(st.shown));
  await page.click('#quiz a.il__btn[href="#plan-visit"]'); await settle(page);
  check("its tour button opens the row", await page.evaluate(() => document.querySelector("#ask-tour-row").open && document.querySelector("#plan-form").checkVisibility()));
  await ctx.close();
}
{
  const { ctx, page } = await open("/?tour=form#plan-visit", PHONE);
  await page.waitForSelector("#plan-form"); await settle(page, 700);
  check("a visitor who came by a tour link gets the form with no row around it",
    await page.evaluate(() => !document.querySelector("#ask-tour-row") && document.querySelector("#plan-form").checkVisibility()));
  const direct = await page.evaluate(() => {
    const send = document.querySelector("#plan-form .plan__submit");
    const flat = (e) => (e ? e.innerText.replace(/\s+/g, " ").trim() : "");
    const ok = (e) => !!e && e.checkVisibility() && !!send && !!(e.compareDocumentPosition(send) & Node.DOCUMENT_POSITION_FOLLOWING);
    const h = document.querySelector("#plan-visit .plan__h"), fd = document.querySelector("#plan-visit .plan__disclose");
    return { h: flat(h), hOk: ok(h), fd: flat(fd), fdOk: ok(fd) };
  });
  check("the form standing alone names the community and discloses the author's employment before the send button",
    direct.hOk && direct.h === "Ask Westminster Place about a tour" && direct.fdOk &&
      direct.fd.indexOf("Disclosure: the author of this guide works at Westminster Place. Full disclosure. This isn\u2019t an official Westminster site") === 0,
    JSON.stringify([direct.h, direct.fd.slice(0, 60)]));
  await ctx.close();
}

/* ---- 5. THE NO-NEED RESULT IS COUNTED, AND THE REHABILITATION FIX SHOWS ---- */
{
  const { ctx, page, marks } = await open("/", PHONE);
  await finish(page, [0, 0, 0, 0, 0, 0], "self");
  let s = await state(page);
  check("six times 'no' reads no significant care needs", s.name === "No significant care needs identified" && s.level === "no_need");
  check("the no-need result makes its own mark, once", count(marks, "result-no_need") === 1, marks.join(" "));
  check("and still no form view until the form is on screen", count(marks, "plan-visit-form-view") === 0);
  await page.click("#restart");
  await finish(page, [1, 0, 0, 1, 3, 0]);
  s = await state(page);
  check("in hospital now + a little help + alone a few hours reads rehabilitation",
    s.name === "Short-Term Rehabilitation" && s.level === "rehab", `${s.name} / ${s.level}`);
  await page.click("#restart");
  await finish(page, [0, 0, 0, 0, 3, 0]);
  s = await state(page);
  check("a hospital stay with nothing else described is still not a care need",
    s.name === "No significant care needs identified", s.name || "");
  await ctx.close();
}

await browser.close();
server.close();
console.log(`\n${pass}/${pass + fail} passed`);
process.exit(fail === 0 ? 0 : 1);
