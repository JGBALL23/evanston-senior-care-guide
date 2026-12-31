One post = one JSON file in posts/. `node make.mjs posts/NAME.json [reel] [slides]` checks and renders it; no AI in that step.
It refuses: a fact not on the live page today, a number on screen that is not among the facts, a scene over 34 words, a caption without its arrival note or failing the disclosure check.
Scene kinds: hook, step, number, cta. Look: src/brand.tsx. Output: out/NAME/ (reel.mp4 1080x1920 silent, slide-N.png 1080x1350, caption.txt, checked.json).
No faces, no invented people or quotes. Price figures: read on the live price page the day of posting (the script does it).
First use in a new place: `npm ci` here. ESCG_STATE = the checkout that holds ops/operator/disclosure_check.py (default: this one). CHROME = the browser's path.
Rendering is preparation only: posts are made by the supervising session.
