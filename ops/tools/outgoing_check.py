#!/usr/bin/env python3
"""What will go out, checked as it will go out (29 Dec 2026).

A prepared email exists twice: as `text` in its item of ops/growth.json and as the block under its tag in the
file the item names. On 29 Dec 2026 eighteen follow-ups were rewritten in their files while `text` kept the older,
longer message. This tool reads every ready email item whose tag starts with the prefix given, and says for each
whether the two are the same and whether the text that would be sent is fit to send. It sends nothing and writes
nothing unless --stamp is given (then it writes `chars` and `body_sha256_16` into the items, so that a sender can
hold the text it is about to send against the record, whichever of the two it reads).

  python3 -I -B ops/tools/outgoing_check.py --prefix em-help- [--day 2026-12-30] [--stamp] [--json]
Exit 0: every item passes. Exit 1: at least one does not (each failure is named).
"""
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT = ("Evanston Senior Care Guide is an independent educational resource and currently receives no referral "
           "fees or commissions.")
OPT_OUT = re.compile(r"^P\.S\. .*\b(reply no|not write again|stop)\b", re.I | re.M)
URL = re.compile(r"https?://[^\s)>\]]+")


def block_of(tag, path, cache={}):
    if path not in cache:
        try:
            with open(os.path.join(HERE, path), encoding="utf-8") as fh:
                cache[path] = fh.read()
        except OSError:
            cache[path] = None
    s = cache[path]
    if s is None:
        return None
    # the block under the heading that names the tag (the tag first, or anywhere in the heading line)
    m = (re.search(r"^## " + re.escape(tag) + r"\b.*?^```[^\n]*\n(.*?)\n```", s, re.S | re.M)
         or re.search(r"^#{1,4} [^\n]*" + re.escape(tag) + r"\b[^\n]*\n(?:(?!^#{1,4} ).)*?^```[^\n]*\n(.*?)\n```", s, re.S | re.M))
    return m.group(1) if m else None


def items(prefix, day=None):
    g = json.load(open(os.path.join(HERE, "ops/growth.json"), encoding="utf-8"))
    out = []
    for it in g.get("ready") or []:
        if not isinstance(it, dict) or it.get("status") != "ready" or not str(it.get("tag", "")).startswith(prefix):
            continue
        if day and not str(it.get("not_before_utc", "")).startswith(day):
            continue
        out.append(it)
    return g, sorted(out, key=lambda i: i["tag"])


STAMP = "--stamp" in sys.argv


def kind_of(it):
    """An answer in the thread of an organisation that wrote to us is a 'reply' (no opt-out line); everything else an 'email'."""
    c = (str(it.get("class")) + " " + str(it.get("type"))).lower()
    return "reply" if ("answerer" in c or "reply" in c) else "email"


def sent_text(it):
    t = it.get("text")
    if isinstance(t, str) and t.strip():
        return t.strip()
    b = block_of(it["tag"], str(it.get("file") or ""))
    return (b or "").strip()


def words_before_required(text):
    head = text.split(DEFAULT)[0]
    return len(re.findall(r"\S+", head))


def check(it):
    """The problems of one item; an empty list means it may go out as it stands."""
    p = []
    path = str(it.get("file") or "")
    blk = block_of(it["tag"], path) if path else None
    text = it.get("text")
    if not isinstance(text, str) or not text.strip():
        if blk is None:
            return ["no text in the item and no block under its tag in the file it names"]
        text = blk  # the text stands in its file only: that is what goes out
    kind = kind_of(it)
    if path and blk is None:
        p.append("no block under this tag in %s" % path)
    elif blk is not None and blk.strip() != text.strip():
        p.append("TWO DIFFERENT TEXTS: the item's text has %d characters, the block in its file %d" % (len(text.strip()), len(blk.strip())))
    if DEFAULT not in text:
        p.append("the default line is missing or changed")
    if text.count(DEFAULT) > 1:
        p.append("the default line stands twice")
    if kind == "email" and not OPT_OUT.search(text):
        p.append("no opt-out line")
    if "Joseph Gonzales" not in text.split(DEFAULT)[-1]:
        p.append("no signature under the default line")
    urls = URL.findall(text)
    where = it.get("landing") or it.get("page")
    want = "https://evanstonseniorcareguide.com%s?ref=%s" % (where or "/<its page>/", it["tag"])
    fits = (urls == [want]) if where else (len(urls) == 1 and re.fullmatch(r"https://evanstonseniorcareguide\.com/[^\s?#]*\?ref=" + re.escape(it["tag"]), urls[0]) is not None)
    if not fits:
        p.append("links: expected exactly %s, found %s" % (want, urls))
    if re.search(r"westminster|presbyterian homes|where i work|my employer", text, re.I):
        p.append("the text names the author's workplace")
    if re.search(r"\{\{|\}\}|<[A-Z_ ]{3,}>|\bTODO\b|\bXXX\b", text):
        p.append("a placeholder is left in the text")
    if str(it.get("in_thread")) == "True" or it.get("in_thread") is True:
        if not str(it.get("subject", "")).startswith("Re: "):
            p.append("a reply in a thread whose subject does not start with 'Re: '")
        if not it.get("follow_up_to"):
            p.append("a reply in a thread with no first email named")
    if it.get("variant") == "short-question":
        n = words_before_required(text)
        if n > 60:
            p.append("short-question: %d words before the required lines (60 at most)" % n)
        asked = URL.sub("", text.split(DEFAULT)[0]).count("?")
        if asked != 1:
            p.append("short-question: %d questions before the required lines (one question)" % asked)
    elif it.get("variant") not in (None, "as-written"):
        p.append("unknown variant %r" % it.get("variant"))
    if not STAMP and str(it.get("chars", "")).strip() not in ("", str(len(text.strip()))):
        p.append("chars says %s, the text has %d" % (it.get("chars"), len(text.strip())))
    try:
        r = subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "ops/operator/disclosure_check.py"), "check", "--kind", kind, "-"],
                           input=text, capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            p.append("disclosure_check: " + (r.stdout.strip() or r.stderr.strip())[:200])
    except Exception as e:  # the check could not run: that is a failure, not a pass
        p.append("disclosure_check could not run: %s" % e)
    return p


def main():
    a = sys.argv[1:]
    prefix = a[a.index("--prefix") + 1] if "--prefix" in a else "em-"
    day = a[a.index("--day") + 1] if "--day" in a else None
    g, its = items(prefix, day)
    rows, bad = [], 0
    for it in its:
        p = check(it)
        bad += 1 if p else 0
        rows.append({"tag": it["tag"], "day": str(it.get("not_before_utc", ""))[:10], "variant": it.get("variant"),
                     "characters": len(sent_text(it)), "words_before_required": words_before_required(sent_text(it)),
                     "body_sha256_16": hashlib.sha256(sent_text(it).encode("utf-8")).hexdigest()[:16], "problems": p})
    if "--stamp" in a:
        failed = {r["tag"] for r in rows if r["problems"]}
        for it in its:
            if it["tag"] in failed:
                continue
            t = sent_text(it)
            it["chars"] = len(t) if not isinstance(it.get("chars"), str) else str(len(t))
            it["body_sha256_16"] = hashlib.sha256(t.encode("utf-8")).hexdigest()[:16]
        raw = open(os.path.join(HERE, "ops/growth.json"), encoding="utf-8").read()
        m = re.search(r"\n( +)\"", raw)
        with open(os.path.join(HERE, "ops/growth.json"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(g, indent=len(m.group(1)) if m else None, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""))
    if "--json" in a:
        print(json.dumps({"items": len(rows), "failed": bad, "rows": rows}, indent=1, ensure_ascii=False))
    else:
        for r in rows:
            print("%-4s %s  %s  %-14s %4d chars %3d words  %s%s" % ("FAIL" if r["problems"] else "ok", r["tag"], r["day"], r["variant"],
                  r["characters"], r["words_before_required"], r["body_sha256_16"], ("  | " + "; ".join(r["problems"])) if r["problems"] else ""))
        print("%d items, %d failed%s" % (len(rows), bad, " (every passing item stamped)" if "--stamp" in a else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
