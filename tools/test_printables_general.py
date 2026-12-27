#!/usr/bin/env python3
"""Every published printable is general educational content: no community named as the author's, no tour line.

This test reads every PDF in _dist/downloads, so a new sheet is held to the rule on the day it is added: no
affiliation wording, no link to the tour request, and the default line word for word. A failure here is not
repaired by an allow-list or by adding an affiliation sentence.

Needs poppler-utils (pdftotext, pdfinfo). Exit 0 on pass.
"""
import glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions."
GONE = re.compile(r"westminster|presbyterian|where the author works|where i work|employee of|my employer|want a tour|ask about a tour", re.I)
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + str(detail) if detail and not ok else ""))
    if not ok:
        fails += 1


pdfs = sorted(glob.glob(os.path.join(ROOT, "_dist", "downloads", "*.pdf")))
check("the printables were found", len(pdfs) >= 14, len(pdfs))
for p in pdfs:
    name = os.path.basename(p)
    text = subprocess.run(["pdftotext", p, "-"], capture_output=True, text=True).stdout
    info = subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout
    urls = subprocess.run(["pdfinfo", "-url", p], capture_output=True, text=True).stdout
    flat = re.sub(r"\s+", " ", text)
    check(name + ": the text could be read", len(flat) > 200, len(flat))
    check(name + ": no affiliation wording and no community named", GONE.search(flat) is None and GONE.search(info) is None,
          GONE.findall(flat + " " + info)[:3])
    check(name + ": no link to the tour request", re.search(r"tour=|plan-visit|#tour\b", urls) is None,
          [l.split()[-1] for l in urls.splitlines() if re.search(r"tour=|plan-visit|#tour\b", l)])
    check(name + ": the default line, word for word", DEFAULT in flat)
print("FAIL" if fails else "PASS", "test_printables_general:", fails, "failure(s)")
sys.exit(1 if fails else 0)
