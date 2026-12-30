# Release check of 030c37b

Read in /tmp/reader-notev2 (branch claude/family-note-v2-20261230, HEAD 030c37b0). The commit changes three files only: netlify/functions/help-answer.mjs (inside note() and listFile only), tools/help_list_pdf.mjs and tools/test_find_help.mjs.

Nothing on the NOT TO BE CHANGED list changed:
- Measured from the merge base with origin/main (f7646a0, which is #604, already merged), help/index.html, netlify/functions/find-help.mjs (consent sentence, stored statement and version, what is collected) and help-places.mjs are unchanged. Direct diffs against origin/main on help/ and find-help.mjs are empty. There is no separate privacy file at the root.
- TRUST, FOLLOW_UP, the disclosure sentences, the sign-off and the required lines after the signature are untouched.
- The page's sentence "A short note with the full list attached comes to this address by the end of the next working day" (help/index.html:161) is still true.
- The "Attach:" line (find-help.mjs:137) and the "(it writes …)" line (find-help.mjs:131) both use note().file, which is the same name the tool writes (b.file = listFile(today, care)). No other file in the repo uses the old name.
- The builds left the working tree clean (git status empty).

## Suite (NODE_PATH=/opt/node-tools/node_modules:/tmp/readerfonts/node_modules)
- node tools/build_help.mjs: `wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs`
- python3 build-guides.py: `sitemap.xml regenerated with 194 URLs`
- node test.js: `862/862 passed`
- node check-guides.js: `14740 passed, 0 failed   (14740 checks)`
- node tools/test_find_help.mjs: `106 passed, 0 failed`. This includes the 960-choice note matrix, the document check for each of the 960, and the mailbox "Attach:" check, which ran live.

## Renders (2026-12-30)
- Memory care in Evanston and Northbrook, 7to10 → Your-memory-care-list-2026-12-30.pdf: **3 pages**, 7 places, 7 tel: links.
  - Page 1 is clear in 15 s.
  - Range mark: Trulee "Above range" ($11,750). North Shore Place ($10,104, kind of care not stated) has no mark, as in the answer.
  - The disclosure sentence is on page 1.
- Unsure, all 17 towns, budget unsure → Your-senior-living-list-2026-12-30.pdf: **9 pages**, 23 places, 23 tel: links.
  - There is no range, so there are no marks, which is correct.
  - The questions come before the table.
  - The disclosure sentence and the shared-operator sentence appear at the end of the table, on page 3.
  - Page 9 holds only the 5-line fine print. The prototype's run had 8 pages.
- Memory care in Bannockburn → Your-memory-care-list-2026-12-30.pdf: **1 page**.
  - It shows the "no licensed place" finding and the 10 other towns, alphabetical.
  - The disclosure sentence and Good to know are present.
- All three PDFs are tagged, Letter, with Playfair Display and DM Sans embedded.

## Other checks
- I read the notes for 11 requests: the case above plus 10 more covering all four care/timing values, all budgets, 1, 2 and 5 towns, and none-found cases. They ran 65 to 77 words each, with one question. Every name and price matched the answer's price lines, and no Westminster Place or Lake Forest Place name appeared.
- I built every 1- and 2-town combination × care × timing × budget (9,180). None threw.

## Findings
- netlify/functions/help-answer.mjs:392: with two places the note and the page summary say "The attached list has all 2 communities…" (for example Lincolnwood). That is 1,660 of 9,180 combinations. The release check that went into c0a6d999 had fixed this to "both", so this is a regression. It came from the prototype. Fix: `n === 2 ? "both" : "all " + n`, and add a test assertion against "all 2".
- netlify/functions/help-answer.mjs:391: with one place that posts no price, the note says "…with its phone number, price and State record. It posts no assisted living price online…" (for example Lake Forest, assisted). The two sentences contradict each other in 660 of 9,180 combinations. Fix: drop "price" from the first sentence (say "phone number and State record"), or say "price as posted" only when one is posted.
- tools/help_list_pdf.mjs:143: the page-1 finding counts a price "without saying for which kind of care" as a price for the chosen care. The memory-care Evanston and Northbrook render says "Two post a memory care price at all". The answer's own price lines show one memory care price (Trulee), and the North Shore Place row itself says the kind is not stated. This happens in 608 of 9,180 combinations. Fix: count only rows whose cost cell came from a segment of the chosen kind (exclude `pr.loose`), or say "post a starting price". Also drop "at all".
- tools/help_list_pdf.mjs:98: cost notes are deduplicated only on exact text, so rows read "Studio. Studio, care included." (Trulee, care "unsure"; 340 combinations). Fix: drop a note that another note on the same row starts with.
- tools/help_list_pdf.mjs:148: the document adds "Want help narrowing this list? Reply to the email it came with." That is a second question in what a family reads, and it offers narrowing, which the guide does not give ("Nothing here is ranked or recommended"). It came from the prototype. Fix: remove it, or reword it to something the pages can give, such as "Questions? Reply to the email it came with."
- tools/help_list_pdf.mjs:211: `.fine{break-inside:avoid}` pushes the 5-line fine print onto a page of its own in the 23-place list (page 9 of 9 is otherwise blank). Fix: allow the block to break, or tighten so it fits on page 8.
- tools/help_list_pdf.mjs:221-223 (header and footer templates): Chromium's header and footer templates do not see the page's @font-face, so the header and footer are set in the fallback (LiberationSans-Bold), not DM Sans. This is cosmetic. Fix: put the DM Sans @font-face inside each template's own `<style>`.
- tools/help_list_pdf.mjs:103: with no place listed, the header's "RECORDS / DATE" falls back to the day of preparation (DEC 30, 2026), not the day the records were read (Dec 28). This is minor. Fix: use the latest `read` of PLACES, or omit the date when nothing is listed.
- netlify/functions/help-answer.mjs:388: "state-licensed" is lowercase, while the note, document and site everywhere else write "State". This is style only. Fix: "State-licensed".
- tools/test_find_help.mjs, in docCheck: the message says "the disclosure sentence is missing from page 1", but the check searches the whole document. In the 23-place list the sentence is on page 3. Fix: correct the label, or check page 1 of the PDF.

Verdict: release-ready after corrections: "all 2" → "both" (help-answer.mjs:392); remove "price" from the one-place sentence when none is posted (help-answer.mjs:391); count only prices of the chosen kind in the page-1 finding and drop "at all" (help_list_pdf.mjs:143); remove or reword "Want help narrowing this list?" (help_list_pdf.mjs:148)

## Reader check 2026-12-30 (commit 6f23652)
Read in /tmp/reader-notev2b (branch claude/family-note-v2-20261230, HEAD 6f236521). The commit changes help-answer.mjs (note() only), help_list_pdf.mjs and test_find_help.mjs. Working tree clean after all runs.
- "all 2" (help-answer.mjs:392): fixed. 0 of 9,180 notes or summaries say "all 2"; two places now read "both". Still wrong, not introduced by this commit: the document's page-1 finding says "We found assisted living starting prices on all two sites." in 476 of 9,180 (e.g. assisted, Bannockburn and Highland Park, budget unsure; help_list_pdf.mjs:147 `pk === n ? "all " + num(n)`).
- One-place note names a price that is not posted (help-answer.mjs:391): fixed. "posted price" only when a price line is posted. 0 of 9,180 one-place notes both name a posted price and say none is posted.
- Page-1 count of prices of the kind asked about (help_list_pdf.mjs:143): fixed for the case found. The render now says "One posts a memory care price; for the other six you have to ask.", and "at all" is gone. NEW DEFECT from this fix: when the only prices posted are of unstated kind, pk is 0 and the sentence reads "No post an assisted living price; for the other three you have to ask." 320 of 9,180 (e.g. assisted, Bannockburn and Northbrook, u5). The new test misses it, because "No".toLowerCase() equals NUM[0].
- Repeated cost notes (help_list_pdf.mjs:98): "Studio. Studio, care included." is gone. NEW DEFECT from this fix: when care is "unsure", Trulee's row now has one note, "Studio, care included.", under both "Assisted living from $7,575" and "Memory care from $11,750". The site says "care included" only for memory care ("assisted living from $7,575 (studio); memory care from $11,750 (studio, care included)"), so the row now suggests the assisted living price includes care. 340 of 9,180. It shows on page 1 of the 23-place render.
- "Want help narrowing this list?" (help_list_pdf.mjs:148): fixed. It now reads "Questions? Reply to the email it came with." No "narrow" in any of the 9,180 documents. The note has exactly one question in all 9,180.
- Fine print on a page of its own: fixed. The 23-place list is 8 pages, and page 8 holds "Changes and deleting" as well as the fine print.
- Header and footer font: fixed. pdffonts lists only PlayfairDisplay and DMSans in all three PDFs, with no LiberationSans.
- Records date with nothing listed: fixed. The Bannockburn header shows no "RECORDS / date". The lists show DEC 28, 2026.
- "state-licensed": fixed ("State-licensed").
- docCheck label: fixed ("missing from the document").
- Suite (NODE_PATH=/opt/node-tools/node_modules:/tmp/readerfonts2/node_modules):
  - build_help: `wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs`
  - test_find_help: `106 passed, 0 failed`
  - test.js: `862/862 passed`
  - check-guides: `14740 passed, 0 failed   (14740 checks)`
- Renders 2026-12-30:
  - Memory care in Evanston and Northbrook, 7to10: 3 pages.
  - Unsure in all 17 towns, budget unsure: 8 pages.
  - Memory care in Bannockburn: 1 page.
  - Page 1 of each was viewed as an image. All are clear, and the disclosure sentence is on page 1 of each.
- Matrix: every 1- and 2-town combination × care × timing × budget (9,180) through note() and html(). None threw, none says "all 2", and no one-place note both names a posted price and says none is posted.
- New defects:
  - (1) "No post an assisted living price; …" on page 1 (320 combinations, help_list_pdf.mjs:146). Fix: when pk is 0, say "None posts an assisted living price; for all N you have to ask", or fall back to the "None of the N posts …" form.
  - (2) "care included" shown under an assisted living price that does not include it (Trulee, care unsure, 340 combinations, help_list_pdf.mjs:98-99). Fix: when two kinds are shown, keep each kind's note beside its own price line (or label it "Memory care: studio, care included."), and drop only identical notes.
  - Minor, pre-existing: "on all two sites" (476 combinations). Fix: "on both sites".
Reopened: page 1 says "No post an assisted living price" in 320 combinations, and Trulee's "care included" now stands under its assisted living price as well (340 combinations, care unsure). Both were introduced by 6f23652.

## Reader check 2026-12-30 (commit eb1b63b)
Read in /tmp/reader-notev2c (branch claude/family-note-v2-20261230, HEAD eb1b63bf). The commit changes only tools/help_list_pdf.mjs (costCell notes and the page-1 sentence) and tools/test_find_help.mjs. The working tree was clean after all runs.
- "No post an assisted living price" (help_list_pdf.mjs:146): fixed. When none of the places posts a price of the kind asked about, page 1 now says "None posts an assisted living price, so ask each one." (or "a memory care price"). Example: assisted, Bannockburn and Northbrook, u5 gives "None of the three posts a starting price inside your range. None posts an assisted living price, so ask each one." This is true against the rows: two show "No price posted", and North Shore Place shows $10,104 with its kind not stated. 0 of 9,180 contain "No post".
- Trulee's "care included" under the assisted living price (help_list_pdf.mjs:98-99): fixed. With two kinds of care shown, each note now names its kind: "Assisted living: studio. Memory care: studio, care included." That matches the price line. I checked every note under two prices in all 9,180 (Trulee, Arbor Terrace Glenview and Highland Park, Sunrise, Modena, Carrington, Montclair) against the places' own price lines. Every kind-named note stands with its own kind. Three notes name no kind, and each one covers the whole line, as on the site: "Its page does not say "a month"" (Trulee, Modena) and "A community service fee of $6,000." (Carrington, listed after both kinds).
- "on all two sites" (pre-existing): fixed. It now reads "on both sites". 0 of 9,180 contain "all two".
- The earlier fixes still hold. No document or note contains "all 2" or "narrow", and none ranks or recommends.
- Suite (NODE_PATH=/opt/node-tools/node_modules:/tmp/readerfonts3/node_modules):
  - build_help: `wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs`
  - test_find_help: `106 passed, 0 failed`
  - test.js: `862/862 passed`
  - check-guides: `14740 passed, 0 failed   (14740 checks)`
- Matrix: every 1- and 2-town combination × care × timing × budget (9,180) through build(), note() and html({nofonts:true}). None threw.
  - "No post": 0
  - "all two": 0
  - "all 2": 0
  - Rows where one note stands under two prices without naming its kind: 0. Strictly, 1,020 kindless notes sit in two-price rows, but every one applies to the whole line: "Its page does not say "a month"" ×680, and Carrington's community service fee ×340.
- Render: unsure, all 17 towns, budget unsure → Your-senior-living-list-2026-12-30.pdf, 8 pages, tagged, Letter, only PlayfairDisplay and DMSans embedded. I viewed page 1 as an image.
  - It is clear. "We found starting prices on twelve of the 23 sites." I counted twelve, which is correct.
  - The questions come before the table.
  - The Trulee row reads "Assisted living: studio. Memory care: studio, care included. Its page does not say "a month"."
- New defects: none found.
Corrections verified

Reader: agents in cse_014eaiSbhKXnwbYQBZmUyP2W (three readings: 030c37b, 6f23652, eb1b63b)
