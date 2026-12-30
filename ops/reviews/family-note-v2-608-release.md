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
