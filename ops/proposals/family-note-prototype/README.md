# The short note and the attached document for a request for help: prototype

A reference for the build described in the task with the key `family-note-short-form-20261230`. It is not part of the
site. Every fact comes from the site's own generator (`netlify/functions/help-answer.mjs`); the prototype chooses what
the note says first and lays the complete answer out as a document.

Run against a checkout of main:

    ESCG_REPO=/path/to/site NODE_PATH=/opt/npm-tools/node_modules node note.mjs '{"care":"assisted","towns":["Evanston"],"when":"now","budget":"5to7","pay":["own"],"followUp":false}' out --pdf
    ESCG_REPO=/path/to/site NODE_PATH=/opt/npm-tools/node_modules ESCG_TODAY=2026-12-29 node test.mjs --pdf

Test run of 30 Dec 2026, 04:05Z, on main d29902fc with ESCG_TODAY=2026-12-29:

- 960 combinations of choices built, 0 failures.
- Words before the signature: 64 to 100 in every one. One question in every one.
- Every place and price named before the signature stands word for word in the full answer; no place of the
  disclosure sentence and none marked `same_operator` is named there.
- The required lines stand word for word in every email; every line of the full answer stands in the document.
- Average length of an email: 228 words, against 1,270 for the answer as the email's text.
- Three rendered documents (one town, all 17 towns, a town with no place): tagged, Letter, fonts embedded, every place present.
