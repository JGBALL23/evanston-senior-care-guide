# Reader check of #611 (edb6a70), 2026-12-30

Scope: edb6a70 changes one line, the hint under the email field (#hint-email), in the same words in help/index.html, _dist/help/index.html and tools/build_help.mjs (3 files, 3 insertions, 3 deletions). Nothing else changed. After the build the working tree is clean.

- "The answer shows on this page at once, unless its records are being read again." Rests on: find-help.mjs, where answer() is called in the same POST and its result goes back as answer.html. help.js done() puts it in #answer-body as soon as the response arrives. help-answer.mjs usable() throws Stop when a record is more than MAX_AGE = 31 days old (or dated in the future). Then answer is null and help.js says "the records for these towns are being read again first". The readTwice Stop cannot happen while the form is open, because open needs PLACES.every(readTwice). This matches the first paragraph ("It shows on this page at once, unless its records are being read again"). Holds.
- "Either way, a short note with the full list attached comes to this address by the end of the next working day." Rests on: dueDay(), which gives the next weekday after today in Chicago that is not a listed holiday. That is the "by the end of" date that help.js shows and that the mailbox message carries. When the answer was made, notification() tells the guide to send the short note (note()) with the full list attached (tools/help_list_pdf.mjs), and help.js says "A short note with the full list attached comes to ... by the end of <dueBy>". So the sentence holds when the answer was made. It does not hold when a record is too old: no note is made (short is null), and the mailbox is told only "THE PAGE SHOWED NO ANSWER ... Read the records again, make the answer and send it by the day above". The page then says "The answer comes to <email> by the end of <dueBy>", and the first paragraph says "then it comes by email". In that case, then, the page and the function promise the answer by email by the end of the next working day. They do not promise a short note with the full list attached. "Either way" claims more than the page and its function do. Wrong in the too-old case. Smaller point, the same before this commit: if the answer is made but note() fails, the mailbox is told to send the same text, not a note with an attachment.
- Agreement with the first paragraph: the first sentence agrees. The second sentence goes further than the first paragraph, which promises only that the answer "comes by email" when records are being read again.

Suites (NODE_PATH=/opt/node-tools/node_modules), final lines:
- node tools/build_help.mjs: wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs
- node test.js: 862/862 passed
- node check-guides.js: 14740 passed, 0 failed   (14740 checks)
- node tools/test_find_help.mjs: 108 passed, 0 failed

Reopened: "Either way, a short note with the full list attached comes ..." promises the short note with the list attached even when a record is too old. In that case find-help.mjs makes no note and the page (help.js) and the first paragraph promise only that the answer comes by email by the end of the next working day.

## Reader check 2026-12-30 (commit 061bd88)

Scope: 061bd88 changes only the hint under the email field (#hint-email), in the same words in help/index.html, _dist/help/index.html and tools/build_help.mjs (3 files, 3 insertions, 3 deletions). Nothing else changed. After the build the working tree is clean.

- "The answer shows on this page at once, and a short note with the full list attached comes to this address by the end of the next working day." Rests on: find-help.mjs runs answer() in the same POST and returns answer.html, which help.js done() puts in #answer-body at once. dueDay() gives the next weekday in Chicago that is not a listed holiday. notification(made, short) tells the guide to send note() with the list from tools/help_list_pdf.mjs attached, by that day. help.js says "A short note with the full list attached comes to <email> by the end of <dueBy>". This sentence now covers only the case where the answer was made, and the next sentence covers the other case. Holds. Smaller point, the same as before this commit: if note() fails, the mailbox is told to send the same text, with nothing attached.
- "While its records are being read again, the answer comes by email by then instead." Rests on: usable() throws Stop when a record is more than MAX_AGE = 31 days old (or dated in the future). Then made is null, the page shows no answer, and help.js says "The answer comes to <email> by the end of <dueBy>: the records for these towns are being read again first". notification() tells the mailbox "THE PAGE SHOWED NO ANSWER ... Read the records again, make the answer and send it by the day above". "by then" is the same dueBy. It promises no note and no attachment. Holds. The earlier finding is answered.
- Agreement with the first paragraph ("It shows on this page at once, unless its records are being read again; then it comes by email by the end of the next working day."): it agrees. The hint adds the short note in the case where the answer was made, which help.js and notification() also promise.

Suites (NODE_PATH=/opt/node-tools/node_modules), final lines:
- node tools/build_help.mjs: wrote help/index.html (23 places; the example names 4) and netlify/functions/help-places.mjs
- node test.js: 862/862 passed
- node check-guides.js: 14740 passed, 0 failed   (14740 checks)
- node tools/test_find_help.mjs: 108 passed, 0 failed

Corrections verified

Reader: agents in cse_014eaiSbhKXnwbYQBZmUyP2W (two readings: edb6a70, 061bd88)
