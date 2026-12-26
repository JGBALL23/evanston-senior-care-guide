#!/usr/bin/env python3
"""A personalized sheet (tools/personalized_sheet.mjs, wired into
tools/check_a_place_sheet.mjs) adds only what the owner allowed on 26 Dec 2026
("Yes to personalized sheets when explicitly requested and authorized by the
organization. Preserve our independence and disclosures, and avoid implying
endorsements or partnerships that don't exist."): a From line with the
organisation's name and its own line, the words that it was prepared at the
organisation's request, a tag of its own on the link, Checked on and Good
through dates, and a PROOF banner until the organisation approved the finished
sheet. The default disclosure stays unchanged and in full; the published sheet
is unchanged; words that imply a partnership or an endorsement are refused;
the copy is never written inside _dist/. Task ACQ-1831."""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEN = os.path.join(ROOT, "tools", "check_a_place_sheet.mjs")
PS = os.path.join(ROOT, "tools", "personalized_sheet.mjs")
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail and not ok else ""))
    if not ok:
        fails += 1


BASE = {"organisation": "Example Township Senior Services", "line": "Senior desk, weekdays 9 to 4",
        "tag": "ps-example", "requested_on": "2026-12-20", "request_msg_sha256": "0123456789abcdef",
        "approved_on": None, "approval_msg_sha256": None}


def run(rec):
    js = ("Promise.all([import(%s), import(%s)]).then(([g, s]) => { let out = {}; try {"
          " const p = s.requestFrom(%s, {baseRef: g.REF, checkedIso: g.CHECKED_ISO, today: '2026-12-26'});"
          " out = {ok: true, p, html: g.html(p), plain: g.html(), disc: g.DISCLOSURE, ref: g.REF, checked: g.CHECKED_ISO, css: s.CSS}; }"
          " catch (e) { out = {ok: false, err: e.message}; } console.log(JSON.stringify(out)); })"
          ) % (json.dumps(GEN), json.dumps(PS), json.dumps(rec))
    r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
    if r.returncode != 0:
        return {"ok": False, "err": "node: " + (r.stderr.strip().splitlines() or [""])[-1]}
    return json.loads(r.stdout)


m = run(BASE)
check("a valid request builds", m.get("ok"), m.get("err", ""))
if not m.get("ok"):
    print("FAIL test_personalized_sheet: %d failure(s)" % (fails or 1))
    sys.exit(1)
h, plain, disc = m["html"], m["plain"], m["disc"]
text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).replace("&middot;", "·").replace("&amp;", "&")

check("(1) From line with the organisation's name and its own line",
      "From Example Township Senior Services · Senior desk, weekdays 9 to 4" in text)
check("(2) prepared at its request",
      "Prepared by Evanston Senior Care Guide at the request of Example Township Senior Services." in text)
check("(3) the default disclosure, word for word, exactly once", h.count(disc) == 1 and plain.count(disc) == 1)
check("(3) the disclosure is the owner's default line",
      disc == "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.")
check("(4) the link carries the sheet's own tag", "?ref=ps-example" in h and "ref=" + m["ref"] not in h)
check("(5) Checked on and Good through (90 days)", "Checked on 3 December 2026. Good through 3 March 2027." in text)
check("a sheet not yet approved prints as a PROOF", "PROOF for Example Township Senior Services to approve" in text)
for w in ["partner", "in partnership with", "recommended by", "endorsed by", "sponsored by", "approved by", "official"]:
    check("never on the sheet: '%s'" % w, w not in text.lower())
check("no logo or image on the sheet", "<img" not in h.lower() and "<svg" not in h.lower())

# Only the block, its CSS and the tag differ from the published sheet.
stripped = re.sub(r'<p class="ps-(proof|from|req)">.*?</p>\n', "", h)
stripped = stripped.replace(m["css"], "", 1)
stripped = stripped.replace("?ref=ps-example", "?ref=" + m["ref"])
check("nothing else differs from the published sheet", stripped == plain)
check("the published sheet carries no From block", "ps-from" not in plain and "PROOF" not in plain)

ok = run(dict(BASE, approved_on="2026-12-22", approval_msg_sha256="fedcba9876543210"))
check("an approved sheet has no PROOF banner", ok.get("ok") and "PROOF" not in ok["html"], ok.get("err", ""))

REFUSE = {
    "no request record hash": dict(BASE, request_msg_sha256=""),
    "a request hash that is not 16 hex": dict(BASE, request_msg_sha256="xyz"),
    "no organisation": dict(BASE, organisation=" "),
    "'partner' in the name": dict(BASE, organisation="Example Partners Network"),
    "'in partnership with' in the line": dict(BASE, line="In partnership with the guide"),
    "'recommended by' in the line": dict(BASE, line="Recommended by our social workers"),
    "'endorsed' in the line": dict(BASE, line="Endorsed resource"),
    "'sponsor' in the line": dict(BASE, line="Sponsor of the senior fair"),
    "'official' in the line": dict(BASE, line="Official resource list"),
    "an address with @": dict(BASE, line="Write to desk@example.org"),
    "the sheet's own tag": dict(BASE, tag="sheet-check"),
    "a tag that is not ps-": dict(BASE, tag="em-1228x"),
    "a request date in the future": dict(BASE, requested_on="2027-01-05"),
    "a request date that is not a date": dict(BASE, requested_on="2026-02-30"),
    "an approval with no message hash": dict(BASE, approved_on="2026-12-22"),
    "an approval before the request": dict(BASE, approved_on="2026-12-19", approval_msg_sha256="fedcba9876543210"),
}
for name, rec in REFUSE.items():
    r = run(rec)
    check("refused: " + name, not r.get("ok") and "refused" in r.get("err", ""), r.get("err", "built"))

# CHECKED_ISO is the oldest reviewed date of the guides its sentences are printed on.
src = open(os.path.join(ROOT, "build-guides.py"), encoding="utf-8").read()
def reviewed(slug):
    i = src.find('"slug": "%s"' % slug)
    mm = re.search(r'"reviewed":\s*"([^"]+)"', src[i:]) if i >= 0 else None
    return mm.group(1) if mm else None
dates = [reviewed(s) for s in ("check-illinois-inspection-records", "nursing-homes-evanston")]
check("CHECKED_ISO is the oldest reviewed date of its guides", None not in dates and min(dates) == m["checked"],
      "%s vs %s" % (dates, m["checked"]))

# The command line: --for needs --out, and never inside _dist/.
with tempfile.TemporaryDirectory() as d:
    req = os.path.join(d, "req.json")
    json.dump(dict(BASE, requested_on="2026-12-20"), open(req, "w"))
    r = subprocess.run(["node", GEN, "--for", req], capture_output=True, text=True)
    check("--for without --out is refused", r.returncode == 2)
    r = subprocess.run(["node", GEN, "--for", req, "--out", os.path.join(ROOT, "_dist", "downloads", "x.pdf")],
                       capture_output=True, text=True)
    check("an output inside _dist/ is refused", r.returncode == 2 and "_dist" in r.stderr
          and not os.path.exists(os.path.join(ROOT, "_dist", "downloads", "x.pdf")))
    bad = os.path.join(d, "bad.json")
    json.dump(dict(BASE, line="Recommended by us"), open(bad, "w"))
    r = subprocess.run(["node", GEN, "--for", bad, "--out", os.path.join(d, "x.pdf")], capture_output=True, text=True)
    check("a refused record writes nothing", r.returncode == 2 and not os.path.exists(os.path.join(d, "x.pdf")))

    # One US Letter page, as the published sheet (needs Chromium and pypdf; SKIP otherwise).
    try:
        import pypdf
        out = os.path.join(d, "proof.pdf")
        r = subprocess.run(["node", GEN, "--for", req, "--out", out], capture_output=True, text=True)
        if r.returncode != 0:
            print("SKIP the PDF is one page (generator could not run here: %s)" % (r.stderr.strip().splitlines() or [""])[-1])
        else:
            check("the personalized PDF is one US Letter page", len(pypdf.PdfReader(out).pages) == 1)
    except ImportError:
        print("SKIP the PDF is one page (pypdf not installed)")

print(("PASS" if not fails else "FAIL") + " test_personalized_sheet: %d failure(s)" % fails)
sys.exit(1 if fails else 0)
