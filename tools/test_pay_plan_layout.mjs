/* PAY PLAN LAYOUT GATE (supervising review, round 1, 13 Dec 2026, M2).
   Run: node tools/test_pay_plan_layout.mjs   (serves _dist locally)
   For families A, E and I it opens the plan in a real browser at 390 px and
   holds (a) the opened plan at 6,000 CSS pixels at most (it was about
   12,500 for family A before the review) and (b) the printed plan at four
   US letter pages at most, printed the way the tool's own Print button
   prints it. Needs Playwright's Chromium; without it, exit 2 (SKIP). */
import { createServer } from "node:http";
import { readFileSync, existsSync, statSync } from "node:fs";
import { join, extname, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const HARNESS_UA = "ESCG-harness/1 (automated test; +https://evanstonseniorcareguide.com/)";
const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const DIST = join(ROOT, "_dist");
const req = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = req("playwright")); } catch (e) {
  console.log("SKIP: playwright is not available here: " + e.message.split("\n")[0]);
  process.exit(2);
}
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".png": "image/png", ".svg": "image/svg+xml", ".txt": "text/plain", ".xml": "application/xml", ".ico": "image/x-icon", ".pdf": "application/pdf", ".woff2": "font/woff2" };
const server = createServer((rq, rs) => {
  let p = decodeURIComponent(rq.url.split("?")[0].split("#")[0]);
  let f = join(DIST, p);
  if (existsSync(f) && statSync(f).isDirectory()) f = join(f, "index.html");
  if (!f.startsWith(DIST) || !existsSync(f)) { rs.writeHead(404); rs.end(); return; }
  rs.writeHead(200, { "content-type": TYPES[extname(f)] || "application/octet-stream" });
  rs.end(readFileSync(f));
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const base = "http://127.0.0.1:" + server.address().port + "/";

const FAMILIES = {
  A: { care: "assisted", married: "single", service: "no", has: ["medicare"] },
  E: { care: "home", married: "single", service: "self", has: ["va_health", "medicare"] },
  I: { care: "unsure", married: "rather_not", service: "unsure", has: ["unsure"] }
};
const MAX_HEIGHT = 6000, MAX_PAGES = 4;
let fail = 0;
const line = (ok, msg) => { if (!ok) fail++; console.log((ok ? "ok   " : "FAIL ") + msg); };

let browser;
try { browser = await chromium.launch(); } catch (e) {
  console.log("SKIP: no browser can start here: " + e.message.split("\n")[0]);
  server.close(); process.exit(2);
}
for (const [name, ans] of Object.entries(FAMILIES)) {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, userAgent: HARNESS_UA });
  const page = await ctx.newPage();
  await page.goto(base + "#paying-nav", { waitUntil: "load" });
  const W = "#paying-nav-widget";
  await page.click(W + ' [data-pay-value="' + ans.care + '"]');
  await page.click(W + ' [data-pay-value="' + ans.married + '"]');
  await page.click(W + ' [data-pay-value="' + ans.service + '"]');
  for (const h of ans.has) await page.click(W + ' [data-pay-value="' + h + '"]');
  await page.click(W + " [data-pay-next]");
  await page.waitForSelector(W + ' [data-block="calls"]');
  const h = await page.$eval(W, (el) => el.getBoundingClientRect().height);
  line(h <= MAX_HEIGHT, "family " + name + ": opened plan at 390 px is " + Math.round(h) + " CSS px (at most " + MAX_HEIGHT + ")");
  /* Print as the Print button does: the calls and the first option open. */
  await page.evaluate(() => {
    const w = document.getElementById("paying-nav-widget");
    w.querySelectorAll("details.paynav__call-row").forEach((d) => { d.open = true; });
    const f = w.querySelector("details.paynav__res"); if (f) f.open = true;
    document.body.classList.add("paynav-printing");
  });
  await page.emulateMedia({ media: "print" });
  const pdf = await page.pdf({ format: "Letter", printBackground: false });
  const pages = (pdf.toString("latin1").match(/\/Type\s*\/Page[^s]/g) || []).length;
  line(pages >= 1 && pages <= MAX_PAGES, "family " + name + ": the printed plan is " + pages + " letter pages (at most " + MAX_PAGES + ")");
  if (process.env.SHOTS_DIR) {
    await page.emulateMedia({ media: "screen" });
    await page.evaluate(() => document.body.classList.remove("paynav-printing"));
  }
  await ctx.close();
}
await browser.close();
server.close();
console.log(fail ? fail + " failed (pay plan layout)" : "all passed (pay plan layout: families A, E and I)");
process.exit(fail ? 1 : 0);
