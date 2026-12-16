#!/usr/bin/env python3
"""tag_read.py: count genuine visits for one tagged URL from Netlify observability totals.

Why (lab, lens experiments, 14 Dec 2026): every tag read (fb-nsh-1210, hol-lf-1213,
cal-jan for X07, the em-/ls- tags) has been sorted by hand from Netlify's user-agent
lists, with the rules spread over cloud.json guide_landing_read and experiment notes.
This script applies the same rules the same way every time, so a read is one cheap
topk call plus this script, and two reads of one tag can be compared.

TOTALS ONLY (rule VISITORS' PRIVACY, 16 Dec 2026, ACQ-1181): the privacy page and
the home page say the site counts actions, not people, and has no way of its own to
recognise a returning visitor. So this script reads get-topk lists only. It no longer
accepts get-request-detail objects (one request's address, place and browser), keeps
no address or address hash, and counts VISITS (requests), never visitors: one reader
who loads a page twice counts twice, and a cloud crawler with an ordinary browser
signature may slip in.

Input: one or more files, each holding what the Netlify observability tool returned
(the JSON text, or that text JSON-encoded once more as the tool prints it) for
get-topk query_name user_agents with a URL filter on the tagged address (counts per
agent). A file that holds request-detail objects is refused.

Output: JSON with request counts per class and the genuine total. Agents are printed
only as short hashes, so the output may be pasted into the public repository.

Classes, first match wins (the rules of cloud.json guide_landing_read, 1 Dec 2026,
with the 13 Dec notes of experiments.md):
  preview     Meta and other link-preview fetchers (posting a link fetches it ~15 times)
  bot         crawlers, search and AI agents, curl/python, the site's own publish check
  worker      the worker's own Playwright phone walk (iPhone OS 15_0 ... Version/26.6)
  datacentre  an iPhone OS 13 browser agent (in Dec 2026 seen only from an hourly cloud crawler)
  fb_inapp    Facebook or Instagram in-app browser: a tap on the link
  browser     any other ordinary browser agent
genuine_visits = fb_inapp + browser.

Usage:
  python3 -I ops/research/tag_read.py --tag hol-lf-1213 FILE [FILE ...]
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


def h(text, n=10):
    return hashlib.sha256(text.encode()).hexdigest()[:n]


def classify(agent):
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
    if "iPhone OS 13_" in a and kind == "browser":
        # an iOS 13 agent in Dec 2026 has so far only been the hourly cloud crawler (X07 note, 13 Dec):
        # count it apart (totals only: no address is read to tell otherwise)
        return "datacentre"
    return kind


def load(path):
    txt = open(path, encoding="utf-8").read().strip()
    obj = json.loads(txt)
    while isinstance(obj, str):
        obj = json.loads(obj)
    return obj


def walk(obj):
    """Yield ('topk', agent, count). Request-detail objects are refused (totals only)."""
    if isinstance(obj, list):
        for o in obj:
            yield from walk(o)
        return
    if not isinstance(obj, dict):
        return
    if "client" in obj and isinstance(obj["client"], dict):
        raise SystemExit("tag_read.py: a request-detail object was given; totals only "
                         "(rule VISITORS' PRIVACY, 16 Dec 2026): use get-topk files")
    for d in obj.get("data", []) or []:
        attrs = (d or {}).get("attributes", {}) or {}
        for it in attrs.get("items", []) or []:
            yield ("topk", it.get("key", ""), int(it.get("count", 0)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tag", required=True)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args(argv)
    classes = ["preview", "bot", "worker", "datacentre", "fb_inapp", "browser"]
    req = {k: 0 for k in classes}
    agents = {}
    for f in a.files:
        for _, agent, n in walk(load(f)):
            k = classify(agent)
            req[k] += n
            agents.setdefault(k, set()).add(h(agent))
    out = {
        "tag": a.tag,
        "requests_by_class": req,
        "genuine_visits": req["fb_inapp"] + req["browser"],
        "distinct_agents_by_class": {k: len(v) for k, v in agents.items()},
        "note": ("totals only: these are visits (requests), not people; one reader can "
                 "load a page twice, and a crawler with a browser agent may slip in"),
    }
    json.dump(out, sys.stdout, indent=1)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
