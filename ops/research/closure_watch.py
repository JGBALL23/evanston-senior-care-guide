#!/usr/bin/env python3
"""Closure watch (scout SC7): Medicare-certified nursing homes near Evanston with a change of ownership.

Reads the newest CMS "Skilled Nursing Facility Change of Ownership" CSV from data.cms.gov/data.json,
keeps Illinois buyers with an effective date on or after --since, joins CCN to Care Compare provider
information (dataset 4pq5-n9py) for the town, and prints the rows in the towns within about 10 miles.
Public data only; prints facility names, never people. Nursing homes only: assisted living and memory
care need the news pass (ops/research/closure-watch-2026-12-13.md).
Usage: python3 -I ops/research/closure_watch.py --since 2026-09-01
       python3 -I ops/research/closure_watch.py --flags   (added 14 Dec 2026, lab sprint seekers)
--flags prints, from Care Compare provider information, the nursing homes near Evanston (TOWNS outside
Chicago, plus the north-side Chicago ZIPs in NEAR_ZIPS) that carry a Special Focus status ("SFF" or
"SFF Candidate") or Medicare's abuse icon, with counts. A home newly marked SFF is the trigger
idea 9 watches for (families there are the most motivated to move a parent). Facility names stay in
ops; naming a home on the site is the owner's yes.
"""
import argparse, csv, datetime as dt, io, json, urllib.request

TOWNS = {"EVANSTON", "SKOKIE", "WILMETTE", "WINNETKA", "KENILWORTH", "GLENVIEW", "NORTHBROOK", "NILES",
         "MORTON GROVE", "LINCOLNWOOD", "PARK RIDGE", "DES PLAINES", "GLENCOE", "NORTHFIELD",
         "HIGHLAND PARK", "DEERFIELD", "CHICAGO"}
NEAR_ZIPS = {"60626", "60645", "60659", "60660", "60640", "60625"}
UA = {"User-Agent": "curl/8.5.0", "Accept": "*/*"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()

IL_NH = ("https://data.cms.gov/provider-data/api/1/datastore/query/4pq5-n9py/0?limit=1500"
         "&conditions%5B0%5D%5Bproperty%5D=state&conditions%5B0%5D%5Bvalue%5D=IL"
         "&conditions%5B0%5D%5Boperator%5D=%3D")

def flags():
    nh = json.loads(get(IL_NH))["results"]
    near = [x for x in nh if (x["citytown"].upper() in TOWNS - {"CHICAGO"})
            or (x["citytown"].upper() == "CHICAGO" and x["zip_code"][:5] in NEAR_ZIPS)]
    print("Care Compare processing date:", nh[0].get("processing_date") if nh else "?")
    print("Illinois homes:", len(nh), "| near Evanston:", len(near))
    print("near, Special Focus (SFF or candidate):", sum(bool(x["special_focus_status"]) for x in near),
          "| near, abuse icon:", sum(x["abuse_icon"] == "Y" for x in near),
          "| Illinois, abuse icon:", sum(x["abuse_icon"] == "Y" for x in nh))
    for x in sorted(near, key=lambda x: (not x["special_focus_status"], x["citytown"])):
        if x["special_focus_status"] or x["abuse_icon"] == "Y":
            print(x["cms_certification_number_ccn"], "|", x["citytown"].upper(), x["zip_code"][:5], "|",
                  x["provider_name"], "|", x["special_focus_status"] or "-", "| abuse icon",
                  x["abuse_icon"], "| overall", x["overall_rating"] or "-")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="YYYY-MM-DD effective date floor")
    ap.add_argument("--flags", action="store_true", help="Special Focus and abuse-icon homes near Evanston")
    a = ap.parse_args()
    if a.flags:
        return flags()
    if not a.since:
        ap.error("--since or --flags is required")
    since = dt.datetime.strptime(a.since, "%Y-%m-%d")
    cat = json.loads(get("https://data.cms.gov/data.json"))
    best = None
    for ds in cat["dataset"]:
        if ds["title"].startswith("Skilled Nursing Facility Change of Ownership :"):
            for d in ds.get("distribution", []):
                u = d.get("downloadURL") or ""
                if u.endswith(".csv") and (best is None or ds.get("modified", "") > best[0]):
                    best = (ds.get("modified", ""), ds["title"], u)
    print("CMS file:", best[1], "modified", best[0])
    rows = csv.DictReader(io.StringIO(get(best[2]).decode("utf-8", "replace")))
    nh = json.loads(get("https://data.cms.gov/provider-data/api/1/datastore/query/4pq5-n9py/0?limit=1500"
                        "&conditions%5B0%5D%5Bproperty%5D=state&conditions%5B0%5D%5Bvalue%5D=IL"
                        "&conditions%5B0%5D%5Boperator%5D=%3D"))["results"]
    nh = {x["cms_certification_number_ccn"]: x for x in nh}
    hits = 0
    for x in rows:
        if x["ENROLLMENT STATE - BUYER"] != "IL":
            continue
        d = dt.datetime.strptime(x["EFFECTIVE DATE"], "%m/%d/%Y")
        if d < since:
            continue
        n = nh.get(x["CCN - BUYER"])
        town = n["citytown"].upper() if n else "?"
        if town in TOWNS or town == "?":
            hits += 1
            print(d.date(), x["CHOW TYPE TEXT"], "|", x["CCN - BUYER"], "|", town,
                  "|", n["provider_name"] if n else x["ORGANIZATION NAME - BUYER"],
                  "| beds", n["number_of_certified_beds"] if n else "")
    print("rows near Evanston:", hits)

if __name__ == "__main__":
    main()
