#!/usr/bin/env python3
"""Read the guide's 2-1-1 Metro Chicago record (PJ23, scoreboard outside_links).

The record page (211metrochicago.org/search-for-resources/resource/<id>) is drawn by script
and does not render in headless Chromium here; its own public API returns the same record.
Prints counts and flags only: name, whether the tagged link is present, modified_at.
Usage: python3 -I ops/research/read_211.py [RECORD_ID]   (default 98001918)
"""
import json, sys, urllib.request
rid = sys.argv[1] if len(sys.argv) > 1 else "98001918"
req = urllib.request.Request(f"https://api.211metrochicago.org/api/programs/{rid}",
                             headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
with urllib.request.urlopen(req, timeout=30) as r:
    status, body = r.status, r.read().decode("utf-8", "replace")
prog = json.loads(body).get("program", {})
print(json.dumps({
    "record": rid, "http": status, "name": prog.get("name"),
    "modified_at": prog.get("modified_at"),
    "link_present": "evanstonseniorcareguide.com" in body,
    "tag_ls_1205a": "ref=ls-1205a" in body,
}, indent=1))
