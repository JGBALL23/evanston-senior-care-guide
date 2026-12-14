#!/usr/bin/env python3
"""Placement watch (Q1-5): does each page in placement_watch.json name or link the guide?
Prints one line per page: id, HTTP status, named (the guide's name), linked (its domain).
A page that refuses automated reading shows its status; read it in a browser instead.
Usage: python3 -I ops/research/placement_watch.py [ops/research/placement_watch.json]
"""
import json, sys, os, subprocess, urllib.request
cfg = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "placement_watch.json")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"}
def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return "error " + type(e).__name__, ""
out = []
for p in json.load(open(cfg))["pages"]:
    if p.get("api") == "211":
        st, body = get(f"https://api.211metrochicago.org/api/programs/{p['record']}")
        urls = [f"https://211metrochicago.org/search-for-resources/resource/{p['record']}"]
    else:
        urls = [p["url"]] + [f"{p['url']}?page={i}" for i in range(1, p.get("pages", 1))]
        st, body = None, ""
        for u in urls:
            s, b = get(u); st = st or s; body += b
    low = body.lower()
    out.append({"id": p["id"], "http": st, "named": "evanston senior care guide" in low,
                "linked": "evanstonseniorcareguide.com" in low, "known": bool(p.get("known_placement"))})
for r in out: print(json.dumps(r))
live = sum(1 for r in out if r["named"] or r["linked"])
print(json.dumps({"placements_seen": live, "pages": len(out), "unreadable": [r["id"] for r in out if r["http"] != 200]}))
