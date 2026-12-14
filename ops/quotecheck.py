#!/usr/bin/env python3
"""quotecheck: check every quotation in a built guide against the pages the guide cites.

Why it exists (24 Nov 2026): a review compared quotations by reading, and a draft passed with a sentence
that was word-perfect but applied only to people in a Medicare health plan. This tool makes the wording
check mechanical and prints, for every quotation, where it sits in the source (the heading above it and
the text before and after), so that the reviewer's attention goes to SCOPE: who and what the source
sentence applies to. It does not judge scope; the reviewer does, from the context printed here.

Usage
  python3 quotecheck.py --site DIR --slug SLUG [--slug SLUG ...] [--json] [--cache DIR] [--context N]
  python3 quotecheck.py --site DIR --all [--json]

  DIR is a clone of the site (drafts or main); the tool reads DIR/_dist/guides/SLUG/index.html.

Result for each quotation of four or more words
  FOUND            the words are in a cited page (quote marks, list bullets, dashes, capitals and spacing
                   are not compared; a comma or full stop just inside the closing quote may be the guide's own)
  NEAR MATCH       the words are in a cited page, but its hyphenation or punctuation differs from what the
                   guide puts inside quotation marks. Both readings are printed. Correct the guide to the
                   source's characters, unless the difference is only a hyphen that splits a word at a line
                   end in a PDF
  NOT FOUND        the words are in none of the cited pages that could be read: a required correction,
                   unless a cited page could not be read (then check that page by hand)
  Shorter quotations are terms; they are listed, and a missing one is only a note.

Exit code: 0 when every quotation of four or more words was FOUND, 1 when any was a NEAR MATCH or NOT FOUND,
2 on a usage error.
Standard library only (pdftotext is used for PDF pages when it is installed). Network: curl.
"""
import argparse
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
OWN = ("evanstonseniorcareguide.com",)
BLOCK = {"p", "li", "td", "th", "dd", "dt", "blockquote", "h1", "h2", "h3", "h4", "h5", "figcaption", "summary", "div"}
HEAD = {"h1", "h2", "h3", "h4", "h5"}
SKIP = {"script", "style", "noscript", "svg", "template"}


def norm(s):
    s = html.unescape(s)
    s = s.replace("­", "").replace("​", "")
    for a, b in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-"),
                 ("‐", "-"), ("‑", "-"), (" ", " "), ("…", "..."), (" ", " "), (" ", " ")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


DROP = set("'\"`\u2022\u25cf\u25e6\u25aa\u25a0\u00b7\u2023\uf0b7")


def squeeze(s, level=0):
    """Text as compared: quote marks and list bullets removed (a guide turns a source's double quotes into
    single ones inside a quotation, and runs a bulleted list on as a sentence), spacing collapsed, lower case.
    level 1 also drops every space (a link or a line break inside a source sentence leaves a stray space),
    level 2 also drops hyphens, level 3 keeps letters and digits only. Levels 2 and 3 are near matches: the
    words are there, the characters differ. Returns the compared text and, for each of its characters, the
    position in the text given."""
    out, idx, prev_space = [], [], True
    for i, ch in enumerate(s):
        if ch in DROP:
            continue
        if ch == " ":
            if prev_space or level >= 1:
                continue
            prev_space = True
        else:
            if level >= 2 and ch == "-":
                continue
            if level >= 3 and not ch.isalnum():
                continue
            prev_space = False
        out.append(ch.lower())
        idx.append(i)
    return "".join(out), idx


LEVELS = (0, 1, 2, 3)
DIFFERS = {1: "spacing", 2: "hyphenation", 3: "punctuation"}


class Blocks(HTMLParser):
    """Text of a page as a list of blocks, each with the heading above it and the links inside it."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.buf, self.links, self.skip, self.heading, self.tag = [], [], [], 0, "", ""
        self.panels = []  # (title, markup) of expandable panels kept in data-content attributes (Medicare.gov)

    def flush(self, tag=""):
        text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        if text:
            if self.tag in HEAD:
                self.heading = text
            self.blocks.append({"text": text, "heading": self.heading, "links": self.links, "tag": self.tag})
        self.buf, self.links, self.tag = [], [], tag

    def handle_starttag(self, tag, attrs):
        panel = dict(attrs).get("data-content")
        if panel and not self.skip:
            self.panels.append((dict(attrs).get("data-title") or "", panel))
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK or tag == "br":
            if tag != "br":
                self.flush(tag)
            else:
                self.buf.append(" ")
        elif tag == "a":
            href = dict(attrs).get("href") or ""
            if href.startswith("http"):
                self.links.append(href)

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        elif tag in BLOCK:
            self.flush("")

    def handle_data(self, data):
        if not self.skip:
            self.buf.append(data)


def blocks_of(markup, _depth=0):
    p = Blocks()
    p.feed(markup)
    p.flush()
    out = p.blocks
    if _depth == 0:
        # 8 Dec 2026: Medicare.gov keeps the text of its expandable panels in a
        # data-content attribute; read each as blocks under the panel's title.
        for title, content in p.panels:
            for b in blocks_of(content, 1):
                b["heading"] = re.sub(r"\s+", " ", title).strip() or b["heading"]
                out.append(b)
    return out


def ilga_repo(url):
    """13 Dec 2026 (ESCG worker): the same mapping check-citations.sh uses.
    www.ilga.gov refuses automated clients; ILGA's public file repository
    (ftp.ilga.gov, synchronized nightly) carries the same statute and Public
    Act texts. Returns the repository address, or None."""
    u = url.split("#")[0]
    m = re.match(r"https?://(?:www\.)?ilga\.gov/Documents/legislation/ilcs/documents/((\d{4})(\d{4})[^/]*)\.htm$", u, re.I)
    if m:
        return "https://ftp.ilga.gov/ILCS/Ch%%20%s/Act%%20%s/%s.html" % (m.group(2), m.group(3), m.group(1))
    m = re.match(r"https?://(?:www\.)?ilga\.gov/ftp/(.+)$", u, re.I)
    if m:
        return "https://ftp.ilga.gov/" + m.group(1)
    m = re.match(r"https?://(?:www\.)?ilga\.gov/Legislation/PublicActs/View/((\d+)-\d+)$", u, re.I)
    if m:
        return "https://ftp.ilga.gov/Public%%20Acts/%s/%s.htm" % (m.group(2), m.group(1))
    if re.match(r"https://ftp\.ilga\.gov/", u, re.I):
        return u
    return None


def ilga_bundle(cache):
    """The system CA file plus ILGA's missing intermediate (ops/certs), used
    only after openssl proves the intermediate chains to a system root, as in
    check-citations.sh. Kept in the cache directory, never in a site clone."""
    inter = os.path.join(os.path.dirname(os.path.abspath(__file__)), "certs",
                         "sectigo-public-server-authentication-ca-ov-r40.pem")
    sys_ca = next((c for c in (os.environ.get("CURL_CA_BUNDLE"), os.environ.get("SSL_CERT_FILE"),
                               "/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt")
                   if c and os.path.exists(c)), None)
    if not (sys_ca and os.path.exists(inter) and shutil.which("openssl")):
        return None
    try:
        ok = subprocess.run(["openssl", "verify", "-CAfile", sys_ca, inter], capture_output=True, timeout=30).returncode == 0
    except (OSError, subprocess.SubprocessError):
        ok = False
    if not ok:
        return None
    out = os.path.join(cache, "ilga-bundle.pem")
    with open(out, "wb") as f:
        f.write(open(sys_ca, "rb").read() + b"\n" + open(inter, "rb").read())
    return out


def fetch(url, cache):
    """Return (kind, text_or_blocks, note). kind: html | pdf | unreadable."""
    os.makedirs(cache, exist_ok=True)
    path = os.path.join(cache, hashlib.sha256(url.encode()).hexdigest()[:24])
    if not (os.path.exists(path) and os.path.getsize(path) > 0):
        cmd = ["curl", "-sS", "-L", "--compressed", "--max-time", "45", "-A", UA, "-o", path, "-w", "%{http_code}", url.split("#")[0]]
        repo = ilga_repo(url)
        if repo:
            bundle = ilga_bundle(cache)
            cmd = cmd[:-1] + (["--cacert", bundle] if bundle else []) + [repo]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=70)
            code = (r.stdout or "").strip()[-3:]
        except (OSError, subprocess.SubprocessError) as e:
            return "unreadable", "", "curl failed: %s" % e
        if code != "200":
            if os.path.exists(path):
                os.remove(path)
            return "unreadable", "", "HTTP %s" % (code or "none")
    with open(path, "rb") as f:
        raw = f.read()
    if raw[:5] == b"%PDF-":
        if shutil.which("pdftotext"):
            try:
                r = subprocess.run(["pdftotext", "-q", path, "-"], capture_output=True, timeout=120)
                text = r.stdout.decode("utf-8", "replace")
                if text.strip():
                    return "pdf", text, ""
            except (OSError, subprocess.SubprocessError):
                pass
        try:
            import pypdf  # optional
            text = "\n".join((pg.extract_text() or "") for pg in pypdf.PdfReader(path).pages)
            if text.strip():
                return "pdf", text, ""
        except Exception:
            pass
        return "unreadable", "", "PDF and neither pdftotext nor pypdf is available: read it with a web fetch tool"
    try:
        markup = raw.decode("utf-8")
    except UnicodeDecodeError:
        markup = raw.decode("latin-1", "replace")
    return "html", blocks_of(markup), ""


class Source:
    def __init__(self, url, kind, payload, note):
        self.url, self.kind, self.note = url, kind, note
        self.flat, self.marks = "", []          # marks: (offset in flat, heading)
        if kind == "html":
            parts, pos = [], 0
            for b in payload:
                t = norm(b["text"])
                if not t:
                    continue
                self.marks.append((pos, norm(b["heading"])))
                parts.append(t)
                pos += len(t) + 1
            self.flat = " ".join(parts)
        elif kind == "pdf":
            # PDF text breaks lines mid-sentence. A hyphen at a line end is either a word split in two
            # ("locali-" / "ty") or a real hyphen ("self-" / "sustain"): keep both readings.
            self.flat = norm(re.sub(r"(\w)-[ \t]*\n\s*(\w)", r"\1\2", payload))
            other = norm(re.sub(r"(\w)-[ \t]*\n\s*(\w)", r"\1-\2", payload))
            self.variants = [self.flat] + ([other] if other != self.flat else [])
        if not getattr(self, "variants", None):
            self.variants = [self.flat]
        self._sq = {}

    def _squeezed(self, v, level):
        if (v, level) not in self._sq:
            self._sq[(v, level)] = squeeze(self.variants[v], level)
        return self._sq[(v, level)]

    def find(self, needle):
        """(position, length, level, variant) of the needle in the page text as displayed, or (-1, 0, 0, 0).
        Exact comparison first; the looser levels only when it fails."""
        for level in LEVELS:
            key = squeeze(needle, level)[0].strip()
            if len(key) < (2 if level == 0 else 12):
                continue
            for v in range(len(self.variants)):
                low, idx = self._squeezed(v, level)
                j = low.find(key)
                if j >= 0:
                    a, b = idx[j], idx[j + len(key) - 1]
                    return a, b - a + 1, level, v
        return -1, 0, 0, 0

    def heading_at(self, i):
        h = ""
        for pos, head in self.marks:
            if pos > i:
                break
            h = head
        return h

    def context(self, i, n, width, v=0):
        flat = self.variants[v]
        a, b = max(0, i - width), min(len(flat), i + n + width)
        return flat[a:i].strip(), flat[i + n:b].strip()

    def exact(self, i, n, v=0):
        return self.variants[v][i:i + n]


def quotations(block_text):
    """Quotations in a guide block: text between curly double quotes."""
    return [m.group(1) for m in re.finditer(r"“([^”]{2,900})”", block_text)]


def fragments(q):
    """A quotation with an ellipsis is checked piece by piece."""
    q = norm(q)
    parts = [p.strip() for p in re.split(r"\s*(?:\[\s*\.\.\.\s*\]|\.\.\.)\s*", q) if p.strip()]
    return parts or [q]


def locate(frag, sources):
    """Find one fragment; a comma, semicolon or full stop just inside the closing quote may be the guide's own.
    Returns the best hit over all sources: (source, position, length, final-punctuation-trimmed, level, variant)."""
    tries = [frag]
    if frag[-1:] in ".,;:":
        tries.append(frag[:-1].rstrip())
    best = None
    for n, t in enumerate(tries):
        if len(t) < 2:
            continue
        for s in sources:
            if not s.flat:
                continue
            i, width, level, v = s.find(t)
            if i >= 0 and (best is None or level < best[4]):
                best = (s, i, width, n == 1, level, v)
                if level == 0:
                    return best
    return best or (None, -1, 0, False, 0, 0)


def check_slug(site, slug, cache, width):
    page = os.path.join(site, "_dist", "guides", slug, "index.html")
    if not os.path.exists(page):
        return {"slug": slug, "error": "no built page at " + page}
    markup = open(page, encoding="utf-8").read()
    m = re.search(r"<main\b.*?</main>", markup, re.S)
    blocks = blocks_of(m.group(0) if m else markup)
    urls = []
    for b in blocks:
        for u in b["links"]:
            if not any(o in u for o in OWN) and u not in urls:
                urls.append(u)
    sources = []
    for u in urls:
        kind, payload, note = fetch(u, cache)
        sources.append(Source(u, kind, payload, note))
    unread = [{"url": s.url, "why": s.note} for s in sources if s.kind == "unreadable"]
    rows, seen = [], set()
    for b in blocks:
        for q in quotations(b["text"]):
            key = norm(q)
            if key in seen:
                continue
            seen.add(key)
            words = len(key.split())
            frs = fragments(q)
            hits, missing, trimmed, worst = [], [], False, 0
            for fr in frs:
                # prefer the pages linked from the same block, then every cited page
                near = [s for s in sources if s.url in b["links"]]
                s, i, n, trim, level, v = locate(fr, near + [x for x in sources if x not in near])
                if s is None:
                    missing.append(fr)
                else:
                    before, after = s.context(i, n, width, v)
                    hit = {"source": s.url, "heading": s.heading_at(i) if v == 0 else "", "before": before, "after": after}
                    if level:
                        hit["differs_in"] = DIFFERS[level]
                        hit["source_reads"] = s.exact(i, n, v)
                        hit["guide_reads"] = fr
                    hits.append(hit)
                    trimmed = trimmed or trim
                    worst = max(worst, level)
            status = "NOT FOUND" if missing else ("NEAR MATCH" if worst >= 2 else "FOUND")
            rows.append({"quotation": key, "words": words, "kind": "quotation" if words >= 4 else "term",
                         "status": status, "final_punctuation_is_the_guides": trimmed,
                         "guide_heading": norm(b["heading"]), "guide_sentence": norm(b["text"])[:700],
                         "found": hits, "missing_fragments": missing})
    long_rows = [r for r in rows if r["kind"] == "quotation"]
    near = [r for r in long_rows if r["status"] == "NEAR MATCH"]
    bad = [r for r in long_rows if r["status"] == "NOT FOUND"]
    return {"slug": slug, "cited_pages": [{"url": s.url, "kind": s.kind, "chars": len(s.flat), "note": s.note} for s in sources],
            "unreadable_pages": unread, "quotations": len(long_rows), "found": len(long_rows) - len(bad) - len(near),
            "near_match": len(near), "not_found": len(bad), "terms": len(rows) - len(long_rows),
            "terms_not_found": sum(1 for r in rows if r["kind"] == "term" and r["status"] != "FOUND"),
            "rows": rows}


NEAR_HELP = ("NEAR MATCH: the words are in the source, but its hyphenation or punctuation differs from what the guide puts "
             "inside quotation marks. Compare GUIDE READS with SOURCE READS. Inside quotation marks the guide copies the "
             "source character for character, so correct the guide to the source's characters; the one exception is a "
             "hyphen that only splits a word at a line end in a PDF.")


def show(res, width):
    if res.get("error"):
        print("%s: %s" % (res["slug"], res["error"]))
        return
    print("=" * 100)
    print("%s: %d quotations, %d found, %d NEAR MATCH, %d NOT FOUND; %d short terms (%d not found); %d cited pages, %d unreadable"
          % (res["slug"], res["quotations"], res["found"], res["near_match"], res["not_found"], res["terms"],
             res["terms_not_found"], len(res["cited_pages"]), len(res["unreadable_pages"])))
    if res["near_match"]:
        print("  " + NEAR_HELP)
    for u in res["unreadable_pages"]:
        print("  UNREADABLE PAGE (check by hand): %s (%s)" % (u["url"], u["why"]))
    for n, r in enumerate(res["rows"], 1):
        if r["kind"] == "term" and r["status"] == "FOUND":
            continue
        print("-" * 100)
        print("%d. [%s%s] “%s”" % (n, r["status"], "" if r["kind"] == "quotation" else ", short term", r["quotation"]))
        print("   GUIDE, under “%s”: %s" % (r["guide_heading"], r["guide_sentence"]))
        for h in r["found"]:
            print("   SOURCE %s" % h["source"])
            print("     under the heading: %s" % (h["heading"] or "(no heading read; PDF or top of page)"))
            if h.get("differs_in"):
                print("     differs in %s. GUIDE READS:  %s" % (h["differs_in"], h["guide_reads"]))
                print("     %s  SOURCE READS: %s" % (" " * len("differs in %s." % h["differs_in"]), h["source_reads"]))
            print("     before: ...%s" % h["before"][-width:])
            print("     after:  %s..." % h["after"][:width])
        for fr in r["missing_fragments"]:
            print("   NOT IN ANY READABLE CITED PAGE: %s" % fr)
        if r["final_punctuation_is_the_guides"]:
            print("   note: the final punctuation inside the quotation marks is not in the source")
    print()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", required=True)
    ap.add_argument("--slug", action="append", default=[])
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--cache", default="/tmp/quotecheck-cache")
    ap.add_argument("--context", type=int, default=260)
    ap.add_argument("--out", help="write the full report to this file and print only the summary and the rows "
                                  "that are not plainly found (14 Dec 2026: a full report is 30,000 to 40,000 "
                                  "characters; the scope check of every row is the independent reader's work, "
                                  "who gets the file)")
    a = ap.parse_args()
    slugs = list(a.slug)
    if a.all:
        root = os.path.join(a.site, "_dist", "guides")
        slugs = sorted(d for d in os.listdir(root) if os.path.exists(os.path.join(root, d, "index.html")))
    if not slugs:
        print("give --slug SLUG or --all", file=sys.stderr)
        sys.exit(2)
    results = [check_slug(a.site, s, a.cache, a.context) for s in slugs]
    if a.json:
        print(json.dumps(results, indent=1, ensure_ascii=False))
    else:
        if a.out:
            import contextlib, io
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                for r in results:
                    show(r, a.context)
            with open(a.out, "w", encoding="utf-8") as fh:
                fh.write(buf.getvalue())
            for r in results:
                if r.get("error"):
                    print("%s: %s" % (r["slug"], r["error"]))
                    continue
                print("%s: %d quotations, %d found, %d NEAR MATCH, %d NOT FOUND; %d short terms (%d not found); %d cited "
                      "pages, %d unreadable" % (r["slug"], r["quotations"], r["found"], r["near_match"], r["not_found"],
                                                r["terms"], r["terms_not_found"], len(r["cited_pages"]),
                                                len(r["unreadable_pages"])))
                for row in r.get("rows") or []:
                    if row.get("status") != "FOUND":
                        print("[%s%s] %s: \u201c%s\u201d | guide: %s" % (row.get("status"),
                                                                 "" if row.get("kind") == "quotation" else ", short term: a note",
                                                                 r["slug"],
                                                               str(row.get("quotation"))[:220],
                                                               str(row.get("guide_sentence"))[:320]))
                for u in r.get("unreadable_pages") or []:
                    print("UNREADABLE %s: %s (%s)" % (r["slug"], u.get("url"), u.get("why")))
            print("FULL REPORT: %s (%d characters). Every row there shows the guide's sentence beside the passage found: "
                  "the scope check is the independent reader's, who reads that file. Do not print it here."
                  % (a.out, len(buf.getvalue())))
        else:
            for r in results:
                show(r, a.context)
        print("SUMMARY: " + "; ".join("%s %s/%s found%s%s%s" % (
            r["slug"], r.get("found", "?"), r.get("quotations", "?"),
            (", %d NEAR MATCH" % r["near_match"]) if r.get("near_match") else "",
            (", %d NOT FOUND" % r["not_found"]) if r.get("not_found") else "",
            (", %d unreadable page(s)" % len(r["unreadable_pages"])) if r.get("unreadable_pages") else "") for r in results))
    sys.exit(1 if any(r.get("error") or r.get("not_found") or r.get("near_match") for r in results) else 0)


if __name__ == "__main__":
    main()
