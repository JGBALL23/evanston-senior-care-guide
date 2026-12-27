/* test_back_keeps_tour_form.mjs — the phone's Back button must never empty
   a half-filled tour form (review of pull request 256, 10 Dec 2026).

   The tour form sits inside the result, so every redraw of the result
   replaces it. Three cases, on the built page (_dist), in a phone profile:
     A. "Ask about a tour" (#plan-visit) in the result, type, Back:
        the typed text is still there.
     B. type in the form, Back (question 6 shows), Forward: the result shows
        again with the typed text and the consent box UNTICKED.
     C. type, jump to #tour, Back: the typed text is still there.
   And: after "Start over", Back leaves the page within two presses.

   Needs Playwright's Chromium. Where it cannot start, prints SKIP and exits
   2 (not run here), like simple_first_check.mjs. Nothing is sent anywhere:
   the page is served from _dist on 127.0.0.1 and no form is submitted. */
import { createRequire } from "node:module";
import { createServer } from "node:http";
import { existsSync, readFileSync, statSync } from "node:fs";
import { join, extname, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const HARNESS_UA = "ESCG-harness/1 (automated test; +https://evanstonseniorcareguide.com/)";
const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const DIST = join(ROOT, "_dist");
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css",
  ".svg": "image/svg+xml", ".png": "image/png", ".txt": "text/plain", ".json": "application/json" };

let chromium;
try {
  chromium = createRequire(import.meta.url)("playwright").chromium;
} catch (err) {
  console.log("SKIP: playwright is not installed here");
  process.exit(2);
}

const server = createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, "http://x").pathname);
  if (p.endsWith("/")) p += "index.html";
  let f = join(DIST, p);
  if (!f.startsWith(DIST)) { res.writeHead(403); return res.end(); }
  if (existsSync(f) && statSync(f).isDirectory()) f = join(f, "index.html");
  if (!existsSync(f)) { res.writeHead(404); return res.end("not found"); }
  res.writeHead(200, { "Content-Type": TYPES[extname(f)] || "application/octet-stream", "Cache-Control": "no-store" });
  res.end(readFileSync(f));
});
await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
const BASE = "http://127.0.0.1:" + server.address().port;

let browser;
try {
  browser = await chromium.launch();
} catch (err) {
  console.log("SKIP: Chromium could not start: " + String(err.message).split("\n")[0]);
  server.close();
  process.exit(2);
}

let pass = 0, fail = 0;
function check(name, ok, detail) {
  if (ok) pass += 1; else { fail += 1; console.log("FAIL " + name + (detail !== undefined ? "  [" + detail + "]" : "")); }
}

async function freshResult(page) {
  /* A page that never leads here first, so "leaves the page" is measurable. */
  await page.goto(BASE + "/privacy.html");
  await page.goto(BASE + "/#assessment");
  await page.click('#quiz [data-aud="parent"]');
  for (let i = 0; i < 6; i += 1) {
    await page.waitForSelector("#quiz .opt");
    await page.locator("#quiz .opt").first().click();
  }
  await page.waitForSelector("#plan-form", { state: "attached" });
}
const firstName = (page) => page.$eval('#plan-form [name="firstName"]', (el) => el.value).catch(() => null);
const settle = (page) => page.waitForTimeout(250);

const ctx = await browser.newContext({ userAgent: HARNESS_UA, viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
const page = await ctx.newPage();
page.on("pageerror", (e) => check("no script error", false, e.message));

/* A */
await freshResult(page);
await page.evaluate(() => { location.hash = "plan-visit"; });
await settle(page);
await page.fill('#plan-form [name="firstName"]', "Testname");
await page.goBack(); await settle(page);
check("A: Back from #plan-visit keeps the typed first name", (await firstName(page)) === "Testname", await firstName(page));

/* B. 27 Dec 2026: the form sits in a row the visitor opens; a redraw that puts typed values back opens it again. */
await freshResult(page);
check("B: the tour row is closed on a fresh result", !(await page.$eval("#ask-tour-row", (d) => d.open)));
await page.click("#ask-tour-row > summary"); await settle(page);
await page.fill('#plan-form [name="firstName"]', "Testname");
await page.fill('#plan-form [name="email"]', "test@example.com");
await page.check("#plan-consent");
await page.goBack(); await settle(page);
check("B: Back from the result shows question 6",
  (await page.textContent("#quiz")).indexOf("Question 6 of 6") !== -1);
await page.goForward(); await settle(page);
check("B: Forward shows the result with the first name", (await firstName(page)) === "Testname", await firstName(page));
check("B: Forward shows the form the values went back into", await page.$eval("#ask-tour-row", (d) => d.open) && await page.isVisible('#plan-form [name="firstName"]'));
check("B: Forward keeps the email", (await page.$eval('#plan-form [name="email"]', (el) => el.value)) === "test@example.com");
check("B: the consent box is unticked after the redraw", !(await page.isChecked("#plan-consent")));

/* C */
await freshResult(page);
await page.click("#ask-tour-row > summary"); await settle(page);
await page.fill('#plan-form [name="firstName"]', "Testname");
await page.evaluate(() => { location.hash = "tour"; });
await settle(page);
await page.goBack(); await settle(page);
check("C: Back from #tour keeps the typed first name", (await firstName(page)) === "Testname", await firstName(page));

/* Start over */
await freshResult(page);
await page.click("#restart"); await settle(page);
check("Start over shows the first screen", !!(await page.$('#quiz [data-aud="parent"]')));
let presses = 0;
while (presses < 3 && new URL(page.url()).pathname !== "/privacy.html") {
  await page.goBack(); await settle(page); presses += 1;
}
check("after Start over, Back leaves the page within two presses", presses <= 2 && new URL(page.url()).pathname === "/privacy.html", presses);

/* The fix itself keeps the original one: Back from question 3 is question 2. */
await page.goto(BASE + "/#assessment");
await page.click('#quiz [data-aud="parent"]');
for (let i = 0; i < 2; i += 1) { await page.waitForSelector("#quiz .opt"); await page.locator("#quiz .opt").first().click(); }
await page.goBack(); await settle(page);
check("Back from question 3 shows question 2", (await page.textContent("#quiz")).indexOf("Question 2 of 6") !== -1);

await browser.close();
server.close();
console.log(`${pass} passed, ${fail} failed   (Back keeps the tour form)`);
process.exit(fail ? 1 : 0);
