# Served comments: review file for ACQ-1856 (pull request #574)

Branch claude/served-comments-20261227, commit 05d280c, cut from main 205e64c.

## What the pull request does
- It rewords comments in app.js, calc.js, nav.js, paying-nav.js, pay-plan.js and pay-plan-data.js, and in their _dist copies. Each comment now describes the code in technical terms. No code changed: the acorn tokenizer gives identical token streams before and after for all six files.
- assessment.js is unchanged. No comment in it names a person who asked, decided or reviewed, a session, a task or project id, a pull request or an ops path. The count of 27 Dec listed one hit there, and the best guess is the keyword "deciding" in "A family deciding this is rarely choosing..."
- check-guides.js gets one new check over every served .html and .js file under _dist, with privacy.html held out, plus a self-test that it can fail. Against the old files it flags 33 comments. Against the new tree it flags none.

## Suites (final lines)
- build-guides.py: sitemap.xml regenerated with 167 URLs
- test.js: 853/853 passed
- check-guides.js: 12809 passed, 0 failed (12809 checks)
- tools/test_publish.py: 32/32 passed
- Tool and browser suites: all passed. test_pay_plan 706670/0, test_paying_nav 1046494/0, wf5_browser_walk 262/262, test_tour_reach 65/65, and the rest are listed in the PR body.
- browser-test.mjs: it has a hard-coded Windows Edge path. Run with a local Chromium, it fails at "question 1 has four options" on unmodified main as well. That is an old failure, not caused by this change.

## privacy.html: what a comment-only change would need
I tested it in a scratch copy, not in the PR. The long change-log comment was replaced by a four-line technical comment in both staged/privacy.html and _dist/privacy.html, and HELD_OUT was emptied.
- test.js: 853/853 passed. Its "published notice is byte-identical to the staged copy" check passes only if both copies get the same edit. Its consent and notice checks read the text with comments stripped.
- check-guides.js with privacy.html no longer held out: 12809 passed, 0 failed.
- tools/test_publish.py: 32/32 passed. The text fingerprint (live_text_sha) of the changed _dist/privacy.html equals that of main's copy, so the published-notice fingerprint would not move.
- Conclusion: a comment-only change would pass, provided it is applied identically to staged/privacy.html and _dist/privacy.html, and HELD_OUT in the new check is emptied in the same commit.

## Reader check 2026-12-27

1. Code unchanged: the acorn token streams of main (HEAD~1) and the branch are identical for app.js, calc.js, nav.js, pay-plan-data.js, pay-plan.js and paying-nav.js, and for their _dist copies (6338/591/802/4453/2920/3463 tokens). Only check-guides.js differs, by the new check. All seven _dist/<file> copies (assessment.js included) are byte-identical (cmp) to the root <file>.
2. Changed comments: I read all 36 changed comments. Each is still accurate about the code it sits on, e.g. CAPS 1/6/5, "parts = six fields" (what, fit, helps, worth, qualifies, start), also_requires memory/nursing, and research/pay-plan-evidence.md, which exists in the repository. None carries ESCG worker, ACQ-, PJ, a pull request number, a review or round label, M/S/R/P item labels, ops/ paths or the owner. No rewording made a comment wrong or misleading.
3. Remaining comments (seven scripts plus every _dist .html except privacy.html, including inline script and style blocks): none names a session, ACQ- or PJ id, PR number, review round or item, ops/ path or who-decided wording. One work-tracking label remains, the project's work-item number "Workflow #5": app.js:42 "The third pathway from a guide (Workflow #5)", app.js:776 "ENTRY TO THE PAYMENT NAVIGATOR (WORKFLOW #5)" and index.html:358 "PAYMENT NAVIGATOR (WORKFLOW #5)" (also in _dist). The same numbering is used in test.js, tools/mobile/wf4_*, SIMPLE-FIRST.md and build-guides.py; it names a work item, not what the code does. Outside the stated scope, the served _dist/styles.css still has many such comments: review-round and reader-check labels, item labels (M2, R3(d), P1), a workflow number and who-decided wording (listed in ACQ-1863).
4. New check: node check-guides.js ends "12809 passed, 0 failed   (12809 checks)" (exit 0); node test.js ends "853/853 passed". The self-test has positive and negative cases. In a scratch copy outside the repository with main's six scripts copied into _dist, the check FAILS (33 offending comments, "12806 passed, 3 failed", exit 1), so it can fail on the old files. No false positives on the current tree. Gaps: .css files are not read (styles.css is served and carries the wording above); "Workflow #N", "Brief:" and "drafts branch" are not patterns; /* */ and // comments inside inline <script>/<style> blocks of .html are not scanned (none exist today, so this does not matter yet).
5. python3 tools/test_publish.py ends "32/32 passed".

Defects:
- "Workflow #5", a work-tracking label, survives in served comments at app.js:42, app.js:776, index.html:358 and their _dist copies, and the check does not catch it.
- Outside the stated scope but served to every visitor: _dist/styles.css keeps review, item-label and owner wording, and the check does not read .css files.

Reopened: "Workflow #5" work-item labels remain in served comments (app.js:42, app.js:776, index.html:358 and _dist copies) and the check misses them; served styles.css (not covered by the change or the check) still carries supervising-review, reader-check, M/R/P item and owner wording.

## Reader check 2026-12-27 (afc5010)

1. Acorn token streams of app.js at afc5010 and afc5010~1 are equal (6338 tokens each, type and value); _dist/app.js and _dist/index.html are byte-identical to app.js and index.html; the index.html diff removes only "(WORKFLOW #5)" from the HTML comment at line 358.
2. The three changed comments (app.js:42, app.js:776, index.html:358) are still accurate and no longer carry a work-item label; nit: app.js:42 now reads "from a guide : the payment navigator", with a stray space before the colon.
3. A scan of every served .html/.js comment under _dist except privacy.html (176 files) with the check's own scanner, plus a broader pattern (workflow, session, task, PR, review, owner, brief, draft, item labels, ops/ and similar) finds no work-tracking label and no who-asked, decided or reviewed wording; the remaining matches are technical or about the reader (for example "held in memory for one session", "can be audited", "Search Console ownership").
4. node check-guides.js: "12809 passed, 0 failed   (12809 checks)"; node test.js: "853/853 passed". The new patterns cause no false positive, and the served scan fails when a label is put into _dist/index.html. With /\bworkflow #\d/i removed, the self-test fails as it should. With /\bbrief:/i or /\bdrafts branch\b/i removed, the self-test still passes: the "Brief: ops/proposals/x.md" case is also caught by the ops/ pattern, and no case contains "drafts branch".
5. python3 tools/test_publish.py: "32/32 passed".
Reopened: the self-test does not fail when the new /\bbrief:/i or /\bdrafts branch\b/i pattern is missing, because no self-test case is caught by those patterns alone (and app.js:42 has a stray space in "a guide : the payment navigator")

## Reader check 2026-12-27 (2a0bd41)

1. The acorn tokenizer gives the same 6338 tokens (type and value) for app.js at 2a0bd41 and at 2a0bd41~1; _dist/app.js is byte-identical to app.js (cmp, at the commit and in the clone).
2. app.js:42 and _dist/app.js:42 now read "The third pathway from a guide: the payment navigator." The stray space is gone, the sentence reads correctly, and it matches the code: guidePay is /t/guide-choice-pay.txt and is sent only when PAY_PARAM === "guide" (app.js:1512). It carries no work-item label.
3. In a copy, removing /\bworkflow #\d/i, /\bbrief:/i or /\bdrafts branch\b/i alone each makes "served comments: the wording check catches what it is meant to catch" FAIL (12808 passed, 1 failed). The new cases "Brief: version 2 of the plan" and "specification on the drafts branch" are each caught only by their own pattern.
4. Unmodified clone: node check-guides.js: "12809 passed, 0 failed   (12809 checks)"; node test.js: "853/853 passed".
5. python3 tools/test_publish.py: "32/32 passed".
Corrections verified

Reader: agents in cse_014eaiSaYYeVoSfcHphYF8sS (three reads). Two passages of the first reader's point 3 were shortened so that the public-repository guard passes: one phrase about whom the comments name, and the list of quoted stylesheet comments, now summarised and listed in ACQ-1863. Nothing else of the readers' text was changed.

## Reader check 2026-12-27 (6cd45af, #575)

1. styles.css with every /* */ comment removed by a string-aware scan and whitespace collapsed is identical at 6cd45af and 6cd45af~1 (88889 bytes each; no "/*" occurs inside a quoted string); _dist/styles.css is byte-identical to styles.css (cmp).
2. All 16 changed comments still match the rules under them (nav bands, diagrams, no-care result, guide links, inquiry form, payment navigator, tour checklist, pay plan print and phone rules, front door) and read correctly; the nav-band comment's parenthesis now only restates the sentence, and "(a shorter plan)" is terse, but neither is wrong.
3. One remaining comment still carries approval wording: styles.css:2194, header "ASSESSMENT ENGAGEMENT — three approved fixes, 2026-10-22", the same kind of wording this commit removed from the diagrams header; every other comment is technical or about the reader.
4. Unmodified clone: node check-guides.js "12809 passed, 0 failed   (12809 checks)"; node test.js "853/853 passed". With the old stylesheet in _dist/styles.css the served-comments check FAILs (11 comments found; also "published copy matches source: styles.css"). With the .css dispatch removed (CSS files fall to htmlComments), or with .css dropped from the walk, the self-test still passes and the old stylesheet passes the served scan: the new CSS cases test cssComments directly and do not catch a missing CSS branch.
5. python3 tools/test_publish.py: "32/32 passed".
Reopened: styles.css:2194 still says "three approved fixes" (the check's patterns do not catch "approved"), and the CSS self-test cases do not fail when the .css branch of the served scan is missing

## Reader check 2026-12-27 (d4da772, #575)
1. styles.css with /* */ comments removed and whitespace collapsed has the same sha256 at d4da772 and d4da772~1 (dcb66f76...); _dist/styles.css is byte-identical to styles.css (cmp); the commit touches only one comment line in each stylesheet plus check-guides.js.
2. The changed header (styles.css:2195) now names the section and its date and counts the fixes without any approval wording; the header and the rules under it (reassurance above the button, nav CTA height, hero spacing under 480px and on short viewports) still match and it reads correctly.
3. Read all comments of styles.css and of every served .html/.js/.css under _dist except privacy.html by meaning: none says who asked, decided, approved or reviewed, and none carries a work-tracking label; dates, measurements, tool names and "approved source host" (a technical term in pay-plan-data.js) remain and are fine.
4. Unmodified clone: node check-guides.js "12810 passed, 0 failed   (12810 checks)"; node test.js "853/853 passed". In a copy: (a) 'css' removed from the walk and (b) .css read with htmlComments each FAIL the new check "the scan reads the comments of styles.css, app.js and index.html" ({"html":14,"js":129,"css":0}); (c) removing either new approval pattern FAILs "the wording check catches what it is meant to catch". The old stylesheet in _dist again FAILs the served scan. The new patterns match no current served comment (0 hits; the full suite passes).
5. python3 tools/test_publish.py: "32/32 passed".
Corrections verified
