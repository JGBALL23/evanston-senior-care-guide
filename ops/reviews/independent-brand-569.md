# Reader check of PR #569 (employment references off general content), 27 Dec 2026

Branch claude/independent-brand-20261227 at 67e50a5 (three commits over main 3be5d41). Against the owner's words of 26 Dec 2026, 19:56 Chicago (owner_decisions 2026-12-27T01:56Z). The reader did not write any part of the PR.

## (1) Changed guides and every printable
- 24 guide pages changed (the 24 the task names). In the built text of each: no "Westminster", no "where the author works", no "I work at"; the one hit for "employee of" (illinois-care-facility-complaint) is the Adult Protective Services Act's "not an employee of the facility", unrelated. No link with ?tour=, #plan-visit or the licensed list in the body. The default line is present on every page.
- All 14 PDFs in _dist/downloads read with pdftotext and their link annotations listed: none names the employer, none says where he works, none has a tour line, no link goes to ?tour=, #tour, #plan-visit, /assisted-living-evanston/ or the licensed list. Each carries "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions." word for word.

## (2) The rewritten inspection-guide sentence
"Run the same searches, read the same records and ask the same questions at every place on your list, including the one you already like best." Advice with no factual claim; it asserts nothing a source must bear. The section heading changed to "Check every community the same way"; no in-page anchor on the built page points at a missing id. Holds.

## (3) Nothing else changed
git diff 3be5d41 67e50a5 --stat names none of index.html, app.js, privacy.html, /assisted-living-evanston/, /senior-living-evanston/, the independent living guide or the licensed-list page. Also changed and not in the task's list: ROUTINE.md (+7 lines: the same rule for future guides and printables), test.js (one assertion: exactly two guide pages may name the employer), check-guides.js and the PDF tests. Consistent with "Apply this direction to ... permanent instructions, templates and automated checks".

## (4) Regenerated sheets read as before apart from the footer
Word-level diff of each of the eight regenerated PDFs against main: the only changes are the removed employer sentences ("Not a Westminster Place publication.", "Independently developed by an employee of Westminster Place in Evanston", "Westminster Place included"), the removed tour line ("Want a tour of Westminster Place, where the author works? Ask online."), and "; it currently receives" becoming "and currently receives" (the default line). evanston-who-to-call shows one block of numbers in a different extraction order, same content.

## Suites on the branch
python3 build-guides.py: exit 0, rebuild leaves no diff. node test.js: 840/840. node check-guides.js: 12806 passed, 0 failed. tools/test_printables_general.py: 0 failures. Every tools/test_*_pdf.py: pass.

## For the owner's review, not the reader's to decide (no correction made)
- The site-wide navigation link "Tour questions" (/#tour) stands on every page, the 24 included: it opens the home page's tour section, which holds the tour request. Site-wide nav is outside this PR and outside the worker's edits.
- 13 guides carry the related line "Looking in Evanston itself?" linking /assisted-living-evanston/, a page whose next step is the tour request (NEXT.md lists that address among tour-request links for posts and emails). The PR leaves it; whether a guide may link it is his decision.

Corrections required: 0.
Verdict: #569 matches the owner's direction as the task describes it; it can go into the morning package.
Reader: agent in cse_014eaiSd5zp1gKSy66u8bByN (the worker session itself, which wrote no part of #569)
