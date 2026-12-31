// One post file -> a checked, finished set: node make.mjs posts/<name>.json [reel] [slides]. No AI in this step.
// It STOPS before drawing anything if a fact is not on the live page today, a number on screen is not among the facts, or the caption fails its check.
import fs from "node:fs"; import path from "node:path"; import { execFileSync } from "node:child_process";
const [file, ...want] = process.argv.slice(2), P = JSON.parse(fs.readFileSync(file, "utf8")), name = path.basename(file, ".json"), out = `out/${name}`;
const STATE = process.env.ESCG_STATE || path.resolve(import.meta.dirname, "../../.."), stop = (m) => { console.error("STOP: " + m); process.exit(3); };
const r = await fetch("https://evanstonseniorcareguide.com" + P.page, { headers: { "user-agent": "ESCG-live-check" } }); if (r.status !== 200) stop("the page answers " + r.status);
const norm = (s) => s.replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&#39;|&rsquo;|’/g, "'").replace(/&ldquo;|&rdquo;|&quot;|[“”]/g, '"').replace(/\s+/g, " ").toLowerCase();
const page = norm((await r.text()).replace(/<(script|style)[\s\S]*?<\/\1>/g, " ").replace(/<[^>]+>/g, " "));
const gone = P.facts.filter((f) => !page.includes(norm(f))); if (gone.length) stop("not on the live page today: " + gone.join(" | "));
const screen = P.scenes.map((s) => [s.text, s.sub, s.value].filter(Boolean).join(" ")).join(" "), nums = screen.match(/\$?\d[\d,.-]*\d|\d+/g) || [];
const loose = nums.filter((n) => !P.facts.some((f) => f.includes(n))); if (loose.length) stop("a number on screen is not among the checked facts: " + loose.join(", "));
if (P.scenes.some((s) => `${s.text} ${s.sub || ""}`.split(/\s+/).length > 34)) stop("a scene has more than 34 words");
if (!P.caption.includes("ref=" + P.tag)) stop("the caption's link lacks its arrival note");
fs.mkdirSync(out, { recursive: true }); fs.writeFileSync(out + "/caption.txt", P.caption);
const chk = execFileSync("python3", [STATE + "/ops/operator/disclosure_check.py", "check", "--kind", "page", out + "/caption.txt"], { encoding: "utf8" }); if (!/PASS/.test(chk)) stop(chk);
const run = (a) => execFileSync("npx", ["remotion", ...a, "--browser-executable=" + (process.env.CHROME || "/usr/bin/google-chrome"), "--chrome-mode=chrome-for-testing", "--log=error"], { stdio: "inherit" });
const kinds = want.length ? want : ["reel", "slides"];
execFileSync("npx", ["remotion", "bundle", "--log=error"], { stdio: "inherit" });
if (kinds.includes("reel")) run(["render", "build", "Reel", out + "/reel.mp4", "--props=" + file, "--codec=h264", "--crf=20", "--muted"]);
if (kinds.includes("slides")) P.scenes.forEach((_, i) => { const f = `${out}/p${i}.json`; fs.writeFileSync(f, JSON.stringify({ ...P, index: i })); run(["still", "build", "Slide", `${out}/slide-${i + 1}.png`, "--props=" + f]); fs.rmSync(f); });
fs.writeFileSync(out + "/checked.json", JSON.stringify({ checked_utc: new Date().toISOString(), page: P.page, facts: P.facts.length, made: kinds }));
console.log("MADE", out, fs.readdirSync(out).join(" "));
