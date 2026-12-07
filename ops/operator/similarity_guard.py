#!/usr/bin/env python3
"""Similarity guard for a day's batch of partner emails (supervising session, 6 Dec 2026).

Why: the daily ceiling of first contacts rises from 20 to 50. The rule that keeps this honest outreach and
not bulk mail is that every email is written for one organisation. This script holds any email whose body,
once the parts every email shares are taken out, is near-same as another email in the same batch.

Use:  python3 -I similarity_guard.py batch.json [--threshold 0.72]
batch.json = [{"tag": "em-1208a", "body": "..."}, ...]
Prints JSON: {"ok": [...tags], "held": [{"tag":..., "like":..., "ratio":...}], "pairs_checked": n}
The first email of a near-same pair is kept; the later one is held.
"""
import difflib
import json
import re
import sys


def core(body: str) -> str:
    """The part of the body that should be individual: greeting, links, disclosure, signature and P.S. removed."""
    t = body.replace("\r", "")
    t = re.sub(r"https?://\S+", " ", t)
    paras = [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip()]
    keep = []
    for p in paras:
        low = p.lower()
        if low.startswith("disclosure:"):
            continue
        # 7 Dec 2026 (owner's disclosure rule, ops/operator/disclosure-policy.md): the shared closing line has no
        # "Disclosure:" label any more, and the signature has a second line; both are shared parts, taken out like the old ones.
        if low.startswith("evanston senior care guide is an independent educational resource") or low.startswith("i run evanston senior care guide, an independent educational resource"):
            continue
        if low.startswith("i work at westminster place in evanston. the guide is my own independent project; it is not a westminster place website"):
            continue
        if low.startswith("p.s."):
            continue
        if low in ("joseph gonzales", "joseph gonzales\nevanston senior care guide"):
            continue
        if re.match(r"^(hello|hi|dear|good (morning|afternoon))\b[^\n]{0,80}[,:]?$", p, re.I) and len(p) < 90:
            continue
        keep.append(p)
    t = " ".join(keep)
    t = re.sub(r"^(hello|hi|dear)\b[^,\n]{0,80},\s*", "", t, flags=re.I)
    return re.sub(r"\s+", " ", t).strip().lower()


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    thr = 0.72
    if "--threshold" in sys.argv:
        thr = float(sys.argv[sys.argv.index("--threshold") + 1])
    batch = json.load(open(args[0], encoding="utf-8"))
    cores = [(b["tag"], core(b["body"])) for b in batch]
    held, ok, checked = [], [], 0
    kept = []
    for tag, c in cores:
        worst = None
        for ktag, kc in kept:
            checked += 1
            r = difflib.SequenceMatcher(None, c, kc, autojunk=False).ratio()
            if worst is None or r > worst[1]:
                worst = (ktag, r)
        if worst and worst[1] >= thr:
            held.append({"tag": tag, "like": worst[0], "ratio": round(worst[1], 2)})
        else:
            kept.append((tag, c))
            ok.append(tag)
    print(json.dumps({"ok": ok, "held": held, "pairs_checked": checked, "threshold": thr}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
