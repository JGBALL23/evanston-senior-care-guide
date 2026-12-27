#!/usr/bin/env python3
"""Scope the contract line of the tour checklist PDF to the law it rests on.

The bottom band of the checklist printed "Illinois law: the contract must state the base rate, extra-service fees
and whether the community fee is refundable." That rule is 210 ILCS 9/90 (items 7, 8 and 20), the Assisted Living
and Shared Housing Act: it covers assisted living and shared housing establishment contracts only, not independent
living, a Supportive Living Program setting or a nursing home. The reader check of 27 Dec 2026
(ops/reviews/desk-card-tour-checklist.md on the loop branch, C1) asked for the scope in the line itself.

What this changes, and nothing else: the four text runs of that box (the bold lead and three lines) become

    Illinois assisted living law: the contract must
    state the base rate, extra-service fees and
    whether the community fee is refundable.

in the same positions, fonts (/F8 Inter Bold for the lead, /F6 Inter Regular for the rest), size and colour. Each
line is drawn as one run of glyphs already in the file; nothing is embedded. The box keeps its three lines.

How: the file has no generator (see tools/checklist_footer_pdf.py), so the runs are replaced in the page's
content stream. Needs pikepdf to run. tools/test_checklist_pdf.py checks the result with poppler only.

Usage: python3 tools/checklist_contract_line_pdf.py [path]
"""
import sys

import pikepdf

from checklist_footer_pdf import maps, shown

PATH = "_dist/downloads/senior-living-tour-checklist.pdf"
X, YS = 480.0, (868.0, 885.0, 902.0)
OLD = [("/F8", 868.0, "Illinois law:"),
       ("/F6", 868.0, " the contract must state the base"),
       ("/F6", 885.0, "rate, extra-service fees and whether the"),
       ("/F6", 902.0, "community fee is refundable.")]
LEAD = "Illinois assisted living law:"
LINES = [" the contract must", "state the base rate, extra-service fees and", "whether the community fee is refundable."]
LIMIT = 278.0                     # the box's text width, px (480 to 758)


def main(path):
    pdf = pikepdf.open(path, allow_overwriting_input=True)
    page = pdf.pages[0]
    fonts = page.obj["/Resources"]["/Font"]
    m = {k: maps(fonts[k]) for k in ("/F6", "/F8")}
    ins = list(pikepdf.parse_content_stream(page))

    blocks, start, font = [], None, None
    for i, (ops, op) in enumerate(ins):
        o = str(op)
        if o == "BT":
            start, tm, text = i, None, ""
        elif o == "Tf":
            font = str(ops[0])
        elif o == "Tm" and start is not None:
            tm = [float(x) for x in ops]
        elif o in ("Tj", "TJ") and start is not None and font in m:
            text += shown(ops, o, m[font][0])
        elif o == "ET" and start is not None:
            blocks.append({"bt": start, "et": i, "font": font, "tm": tm, "text": text})
            start = None
    box = [b for b in blocks if b["tm"] and b["tm"][5] in YS and b["tm"][4] >= X]
    if any(b["text"] == LEAD for b in box):
        print("already rewritten:", path)
        return 0
    if [(b["font"], b["tm"][5], b["text"]) for b in box] != OLD:
        sys.exit("the contract box is not the one this script knows: %r" % [(b["font"], b["text"]) for b in box])

    width = lambda f, s: sum(m[f][2][m[f][1][ch]] for ch in s) / 1000.0 * 12.0
    for f, s in [("/F8", LEAD)] + [("/F6", s) for s in LINES]:
        missing = sorted(set(ch for ch in s if ch not in m[f][1]))
        if missing:
            sys.exit("the embedded font %s has no glyph for: %r" % (f, missing))
    lead_w = width("/F8", LEAD)
    if lead_w + width("/F6", LINES[0]) > LIMIT or any(width("/F6", s) > LIMIT for s in LINES[1:]):
        sys.exit("a line is wider than the box")

    new = {box[0]["bt"]: ("/F8", X, LEAD), box[1]["bt"]: ("/F6", X + lead_w, LINES[0]),
           box[2]["bt"]: ("/F6", X, LINES[1]), box[3]["bt"]: ("/F6", X, LINES[2])}
    out, i = [], 0
    while i < len(ins):
        if i in new:
            f, x, s = new[i]
            b = next(b for b in box if b["bt"] == i)
            for j in range(b["bt"], b["et"] + 1):
                ops, op = ins[j]
                o = str(op)
                if o == "Tm":
                    out.append(pikepdf.ContentStreamInstruction(
                        [1, 0, 0, -1, round(x, 5), b["tm"][5]], pikepdf.Operator("Tm")))
                elif o == "ET":
                    cids = b"".join(m[f][1][ch].to_bytes(2, "big") for ch in s)
                    out.append(pikepdf.ContentStreamInstruction([pikepdf.String(cids)], pikepdf.Operator("Tj")))
                    out.append(ins[j])
                elif o in ("BT", "Tf"):
                    out.append(ins[j])
            i = b["et"] + 1
            continue
        out.append(ins[i])
        i += 1
    page.obj["/Contents"] = pdf.make_stream(pikepdf.unparse_content_stream(out))
    pdf.save(path, object_stream_mode=pikepdf.ObjectStreamMode.disable, compress_streams=True, deterministic_id=True)
    print("rewrote the contract line: %s" % path)
    print("   " + LEAD + LINES[0])
    for s in LINES[1:]:
        print("   " + s)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else PATH))
