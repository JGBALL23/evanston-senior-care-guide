## Release check 2026-12-30

Commit 007e10b on claude/help-texts-second-pass-20261230, read in /tmp/reader-help-texts.

1. Diff origin/main..HEAD (6 files, 70+/14-), every line read: only the dek (help/index.html:76, tools/build_help.mjs:85, _dist copy), costCell `from`, finding() naming, FOLLOW_UP, `own` on the cells (help-answer.mjs:509, help_list_pdf.mjs:92-95) and tests changed. Form fields, CONSENT_STATEMENT, CONSENT_VERSION, the privacy notice, table order (cells still listed.map) and tracking are untouched. Holds.
2. Dek against find-help.mjs/help-answer.mjs: five questions and a required email (find-help.mjs:85-86); the page shows every fitting place with phone (tel link), printed starting price and State record (help-answer.mjs:125,524); answer shown at once (find-help.mjs:200-201); when the records are too old (Stop) no answer, email by dueDay, end of the next working day. Sentences are 9/21/7/20 words. Holds.
3. finding() (help-answer.mjs:349-350) names only when 1 or 2 cells are tagged In range, each has `from` and none is `own`. Both callers set `own` for Westminster Place or same_operator (pageHtml:509, rows():93). `from` comes from the answer's own inside group, and in a 104-cell probe it matched the table cell's price every time. The 960 test passes on page and list. Lake Forest Place cases are withheld. Minor: rows() reads the global PLACES and not build()'s `places`, as rec() at help_list_pdf.mjs:46 already does. It is the same data in production. Holds.
4. FOLLOW_UP is 72 words (NOTE_WORDS 50-80) and has exactly one "?". It keeps the one message agreed to, "Nothing else is sent unless you reply", "your reply goes to no community", and the default line in followUpText. It uses the note's "I" voice. "Said I could write to you once" agrees with the checkbox text "You may write to me once more" (build_help.mjs:116). Holds.
5. build_help: "wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs"; build-guides.py: "sitemap.xml regenerated with 194 URLs"; test_find_help: "112 passed, 0 failed"; test.js: "862/862 passed"; check-guides: "14740 passed, 0 failed (14740 checks)". git status --porcelain is empty. Holds.
6. Tests: four checks were added (finding over the 960 on page and list, the finding unit cases, the FOLLOW_UP limits and assurances, the dek). The one changed assertion (test_find_help.mjs:361) still pins the opening word for word, now with the new text, plus the default line and the signature. Nothing was deleted or loosened. Holds.

Release check: passes

Reader: agent in cse_014eaiSedG2iFLReezb4pdbQ
