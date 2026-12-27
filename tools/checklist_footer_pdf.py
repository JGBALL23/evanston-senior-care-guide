#!/usr/bin/env python3
"""Rewrite the footer of the tour checklist PDF so that it says nothing about the owner's employment.

Why (the owner, 26 Dec 2026): "Stop unnecessarily publicizing where I work." "Remove unnecessary references to
my employer and personal employment from general educational content and communications." The checklist is
the printable that families use most and that other organisations hand out. Its footer said who the author
works for, named that community three times and, since 22 Nov 2026, ended with a line offering a tour there.

What this changes, and nothing else:

  * the first three lines of the footer paragraph become the printables' default line and the sentence that
    the checklist ranks no community (see NEW below);
  * the tour line under the paragraph, its hairline and its link are removed;
  * the fourth line ("Educational only, not legal or financial advice. Checked November 2026.") stays as it is.

How: the file has no generator (it was printed once from a page that no longer exists), so the text is replaced
inside the page's own content stream. The three lines keep their positions, font (the embedded Inter Regular
subset, resource /F6), size and colour; each is drawn as one run of the glyphs that are already in the file.
Nothing is embedded. The three content streams (q, the original page, the added tour line) become one.

Needs pikepdf to run. tools/test_checklist_pdf.py checks the result with poppler only.

Usage: python3 tools/checklist_footer_pdf.py [path]
"""
import re
import sys

import pikepdf

PATH = "_dist/downloads/senior-living-tour-checklist.pdf"
FONT = "/F6"                      # /CAAAAA+Inter-Regular
SIZE = 12.0                       # CSS px; the page is drawn at .75pt per px
X = 354.0                         # left edge of the footer paragraph, px
OLD = {952.0: "Independently developed by an employee of Westminster Place in",
       969.0: "Evanston; not a Westminster Place publication; no referral fees. It ranks",
       986.0: "no community: use it on every tour, Westminster Place included."}
KEPT = {1003.0: "Educational only, not legal or financial advice. Checked November 2026."}
# The default line word for word, as on the sheets made since 24 Dec 2026, then what the checklist always said of itself.
NEW = ("Evanston Senior Care Guide is an independent educational resource and currently receives no referral "
       "fees or commissions. It ranks no community: use it on every tour.")
TOUR_LINE = "Want a tour of Westminster Place, where the author works? Ask online."
TOUR_URI_PART = "tour=form"


def maps(font):
    """CID -> text and text -> CID from the font's ToUnicode map; CID -> width from the CIDFont's /W."""
    t = font["/ToUnicode"].read_bytes().decode("latin1")
    to_text = {}
    for blk in re.findall(r"beginbfchar(.*?)endbfchar", t, re.S):
        for cid, uni in re.findall(r"<([0-9A-Fa-f]{4})>\s*<([0-9A-Fa-f]+)>", blk):
            to_text[int(cid, 16)] = "".join(chr(int(uni[i:i + 4], 16)) for i in range(0, len(uni), 4))
    for blk in re.findall(r"beginbfrange(.*?)endbfrange", t, re.S):
        for a, b, uni in re.findall(r"<([0-9A-Fa-f]{4})>\s*<([0-9A-Fa-f]{4})>\s*<([0-9A-Fa-f]{4})>", blk):
            for cid in range(int(a, 16), int(b, 16) + 1):
                to_text[cid] = chr(int(uni, 16) + cid - int(a, 16))
    to_cid = {}
    for cid, ch in sorted(to_text.items()):
        to_cid.setdefault(ch, cid)
    widths, w, i = {}, list(font["/DescendantFonts"][0]["/W"]), 0
    while i < len(w):
        first = int(w[i])
        if isinstance(w[i + 1], pikepdf.Array):
            for k, v in enumerate(w[i + 1]):
                widths[first + k] = float(v)
            i += 2
        else:
            for cid in range(first, int(w[i + 1]) + 1):
                widths[cid] = float(w[i + 2])
            i += 3
    return to_text, to_cid, widths


def shown(ops, operator, to_text):
    items = ops[0] if operator == "TJ" else [ops[0]]
    out = ""
    for it in items:
        if isinstance(it, pikepdf.String):
            b = bytes(it)
            out += "".join(to_text.get(int.from_bytes(b[j:j + 2], "big"), "?") for j in range(0, len(b), 2))
    return out


def main(path):
    pdf = pikepdf.open(path, allow_overwriting_input=True)
    if len(pdf.pages) != 1:
        sys.exit("unexpected structure: %d pages" % len(pdf.pages))
    page = pdf.pages[0]
    to_text, to_cid, widths = maps(page.obj["/Resources"]["/Font"][FONT])
    ins = list(pikepdf.parse_content_stream(page))

    # Each printed line is one BT ... ET block: Tf, Tm, then runs (Tj) with moves (Td) between them.
    blocks, start, font, size, tm = [], None, None, None, None
    for i, (ops, op) in enumerate(ins):
        o = str(op)
        if o == "BT":
            start, tm, text = i, None, ""
        elif o == "Tf":
            font, size = str(ops[0]), float(ops[1])
        elif o == "Tm" and start is not None:
            tm = [float(x) for x in ops]
        elif o in ("Tj", "TJ") and start is not None:
            text += shown(ops, o, to_text) if font == FONT else ""
        elif o == "ET" and start is not None:
            blocks.append({"bt": start, "et": i, "font": font, "size": size, "tm": tm, "text": text})
            start = None
    foot = {b["tm"][5]: b for b in blocks if b["tm"] and b["font"] == FONT and b["size"] == SIZE and b["tm"][4] == X}
    if all(y not in foot or foot[y]["text"] != t for y, t in OLD.items()) and NEW.split(". ")[0] in " ".join(b["text"] for b in blocks):
        print("already rewritten:", path)
        return 0
    for y, t in list(OLD.items()) + list(KEPT.items()):
        if y not in foot or foot[y]["text"] != t:
            sys.exit("the footer is not the one this script knows (line at %s: %r)" % (y, foot.get(y, {}).get("text")))

    # The new paragraph, wrapped to the widest of the old lines (they were set to the same column).
    measure = lambda s: sum(widths[to_cid[ch]] for ch in s) / 1000.0 * SIZE
    missing = sorted(set(ch for ch in NEW if ch not in to_cid or to_cid[ch] not in widths))
    if missing:
        sys.exit("the embedded font has no glyph for: " + " ".join(repr(c) for c in missing))
    limit = max(measure(t) for t in list(OLD.values()) + list(KEPT.values()))
    lines, cur = [], ""
    for word in NEW.split(" "):
        trial = (cur + " " + word).strip()
        if cur and measure(trial) > limit:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    lines.append(cur)
    if len(lines) != len(OLD):
        sys.exit("the new paragraph takes %d lines, not %d: %r" % (len(lines), len(OLD), lines))

    # Replace the runs of the three lines; drop the tour line, its hairline and everything drawn after the page.
    tour = [b for b in blocks if b["text"] == TOUR_LINE]
    if len(tour) != 1:
        sys.exit("the tour line was not found once")
    first_q = next(i for i, (ops, op) in enumerate(ins) if str(op) == "q")
    last_page_et = foot[1003.0]["et"]
    tail = ins[last_page_et + 1:tour[0]["bt"]]
    if [str(op) for ops, op in tail if str(op) not in ("Q", "q", "rg", "g", "gs")]:
        sys.exit("unexpected drawing between the page and the tour line: %r" % [str(op) for ops, op in tail])
    out, i = [], 0
    by_start = {foot[y]["bt"]: (foot[y], line) for (y, _), line in zip(sorted(OLD.items()), lines)}
    while i <= last_page_et:
        if i in by_start:
            b, line = by_start[i]
            for j in range(b["bt"], b["et"] + 1):
                ops, op = ins[j]
                if str(op) in ("BT", "Tf", "Tm", "ET"):
                    if str(op) == "ET":
                        cids = b"".join(to_cid[ch].to_bytes(2, "big") for ch in line)
                        out.append(pikepdf.ContentStreamInstruction([pikepdf.String(cids)], pikepdf.Operator("Tj")))
                    out.append(ins[j])
            i = b["et"] + 1
            continue
        out.append(ins[i])
        i += 1
    # Close what the page left open, exactly as the old third stream did, and draw nothing more.
    depth = 0
    for ops, op in out:
        depth += 1 if str(op) == "q" else -1 if str(op) == "Q" else 0
    out += [pikepdf.ContentStreamInstruction([], pikepdf.Operator("Q"))] * depth
    page.obj["/Contents"] = pdf.make_stream(pikepdf.unparse_content_stream(out))

    annots = page.obj.get("/Annots")
    keep = [a for a in annots if TOUR_URI_PART not in str(a.get("/A", {}).get("/URI", ""))]
    if len(keep) != len(annots) - 1:
        sys.exit("expected one tour link, found %d" % (len(annots) - len(keep)))
    page.obj["/Annots"] = pikepdf.Array(keep)
    pdf.remove_unreferenced_resources()
    pdf.save(path, object_stream_mode=pikepdf.ObjectStreamMode.disable, compress_streams=True, deterministic_id=True)
    print("rewrote the footer: %s" % path)
    for line in lines:
        print("   " + line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else PATH))
