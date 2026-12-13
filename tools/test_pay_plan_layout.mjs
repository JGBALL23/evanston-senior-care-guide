/* PAY PLAN LAYOUT GATE (supervising review, round 1, 13 Dec 2026, M2).
   Run: node tools/test_pay_plan_layout.mjs   (serves _dist locally)
   For families A, E and I it opens the plan in a real browser at 390 px and
   holds (a) the opened plan at 6,000 CSS pixels at most (it was about
   12,500 for family A before the review) and (b) the printed plan at four
   US letter pages at most, printed through the tool's own preparePrint.
   Round 2 (13 Dec 2026, R3): (c) every printed option row carries its
   "How to start", (d) the short lists print open and (e) "Set aside for
   now" is left off; (f) every guide link prints its address and the site's
   address prints once (reader check of e71b74f, P1). SHOTS_DIR=<dir> also saves each printed plan as a PDF. Needs Playwright's Chromium; without it, exit 2 (SKIP). */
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
  /* C is printed (round 2 asks for its printed plan); its opened height is
     not held by this gate. */
  C: { care: "nursing", married: "spouse_home", service: "no", has: ["medicare", "medicaid"], printOnly: true },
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
  if (!ans.printOnly) line(h <= MAX_HEIGHT, "family " + name + ": opened plan at 390 px is " + Math.round(h) + " CSS px (at most " + MAX_HEIGHT + ")");
  /* Print as the Print button does, through the tool's own preparePrint
     (round 2, R3): calls, first option and short lists open, set-aside off. */
  await page.evaluate(() => {
    window.__payRestore = window.PaymentNavigator.preparePrint(document.getElementById("paying-nav-widget"));
  });
  await page.emulateMedia({ media: "print" });
  const pr = await page.evaluate(() => {
    const w = document.getElementById("paying-nav-widget");
    const shown = (el) => !!el && getComputedStyle(el).display !== "none";
    const rows = Array.from(w.querySelectorAll("details.paynav__res"));
    const closedOk = rows.filter((d) => !d.open).every((d) => {
      const n = d.nextElementSibling;
      return n && n.classList.contains("paynav__print-start") && shown(n) && /^How to start: \S/.test(n.textContent);
    });
    const openOk = rows.filter((d) => d.open).every((d) => {
      const n = d.nextElementSibling; const p = d.querySelector('[data-part="start"]');
      return (!n || !shown(n)) && shown(p);
    });
    const lists = ["also", "together", "will-not-pay", "dispute"].map((b) => w.querySelector('[data-block="' + b + '"]')).filter(Boolean);
    const aside = w.querySelector('[data-block="set-aside"]');
    /* Reader check of e71b74f, P1: every guide link prints its address;
       the site's address prints once. */
    const rel = Array.from(w.querySelectorAll('a[href^="/"]')).filter((x) => shown(x));
    const relOk = rel.every((x) => getComputedStyle(x, "::after").content.includes("evanstonseniorcareguide.com"));
    const siteOk = shown(w.querySelector(".paynav__print-site")) && /evanstonseniorcareguide\.com/.test(w.querySelector(".paynav__print-site").textContent);
    return { rows: rows.length, closedOk, openOk, rel: rel.length, relOk, siteOk, listsOpen: lists.every((d) => d.open && shown(d)), lists: lists.length,
      asideOff: !aside || !shown(aside) };
  });
  line(pr.rows > 0 && pr.closedOk && pr.openOk, "family " + name + ": every printed option row carries its How to start (" + pr.rows + " options)");
  line(pr.listsOpen, "family " + name + ": the " + pr.lists + " short lists print open");
  line(pr.rel > 0 && pr.relOk && pr.siteOk, "family " + name + ": the " + pr.rel + " guide links print their address, and the site's address prints");
  line(pr.asideOff, "family " + name + ": Set aside for now is left off the printout");
  const pdf = await page.pdf({ format: "Letter", printBackground: false });
  const pages = (pdf.toString("latin1").match(/\/Type\s*\/Page[^s]/g) || []).length;
  if (ans.printOnly) console.log("info family " + name + ": the printed plan is " + pages + " letter pages; opened plan " + Math.round(h) + " CSS px (not held)");
  else line(pages >= 1 && pages <= MAX_PAGES, "family " + name + ": the printed plan is " + pages + " letter pages (at most " + MAX_PAGES + ")");
  await page.evaluate(() => { window.__payRestore(); });
  await page.emulateMedia({ media: "screen" });
  if (process.env.SHOTS_DIR) {
    const { writeFileSync, mkdirSync } = await import("node:fs");
    mkdirSync(process.env.SHOTS_DIR, { recursive: true });
    writeFileSync(join(process.env.SHOTS_DIR, "family-" + name + "-printed.pdf"), pdf);
  }
  await ctx.close();
}
await browser.close();
server.close();
console.log(fail ? fail + " failed (pay plan layout)" : "all passed (pay plan layout: families A, E and I; C printed)");
process.exit(fail ? 1 : 0);
