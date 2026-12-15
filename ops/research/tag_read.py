#!/usr/bin/env python3
"""tag_read.py: count genuine visitors for one tagged URL from Netlify observability output.

Why (lab, lens experiments, 14 Dec 2026): every tag read (fb-nsh-1210, hol-lf-1213,
cal-jan for X07, the em-/ls- tags) has been sorted by hand from Netlify's user-agent
lists, with the rules spread over cloud.json guide_landing_read and experiment notes.
Hand sorting gave a crawler (cal-jan, 13 Dec) as readers until a later look. This
script applies the same rules the same way every time, so a read is one cheap topk
call plus this script, and two reads of one tag can be compared.

Input: one or more files, each holding what the Netlify observability tool returned
(the JSON text, or that text JSON-encoded once more as the tool prints it):
  * get-topk query_name user_agents with a URL filter on the tagged address (cheap:
    counts per agent), and/or
  * get-request-detail objects (one per file, or a JSON list of them): these add the
    address, so distinct visitors and data-centre regions can be told apart.

Output: JSON with counts per class and the genuine total. Addresses and agents are
printed only as short hashes, so the output may be pasted into the public repository.

Classes, first match wins (the rules of cloud.json guide_landing_read, 1 Dec 2026,
with the 13 Dec notes of experiments.md):
  preview     Meta and other link-preview fetchers (posting a link fetches it ~15 times)
  bot         crawlers, search and AI agents, curl/python, the site's own publish check
  worker      the worker's own Playwright phone walk (iPhone OS 15_0 ... Version/26.6)
  datacentre  an iPhone OS 13 browser agent (always), or (detail only) a browser agent from a known crawler address or a cloud
              region (Ashburn, Boardman, Council Bluffs, Santa Clara with iPhone OS 13)
  fb_inapp    Facebook or Instagram in-app browser: a person who tapped the link
  browser     any other ordinary browser agent: a person, unless the detail says otherwise
genuine = fb_inapp + browser. With detail files, genuine_visitors counts distinct
(address, agent) pairs among them.

Usage:
  python3 -I ops/research/tag_read.py --tag hol-lf-1213 FILE [FILE ...]
  [--exclude-address-hash H] (repeatable; for a crawler address found earlier)
"""
import argparse
import hashlib
import json
import re
import sys

PREVIEW = ("facebookexternalhit", "facebot", "meta-webindexer", "meta-externalagent",
           "link preview", "linkpreview", "twitterbot", "slackbot", "whatsapp",
           "discordbot", "linkedinbot", "telegrambot", "skypeuripreview", "iframely",
           "embedly", "pinterest")
BOT = ("bot", "googleother", "google-extended", "google-inspectiontool", "crawler", "spider", "crawl", "curl/", "python", "wget", "headless",
       "escg-publish-check", "go-http-client", "okhttp", "java/", "node-fetch", "axios",
       "lighthouse", "pagespeed", "gptbot", "claude", "anthropic", "perplexity",
       "exasearch", "bytespider", "ahrefs", "semrush", "dataforseo", "petalbot",
       "monitor", "uptime", "preview", "scrapy", "httpclient", "feed")
WORKER = re.compile(r"iPhone OS 15_0 .*Version/26\.6 Mobile/15E148")
FB_INAPP = re.compile(r"FBAN|FBAV|FB_IAB|Instagram", re.I)
BROWSER = re.compile(r"^Mozilla/5\.0 .*(Safari|Firefox|Chrome|Edg)/", re.I)
CLOUD_REGIONS = {"ashburn", "boardman", "council bluffs", "the dalles", "columbus",
                 "san jose", "dublin", "frankfurt am main", "singapore"}


def h(text, n=10):
    return hashlib.sha256(text.encode()).hexdigest()[:n]


# Addresses are never written here in clear; only their hashes (first 10 hex of sha256).
KNOWN_CRAWLER_ADDR_HASH = {
    "8507066b1e",  # Tencent Cloud, Santa Clara, iPhone OS 13 agent, hourly cal-jan hits (X07 note, 13 Dec)
}


def classify(agent, address=None, region=None, extra_bad=()):
    a = (agent or "").strip()
    low = a.lower()
    if not a:
        return "bot"
    if any(p in low for p in PREVIEW):
        return "preview"
    if WORKER.search(a):
        return "worker"
    if FB_INAPP.search(a):
        kind = "fb_inapp"
    elif any(p in low for p in BOT) or not BROWSER.search(a):
        return "bot"
    else:
        kind = "browser"
    if address is not None:
        ah = h(address)
        if ah in KNOWN_CRAWLER_ADDR_HASH or ah in extra_bad:
            return "datacentre"
        if region and region.lower() in CLOUD_REGIONS and kind == "browser":
            return "datacentre"
    if "iPhone OS 13_" in a and kind == "browser":
        # an iOS 13 agent in Dec 2026 has so far only been the hourly cloud crawler (X07 note, 13 Dec):
        # count it apart even when no address is known; a request-detail read can still show it genuine
        return "datacentre"
    return kind


def load(path):
    txt = open(path, encoding="utf-8").read().strip()
    obj = json.loads(txt)
    while isinstance(obj, str):
        obj = json.loads(obj)
    return obj


def walk(obj):
    """Yield ('topk', agent, count) or ('detail', agent, address, region)."""
    if isinstance(obj, list):
        for o in obj:
            yield from walk(o)
        return
    if not isinstance(obj, dict):
        return
    if "client" in obj and isinstance(obj["client"], dict):
        c = obj["client"]
        yield ("detail", c.get("user_agent", ""), c.get("address", ""), c.get("region", ""))
        return
    for d in obj.get("data", []) or []:
        attrs = (d or {}).get("attributes", {}) or {}
        for it in attrs.get("items", []) or []:
            yield ("topk", it.get("key", ""), int(it.get("count", 0)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tag", required=True)
    ap.add_argument("--exclude-address-hash", action="append", default=[])
    ap.add_argument("files", nargs="+")
    a = ap.parse_args(argv)
    classes = ["preview", "bot", "worker", "datacentre", "fb_inapp", "browser"]
    req = {k: 0 for k in classes}
    agents = {}
    visitors = set()
    detail_seen = False
    for f in a.files:
        for row in walk(load(f)):
            if row[0] == "topk":
                _, agent, n = row
                k = classify(agent)
                req[k] += n
            else:
                detail_seen = True
                _, agent, addr, region = row
                k = classify(agent, addr, region, set(a.exclude_address_hash))
                req[k] += 1
                if k in ("fb_inapp", "browser"):
                    visitors.add((h(addr), h(agent)))
            agents.setdefault(k, set()).add(h(agent))
    out = {
        "tag": a.tag,
        "requests_by_class": req,
        "genuine_requests": req["fb_inapp"] + req["browser"],
        "genuine_visitors": len(visitors) if detail_seen else None,
        "distinct_agents_by_class": {k: len(v) for k, v in agents.items()},
        "note": ("topk input counts requests, not people: one person can load a page twice; "
                 "add request-detail files for distinct visitors and the data-centre check"
                 if not detail_seen else "distinct (address, agent) pairs among genuine requests"),
    }
    json.dump(out, sys.stdout, indent=1)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
