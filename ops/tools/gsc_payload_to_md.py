#!/usr/bin/env python3
"""Write the rows of a Make Search Console read (the '||gsc||' part of a routine-fire payload) into
ops/research/gsc-<read date>-make.md, so that later sessions read pages and queries from a file instead of
rebuilding them from sentences in earlier results (proposal ops/improve/proposals/2026-12-17-keep-make-search-rows.md).
Aggregate counts about pages and search queries only: no visitor data exists in the payload.

Usage: python3 ops/tools/gsc_payload_to_md.py PAYLOAD_FILE [--out DIR] [--min-impressions 5]
Prints the path written (or 'exists' when the file for that read is already there)."""
import argparse, os, sys


def parse(text):
    if "||gsc||" not in text:
        sys.exit("no '||gsc||' part in the payload")
    body = text.split("||gsc||", 1)[1]
    f = {}
    for part in body.split("||"):
        if "=" in part:
            k, v = part.split("=", 1)
            f[k.strip()] = v.strip()
    def rows(key, sep="^", cols="~"):
        out = []
        for r in filter(None, (f.get(key) or "").split(sep)):
            name, imp, clk, pos = r.rsplit(cols, 3)
            out.append((name, int(imp), int(clk), float(pos)))
        return out
    days = []
    for r in filter(None, (f.get("days") or "").split(";")):
        d, imp, clk, pos = r.split(",")
        days.append((d, int(imp), int(clk), float(pos)))
    return f.get("read", ""), f.get("period", ""), days, rows("queries"), rows("pages")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("payload")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "research"))
    ap.add_argument("--min-impressions", type=int, default=5)
    a = ap.parse_args()
    read, period, days, queries, pages = parse(open(a.payload, encoding="utf-8").read())
    if not read:
        sys.exit("payload has no read= time")
    path = os.path.normpath(os.path.join(a.out, "gsc-%s-make.md" % read[:10]))
    if os.path.exists(path):
        print("exists", path)
        return
    ti = sum(d[1] for d in days); tc = sum(d[2] for d in days)
    pw = sum(d[1] * d[3] for d in days) / ti if ti else 0
    L = ["# Search Console rows, Make read of %s (period %s)" % (read, period), "",
         "Written by ops/tools/gsc_payload_to_md.py from the routine-fire payload. Aggregate counts only.", "",
         "Totals over the days: %d impressions, %d clicks, position %.1f (weighted by impressions)." % (ti, tc, pw), "",
         "## Days", "", "| day | impressions | clicks | position |", "|---|---|---|---|"]
    L += ["| %s | %d | %d | %.1f |" % d for d in days]
    L += ["", "## Pages (all rows Make sent, by impressions)", "", "| page | impressions | clicks | position |", "|---|---|---|---|"]
    L += ["| %s | %d | %d | %.1f |" % p for p in sorted(pages, key=lambda r: -r[1])]
    q = [r for r in queries if r[1] >= a.min_impressions]
    L += ["", "## Queries with %d or more impressions (%d of %d rows Make sent; Make sends queries with 3 or more)"
          % (a.min_impressions, len(q), len(queries)), "", "| query | impressions | clicks | position |", "|---|---|---|---|"]
    L += ["| %s | %d | %d | %.1f |" % r for r in sorted(q, key=lambda r: -r[1])]
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(path)


if __name__ == "__main__":
    main()
