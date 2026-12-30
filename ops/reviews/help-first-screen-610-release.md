# Reader check of #610 (b591989), 2026-12-30

Changed: one sentence pair, the dek of /help/ (identical in tools/build_help.mjs, help/index.html, _dist/help/index.html). Nothing else changed: the form's fields (care, towns, when, budget, pay, email, optional later tick, hidden trap), the consent sentence, the privacy line ("used to answer you and for nothing else ... deletes it after 30 days"), the three facts and the disclosure are byte-identical to the parent; git show b591989 touches only that line in the three files.

- "Say which towns, what kind of care and what monthly range, and see right away, on this page, every licensed place that fits: what the State's record shows about each one, the starting price it prints and what to ask first." -- rests on help.js done() (form hidden, #help-answer shown with r.answer.html) and find-help.mjs returning answer: pageHtml(...) in the POST response. Holds for today, with two faults. (a) It understates what must be given before anything shows: the form also requires the timing, how it will be paid, an email address and the consent tick (validate() and help.js refuse the request without them); "Say three things and see right away" says less than the page asks. (b) "right away" is unconditional, but the function gives no answer (answer: null, "The answer comes to <email> by the end of <day>") when any record is older than MAX_AGE = 31 days; every place was read 2026-12-28, so from 2027-01-29 the sentence is false until records are read again.
- "Nobody needs your name or number first." -- rests on ALLOWED_KEYS (no name, no phone; REJECT_KEYS refuses name/phone). The literal claim holds (neither is ever asked), but "first" implies a name or number is needed later, which the page never asks; and an email address is needed first, before the answer shows, which the sentence leaves unsaid right before a required email field. It also repeats the next line, "Free. No name and no phone number." Says more than the page does (implied later step) and hides the one personal detail that is required.
- 15 seconds at 390 px: screenshot /tmp/reader-610-help-390.png shows the dek at 7 lines (about 55 words) above three checklist lines; readable, but the colon list makes it long and the last sentence duplicates the first checklist item.

node tools/build_help.mjs: wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs (working tree unchanged afterwards)
node test.js: 862/862 passed
node check-guides.js: 14740 passed, 0 failed   (14740 checks)
node tools/test_find_help.mjs: 108 passed, 0 failed

Reopened: the dek omits that an email address (and timing, payment, consent) is required before the answer shows, "Nobody needs your name or number first" implies they are needed later and duplicates the next line, and "right away" has no condition although the function falls back to an emailed answer when records are over 31 days old (from 2027-01-29 with the current 2026-12-28 readings)

## Reader check 2026-12-30 (commit 14f3cfd)

- "Answer five short questions and give an email address, and you see every licensed place that fits: what the State's record shows about each one, the starting price it prints and what to ask first." -- rests on the form (care, towns, when, budget, pay = five fixed-choice questions, then the email field; ALLOWED_KEYS and validate() require exactly these) and on sections()/pageHtml (every place in the chosen towns that fits, the rest named as left out). Holds. Answers finding (a): the email address is now said before it is asked. The consent tick is not named, but it is not a question and sits beside the button; no fault.
- "It shows on this page at once, unless its records are being read again; then it comes by email by the end of the next working day." -- rests on find-help.mjs returning answer: pageHtml(...) in the POST response and help.js done() showing it; on usable() throwing Stop when any record in the chosen towns is over MAX_AGE = 31 days old (answer: null), help.js then saying "The answer comes to <email> by the end of <dueBy>: the records for these towns are being read again first"; and on dueDay() (next Chicago weekday that is not a listed federal holiday). Holds: it says no more than the page says after sending, and the condition answers finding (b). The emailed answer in that case is made by hand from the mailbox notice; if that notice fails (told false) the page says so and gives the address to write to, so the promise is the page's own, not a new one. Note, outside this commit: the email field's hint still says "The answer shows on this page right away" without the condition.
- Removed: "Nobody needs your name or number first." -- answers the earlier finding (implied later step, duplicated "Free. No name and no phone number.", hid the email). Gone; nothing replaces it.
- 15 seconds at 390 px: /tmp/reader-610b-help-390.png shows the dek at 9 lines (about 60 words) above the three checklist lines, all on the first screen; plain words, the order (what you do, what you get, when) reads in one pass. Longer than before by two lines; "unless its records are being read again" is the one vague phrase, but the next clause says what happens.
- Nothing else changed: git show 14f3cfd touches only the dek line in tools/build_help.mjs, help/index.html and _dist/help/index.html (3 files, 3 lines); the rebuild left the working tree clean.

node tools/build_help.mjs: wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs
node test.js: 862/862 passed
node check-guides.js: 14740 passed, 0 failed   (14740 checks)
node tools/test_find_help.mjs: 108 passed, 0 failed

Corrections verified

Reader: agents in cse_014eaiSbhKXnwbYQBZmUyP2W (two readings: b591989, 14f3cfd)
