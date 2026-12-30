# The short note and the attached list for a request for help: prototype, version 2

A reference for the builds described in the tasks with the keys `family-note-v2-20261230` and
`help-answer-page-v2-20261230`. It is not part of the site. Every fact comes from the site's own generator
(`netlify/functions/help-answer.mjs`); the prototype chooses what the note says first and lays the answer out as a
document. Version 1 (29 Dec 2026) is in this folder's history.

What changed in version 2 (30 Dec 2026):

- The note: 50 to 80 words before the signature (`LIMITS` in `note.mjs`). One acknowledging sentence; what the
  attached list holds, for the kind of care and the towns chosen; what the posted starting prices say against the
  range given (one or two places are named only when they are inside the range and none is a place of the disclosure
  sentence or marked `same_operator`); one question chosen by the timing given. The signature and the required lines
  after it are unchanged.
- The list: a designed document. Page 1 is a summary: title, count, the request in one line, one tinted finding on
  posted prices, a table of community, cost and a phone number that dials (with a small mark "in range", "above
  range" or "below range" where a range was given), the three questions of "Ask each one first", the disclosure
  sentence and the default line. Then one card for each place (name linked to its contact page, "Price source",
  "State visits" where the guide has a record page, address, how to find it in the State's lookup, license through,
  last annual inspection, one small line with the rest of its record). Then "Good to know": the rest of the answer
  word for word. With more than seven places the three questions stand before the table.
- Typefaces from the npm packages `@fontsource/playfair-display` and `@fontsource/dm-sans` (install them beside
  `note.mjs`; without them the system's copies or the fallbacks are used). `mark66.png` is the site's own mark at 66 px.

Run against a checkout of main:

    npm i @fontsource/playfair-display @fontsource/dm-sans
    ESCG_REPO=/path/to/site NODE_PATH=/opt/npm-tools/node_modules node note.mjs '{"care":"memory","towns":["Evanston"],"when":"soon","budget":"7to10","pay":["own"],"followUp":false}' out --pdf
    ESCG_REPO=/path/to/site NODE_PATH=/opt/npm-tools/node_modules ESCG_TODAY=2026-12-30 node test.mjs

Test run of 30 Dec 2026, 15:31Z, on main d29902fc with ESCG_TODAY=2026-12-30:

- 960 combinations of choices built, 0 failures.
- Words before the signature: 62 to 80 in every one (mean 71.9). Exactly one question in every one. No ranking or
  promising word. Every place and price named before the signature stands word for word in the full answer.
- The whole email: 212 words on average, against 1,228 for the answer as the email's text.
- The document: every fact and every link of each listed place, every other line of the answer, the three
  questions and the disclosure sentence are checked to be in it; the range marks are checked against the answer's
  own price lines; a price wording the parser does not know is shown as the site words it and fails the test.
- Rendered and looked at: 7 places, 3 pages; 23 places, 8 pages; 9 places, 5 pages; 1 place, 2 pages; none, 1 page.
  Tagged, Letter, fonts embedded, phone numbers as tel: links.

Not to be changed by a port: the form's fields, the consent sentence, the stored consent statement and its version,
the privacy notice, what the site collects, how any place is presented, the required lines after the signature.
