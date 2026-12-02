// Per-guide share cards (ACQ-392, 1 Dec 2026).
//
// Writes share-cards/<slug>.jpg (1200x630) for every guide in build-guides.py:
// the same navy card and logo as og-card.png, with the guide's own title in
// place of the assessment question, so a pasted guide link shows a picture of
// what the link is about. Run by hand after adding or retitling a guide:
//     node tools/make_share_cards.mjs [slug ...]
// build-guides.py only copies the PNGs it finds (it never draws), so a build
// stays byte-for-byte reproducible on any machine. A guide without a card
// keeps og-card.png.
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const { chromium } = createRequire(import.meta.url)("playwright");
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const OUT = path.join(ROOT, "share-cards");
const dump = execFileSync("python3", ["-c", `
import html, importlib.util, json, re
s = importlib.util.spec_from_file_location("bg", "build-guides.py")
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
# 2 Dec 2026: titles hold HTML entities (&rsquo;, &mdash;); a canvas draws
# text literally, so they are decoded here (seven cards showed "&rsquo;").
print(json.dumps([{"slug": g["slug"], "h1": html.unescape(re.sub(r"<[^>]+>", "", g["h1"]))} for g in m.GUIDES]))
`], { cwd: ROOT, maxBuffer: 1 << 26 }).toString();
let guides = JSON.parse(dump.trim().split("\n").pop());
const only = process.argv.slice(2);
if (only.length) guides = guides.filter((g) => only.includes(g.slug));
fs.mkdirSync(OUT, { recursive: true });

const base = "data:image/png;base64," + fs.readFileSync(path.join(ROOT, "og-card.png")).toString("base64");
const page_html = `<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;background:#001e44}canvas{display:block}</style></head>
<body><canvas id="c" width="1200" height="630"></canvas></body></html>`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
await page.setContent(page_html);
for (const g of guides) {
  const png = await page.evaluate(async ({ base, title }) => {
    const img = new Image();
    img.src = base;
    await img.decode();
    const c = document.getElementById("c");
    const x = c.getContext("2d");
    x.drawImage(img, 0, 0);
    // Erase the card's own words: each row of the text area becomes a smooth
    // blend between the background just left of the words and at the edge.
    const L = 290, R = 1199, T = 150, B = 630;
    const d = x.getImageData(0, 0, 1200, 630).data;
    for (let y = T; y < B; y++) {
      const a = (y * 1200 + L) * 4, b = (y * 1200 + R) * 4;
      const gr = x.createLinearGradient(L, 0, R, 0);
      gr.addColorStop(0, `rgb(${d[a]},${d[a + 1]},${d[a + 2]})`);
      gr.addColorStop(1, `rgb(${d[b]},${d[b + 1]},${d[b + 2]})`);
      x.fillStyle = gr;
      x.fillRect(L, y, R - L + 1, 1);
    }
    const serif = '"Liberation Serif", "DejaVu Serif", Georgia, serif';
    const sans = 'Inter, "Liberation Sans", Arial, sans-serif';
    x.textBaseline = "alphabetic";
    x.fillStyle = "#ffffff";
    x.font = `400 44px ${serif}`;
    x.fillText("Evanston Senior Care Guide", 325, 222);
    // The guide's title in the card's gold italic, as large as fits 3 lines.
    const maxW = 820;
    let size = 60, lines = [];
    for (; size >= 34; size -= 2) {
      x.font = `italic 400 ${size}px ${serif}`;
      lines = [];
      let cur = "";
      for (const w of title.split(/\s+/)) {
        const t = cur ? cur + " " + w : w;
        if (x.measureText(t).width <= maxW) cur = t;
        else { if (cur) lines.push(cur); cur = w; }
      }
      if (cur) lines.push(cur);
      if (lines.length <= 3 && lines.every((l) => x.measureText(l).width <= maxW)) break;
    }
    x.fillStyle = "#e8b65f";
    const lh = Math.round(size * 1.18);
    let y = 222 + 30 + lh;
    for (const l of lines) { x.fillText(l, 325, y); y += lh; }
    x.fillStyle = "#a9cfd0";
    x.font = `400 24px ${sans}`;
    x.fillText("Free guide · Sources cited · Evanston, Illinois", 325, Math.min(y + 18, 590));
    return c.toDataURL("image/jpeg", 0.88);
  }, { base, title: g.h1 });
  fs.writeFileSync(path.join(OUT, g.slug + ".jpg"), Buffer.from(png.split(",")[1], "base64"));
  console.log("  share-cards/" + g.slug + ".jpg");
}
await browser.close();
console.log(`${guides.length} share cards written`);
