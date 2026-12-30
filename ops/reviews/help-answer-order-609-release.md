# Release check of #609 (df9c75c)

Suite (NODE_PATH=/opt/node-tools/node_modules, clone at /tmp/reader-609, working tree clean afterwards):
- python3 build-guides.py: `sitemap.xml regenerated with 194 URLs`
- node tools/build_help.mjs: `wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs`
- node test.js: `862/862 passed`
- node check-guides.js: `14740 passed, 0 failed   (14740 checks)`
- node tools/test_find_help.mjs: `108 passed, 0 failed`

Diff and the parts that must not change:
- help/index.html, _dist/help/index.html, privacy.html, _dist/privacy.html and data/ are unchanged. In find-help.mjs only the import line and the `answer.html` line changed, so the fields, the consent statement and its version are untouched.
- Moving parsePrice, costCell and finding left the emailed document as it was. pdftotext -layout gives byte-identical text before and after for three lists: memory/Evanston+Northbrook/7to10 (7 places), assisted/Evanston/u5/medicaid (4 places) and unsure/17 towns (23 places). The html() output is also identical for 4,800 combinations, old against new, with no throw.
- Links keep data-own-site as before: the rule `l.own || /^Price/` is the same as in toHtml(..., mark=true). Counts: 14 on the 7-place page, 46 on the 23-place page.
- pageHtml did not throw for 6,885 requests (every care type × every pair of towns × every budget × three pay sets, with timing and follow-up varied).

Pictures (/tmp/reader-609-shots):
- memory7-390.png: count line, tinted finding ("None of the seven posts a starting price inside your range", "One posts a memory care price..."), then the table as stacked cards with phone numbers that dial. Readable, nothing cut off.
- memory7-1280.png: the same as a three-column table (Community / Memory care cost / Phone), with an "Above range" tag on Trulee. Clear.
- unsure23-390.png: "23 communities in ten towns", finding "We found starting prices on twelve of the 23 sites", cards with both kinds of care named.
- unsure23-1280.png: three-column table with the column "Starting price posted"; where both prices are given, each note names its kind.
- none-390.png: the finding box says there is no memory care place in Bannockburn and names the ten towns that have one. "Good to know" is shown open.
- none-1280.png: the same at desktop width.

Measured at both widths for all three requests:
- Order is count, finding, table, questions, places, good to know. In the 23-place answer the shared-operator line sits between the table and the questions.
- Every table phone is `tel:+1XXXXXXXXXX` (7 and 23 of them).
- Every details element starts closed and opens on click with JavaScript turned off. The exception is "Good to know" in the no-place answer, which starts open.
- scrollWidth equals the screen width and no element goes past it.
- No link or summary is under 44 px high.
- The disclosure appears once on the page.
- No ranking word. No fact contradicts the generator.

Findings:
1. Good to know puts lines under the wrong heading (netlify/functions/help-answer.mjs:161, pageHtml). Lines with no heading of their own are printed under the last heading shown. When the only payment chosen is Medicaid, sections() puts "Paying" at index 1. Then "The record shows none in Bannockburn." and "Left out, because the record lists no memory care program there: ..." appear under the heading "Paying" (checked for memory / Bannockburn+Evanston+Northbrook / medicaid). In the other answers they sit under "About this list" only because they follow it. Fix: in pageHtml, put every line without a heading in the "About this list" group, or move a Paying section placed by the splice to after them.
2. Important facts are now hidden in the fold (netlify/functions/help-answer.mjs:157-164). These lines used to be visible on the page and now sit only inside the closed "Good to know":
   - "The record shows none in <town>" (the count line just says "in two towns" when three were asked about).
   - "Left out ...".
   - The Medicaid-alone line ("In Illinois it does not pay in a licensed assisted living place"), which the generator deliberately puts before the list.

   A family paying only with Medicaid sees a table of places it cannot use and the reason is folded away. That fails the 15-second test. Fix: when present, show the "none in" towns in or next to the count line, and the Medicaid-alone line in the finding box or just under it.
3. Minor: "Question 2 below asks for the total" now appears inside "Good to know", which comes after the questions (help-answer.mjs:233, text shown at :162). The emailed list has the same wording. Fix: "Question 2 asks for the total" (which also changes the emailed list, so the tests need updating).
4. Minor: the summary reads "Good to know: timing, paying, what this list cannot tell you". It leaves out "changes and deleting", which the task names (help-answer.mjs:164). Fix: add ", changes and deleting".
5. Minor: in the no-place answer "Good to know" starts open (help-answer.mjs:164, `n ? "" : " open"`). The task says closed until tapped. This is defensible because nothing else is shown, but it differs from the task. Fix: drop the `open`, or have the operator confirm the exception.
6. Minor: the shared-operator line appears twice, once under the table and again in "Good to know" (help-answer.mjs:143-144 and 162). Fix: skip that line in the Good to know loop.
7. Cosmetic: `.ha a { display:inline-block; min-height:44px }` breaks inline links out of their sentence. For example "Price read: on its own page, December / 28, 2026", and the "Inspection reports" link drops to its own line (styles.css:189). Fix: give only the links in .ha__l the 44 px target through block padding, or let the text after the link stay on the same line.

Verdict: release-ready after corrections: lines without a heading in "Good to know" go under the right heading, not "Paying" (finding 1); "none in <town>" and the Medicaid-alone line visible outside the fold (finding 2)

## Reader check 2026-12-30 (commit 95be751)

Clone /tmp/reader-609b (branch claude/help-answer-order-20261230); working tree clean after the suite. The commit changes only pageHtml in netlify/functions/help-answer.mjs, `.ha a` and the new `.ha__note` in styles.css and _dist/styles.css, and adds one check to tools/test_find_help.mjs. sections(), the emailed text and the list stay as they were.

Findings:
1. Fixed. Lines without a heading ("The record shows none in", "Left out") now go under "About this list". "Paying" holds only the payment lines. Sweep: 0 lines under the wrong heading.
2. Fixed. A new `.ha__note` box between the finding and the table shows "none in <town>", "Left out ..." and the Medicaid-alone Paying lines. Sweep: 0 answers with places where any of them is only in the fold. In the 1,400 answers with no place (840 have Left out or Medicaid), those lines appear only in "Good to know", which starts open there.
3. Left as it was: "Question 2 below asks for the total" still appears in "Good to know", after the questions (help-answer.mjs:225).
4. Fixed. The summary reads "Good to know: timing, paying, what this list cannot tell you, changes and deleting".
5. Left as it was: in the no-place answer "Good to know" still starts open. A comment now gives the reason. The operator still has to confirm this exception.
6. Fixed. The shared-operator line appears once: 960 of 8,160 answers have it and 0 have it twice. Every 17-town combination checked shows it once.
7. Fixed. `.ha a` is now `padding: 12px 0` (no inline-block). "Price read: on its own page, December 28, 2026" and the "Inspection reports" link stay in their sentence. No link or summary is under 44 px at 390 px.

Suite (NODE_PATH=/opt/node-tools/node_modules):
- python3 build-guides.py: `sitemap.xml regenerated with 194 URLs`
- node tools/build_help.mjs: `wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs`
- node test.js: `862/862 passed`
- node check-guides.js: `14740 passed, 0 failed   (14740 checks)`
- node tools/test_find_help.mjs: `108 passed, 0 failed`

Counts for pageHtml, day 2026-12-30, places marked read_by/own_site_by/ltc_by ["a","b"]: 3 care × 136 town pairs × 5 budgets × 4 pay sets = 8,160 answers.
- Throws: 0.
- "The record shows none in", "Left out" or the Medicaid line only inside the fold, in answers with places: 0 (0 / 0 / 0).
- Lines under the wrong heading in "Good to know": 0. Lines of onPage(secs) missing from the page: 0.
- Shared-operator line more than once: 0.

Pictures (/tmp/reader-609b-shots, 390x844, answer inserted into #answer-body as pageHtml returns it):
- memory/Bannockburn+Evanston+Northbrook/medicaid/u5: count, finding, then the note ("The record shows none in Bannockburn.", Left out Covenant Living of Northbrook and Inspirations of Northbrook, the Medicaid line), then the table of 7.
- unsure/17 towns/medicaid/u5: the Medicaid line under the finding. unsure/17 towns/own: no note.
- memory/Bannockburn alone: finding box, then "Good to know" open.

At 390 px, closed and with every details element open: scrollWidth 390, nothing wider than the screen, no link or summary under 44 px.

New defect (minor, the same kind as finding 6): the lines now shown in the note are printed a second time in "Good to know", under "About this list" or "Paying". This happens in 5,890 of 8,160 answers. Fix: leave the note's lines out of the Good to know loop, as was done for the shared-operator line. Nothing else wrong was introduced: no fact is missing, no throw, no line under the wrong heading, nothing under 44 px and nothing wider than 390 px.

Corrections verified

Reader: agents in cse_014eaiSbhKXnwbYQBZmUyP2W (two readings: df9c75c, 95be751)
