# Release check: comparison sheet corrections (task ACQ-2073, PR #617, branch claude/help-compare-sheet-polish-20261230)

Reader: a fresh-context agent that built none of it; read-only throughout.

## 1. The diff stays within the three corrections
Read `git diff origin/main...HEAD` (merge base 7c2256a). There are two files, 12 lines added and 2 removed:
- `tools/help_compare_pdf.mjs`:
  - adds `const tel = (v) => "tel:+1" + v.replace(/\D/g, "")`, which is the same line as `tools/help_list_pdf.mjs:71`.
  - adds a `value()` wrapper. Only in the `contact` row, and only for the text equal to that place's Phone value, it outputs `<a href="tel:...">`. Every other value is still `esc(t)` as before.
  - adds the CSS `thead th.pt{color:#fff}` and `a{color:#00675f;font-weight:700;text-decoration:underline;text-underline-offset:2pt}`. That rule is the same as the list's link rule at `help_list_pdf.mjs:178`.
- `tools/test_help_compare.mjs`:
  - extends the pair/point loop with a tel: check.
  - adds one check for the header colour, the link style and the disclosure link.

Nothing else changed.
Final line: holds

## 2. The tel: links match the phones shown, and no text changed
- Made sheets: the three-place sheet and the five-place sheet each have exactly one tel: link per place, and each link's digits are the shown phone's digits. Examples: `(847) 492-5000 -> tel:+18474925000` and `(224) 616-2422 -> tel:+12246162422`.
- All 23 phone values in `help-places.mjs` have the `(NNN) NNN-NNNN` form, so the link is always `+1` and 10 digits.
- Comparison with main: I rendered 52 sheets (every town; 2 to 5 places; four sets of points, with and without contact) with both the head module and main's module.
  - The visible text is identical on all 52.
  - Once the tel: anchors are removed, the HTML outside the style block is byte-identical on all 52.
  - No link appears other than tel:+1XXXXXXXXXX and the existing Full disclosure URL.

Final line: holds

## 3. Tests
Last lines on the head:
- `node tools/test_help_compare.mjs`: `10 passed, 0 failed`
- `node test.js`: `862/862 passed`
- `node check-guides.js`: `14740 passed, 0 failed   (14740 checks)`

Would the new checks catch a regression? I tested this in a scratch copy outside the clone.
- With main's `help_compare_pdf.mjs`, the test fails 2 checks ("tel: links ..." in the pair/point loop, and the header/link-style check): `8 passed, 2 failed`.
- With the head module changed so the tel: digits are wrong, the loop check fails: `9 passed, 1 failed`.

The count check (number of tel: links equals the number of places with a phone, and 0 without the contact point) would also catch a stray link anywhere else.
Final line: holds

## 4. Made sheets, PDFs and pictures
I made two sheets with the exported `sheet()`, `fit()` and `html()`, using the same test data as the test file.
- **Sheet A:** The Mather, Three Crowns Park and Westminster Place (Evanston, assisted), with the contact point.
  - Portrait Letter, 1 page (pdfinfo), zoom 1.
- **Sheet B:** Westminster Place, Arbor Terrace Glenview, Belmont Village Glenview, Emerald Place and Vi at The Glen, with price, license, inspection and contact.
  - Landscape Letter, 1 page (pdfinfo), zoom 1.

I took screenshots at deviceScaleFactor 1, in print media and on screen, and looked at them:
- The "Point" header cell is white on the dark navy header and readable. Computed colour: rgb(255,255,255) on rgb(19,50,74).
- The phone numbers and "Full disclosure" are green #00675f, bold and underlined, which is the list's style. Computed: rgb(0,103,95), weight 700, underline. No default blue is left.
- Nothing is broken; columns and rows are as before.

At 390 px wide, scrollWidth is 390 for both sheets. In the card layout each row heading is white on navy, each value names its place, and the phone links are green and underlined.
Final line: holds

## 5. No ranking, no promises, nothing of the person
- The only rank or opening words in the visible text are in the existing note: "Nothing here is ranked or recommended, and no record shows who has an opening."
- No promise appears. No @ or mailto appears. "Your request:" shows only the care type.
- The new links point only to the places' own published phone numbers and to the existing disclosure page.

Final line: holds

## Minor notes (non-blocking)
- The phone link sits in the `.s` (secondary, 9pt) line, but the global `a` rule makes it bold green. That matches the list and reads well; it is just a little heavier than the address weight would suggest.
- The test file's header comment still describes ACQ-2071 only. The new checks carry their own ACQ-2073 comments.

VERDICT: PASS at 381f534936c43f5bea7c38d35bf22d1ca07276c0
Reader: agent in cse_014eaiSbsh7Pkb8An3aPpUA6
