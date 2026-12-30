# Release check: PR #621 "Help note v3 in the site's generator" (head 7daea4b7)

Read by an independent reader on 30 Dec 2026, in a fresh clone of `claude/help-note-v3-20261230` at /tmp/reader-621. No repository file was changed, nothing was committed or pushed, and no one was contacted.

## What was checked

- I read the full diff against main (`git diff origin/main...HEAD`) and set it against ops/proposals/help-note-v3-2026-12-30.md: the form, the rules, the table of questions, the six examples, the checks and the draft of the later message.
- `--stat` lists five files: data/help-places.json (+1, `"short": "Montclair"`), netlify/functions/help-places.mjs (+1, the same field), netlify/functions/find-help.mjs (1 line changed), netlify/functions/help-answer.mjs and tools/test_find_help.mjs. None of these is a form field, the consent sentence, the stored consent statement, the privacy notice, app.js, index.html, styles.css or tracking code. In find-help.mjs only the later-message line of `notification()` changed.
- The notice to the mailbox: I built `notification()` for the same row on main and on the branch and diffed the two. The only differences are the note under "the answer" and the later message. Every other line of the notice is identical.
- The short name is a field of the record (`rec(name).short`) and is not worked out from names.
- `wordCount` skips a dash or bullet mark standing alone: `wordCount("- Montclair, Morton Grove — $4,800/month • a") === 5`. `NOTE_WORDS = {min: 50, max: 80, flex: 92}`.
- I wrote my own generator outside the repo and ran it two ways:
  - 39 hand-picked requests, read in full.
  - A sweep of 3,960 requests: 3 kinds of care × 11 sets of towns × 4 dates × 5 ranges × 3 ways of paying. Each was run on the live records, and again with Westminster Place and Lake Forest Place given invented in-range prices, so that the rule against naming them was actually tested.
  - My own word count (tokens holding a letter or digit) matched `leadWords` in all 3,960. The range was 67 to 86 words, mean 77.1. 24 notes were over 80, and every one of those states a fee or a third place.
  - No note named Westminster Place, Presbyterian Living or Lake Forest Place before "Warmly", and none did in the page summary. The only mention is the required disclosure line after the signature, which the proposal keeps unchanged.
  - Every note had exactly one question, "Hi there," and "Warmly," with the signature. No question asked about health or repeated a form question, and no note used an offer word (introduction, tour, call from, passing on) or a ranking or "suitable" word. Every note that states a price carries "Additional fees and care costs may apply." Every note says the list or page is attached.
- Later message: all kinds of care × n = 0, 1, 2, 19 and no request. Each is 59 to 69 words with one question, then "Warmly,", the signature, "Nothing else is sent unless you reply, and your reply goes to no community." and the default line. It never mentions a second message. For n ≥ 3 it is the proposal's draft word for word.
- Walk: I served _dist with a local Node server and ran the real `find-help.mjs` handler behind `/api/find-help`. The store was an in-memory blob stub and no mail was configured, so the page said "the guide's mailbox was not told", as expected. Playwright Chromium submitted four requests:
  - 390 px: assisted living, all 17 towns, as soon as possible, under $5,000.
  - 1280 px: assisted living, Evanston, Lincolnwood and Morton Grove, $7,500 to $10,000.
  - 390 px: kind of care not known, Evanston, Skokie and Wilmette, Medicaid.
  - 1280 px: memory care, Kenilworth.

  What I saw:
  - No console errors, and nothing wider than the screen (scrollWidth 390 and 1280).
  - The line "After the list, you can ask for help comparing..." stands before the form.
  - The invitation appears in the page's answer each time.
  - Lists, prices and range marks render normally.

  Note: help.js does not render `answer.summary`. The page shows `finding()` and `pageHtml()`, which this PR does not change. So the new summary is returned by the API, and the tests check it, but no family sees it. This is the same on main, so it is not caused by this PR.

## Final lines of the tests

| Test | Final line |
| --- | --- |
| `node tools/test_find_help.mjs` | `122 passed, 0 failed` |
| `node tools/test_help_compare.mjs` | `9 passed, 0 failed` |
| `node test.js` | `862/862 passed` |
| `node check-guides.js` | `14740 passed, 0 failed   (14740 checks)` |

The new v3 checks run and pass: the 960 choices, the four situations, the 2,400 ways of paying, the six examples word for word, and the later message.

## Notes I generated

Words = my count before "Warmly". Rules (Y = pass, N = fail):

- G: "Hi there," / "Warmly,"
- Ack: one natural acknowledgment
- Find: what their choices found, with in-range places by name and their price ("/month" only where the page says so, fee named)
- Fee: "Additional fees and care costs may apply" where a price is stated
- Att: whole list attached
- Q: one question, 2 or 3 answers, not already answered
- W: 50 to 80 words, over only for a fee or a third place
- Rank: nothing ranked or called suitable
- WP: no Westminster Place or Presbyterian Living place named
- Off: no health question, no introduction, tour, call or passing on details

| # | Request (choices only) | Words | Question asked | G | Ack | Find | Fee | Att | Q | W | Rank | WP | Off |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | AL, Northbrook, 1-3 mo, $5-7.5k (no price published) | 80 | price questions on a first call, or location | Y | Y | Y | n/a | Y | Y | Y | Y | Y | Y |
| 2 | MC, all 17, 1-3 mo, <$5k (nothing in range) | 76 | what prices include, or ways families pay | Y | Y | Y (lowest $6,999 a month, no name) | Y | Y | Y | Y | Y | Y | Y |
| 3 | AL, Evanston+Glenview+Wilmette, >3 mo, <$5k, VA (nothing in range) | 75 | nearby towns, or how VA benefits might help | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 4 | AL, all 17, ASAP, <$5k | 79 | affordability, level of care, or how soon (= example A) | Y | Y | Y (Montclair $4,800/month + $5,500 fee; Sunrise $4,900/month) | Y | Y | Y | Y | Y | Y | Y |
| 5 | MC, Evanston+Glenview+Highland Park, ASAP, $7.5-10k | 80 | location, affordability, or how soon | Y | Y | Y (3 in + 1 below: counts) | Y | Y | Y | Y | Y | Y | Y |
| 6 | Unsure, Evanston+Skokie+Wilmette, 1-3 mo, no range (kind unknown) | 76 | which level of care fits, or costs first (= example D) | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 7 | Unsure, all 17, no date, $5-7.5k (kind unknown) | 78 | which level of care fits, or costs first | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 8 | AL, Evanston only, 1-3 mo, $7.5-10k | 80 | location, affordability, or level of care | Y | Y | Y (Trulee "from $7,575 (studio) (not stated as monthly)") | Y | Y | Y | Y | Y | Y | Y |
| 9 | AL, Lincolnwood only, 1-3 mo, $5-7.5k | 79 | location, affordability, or level of care | Y | Y | Y (Carrington $7,100/month + $6,000 community service fee) | Y | Y | Y | Y | Y | Y | Y |
| 10 | AL, Morton Grove only, ASAP, <$5k | 80 | location, affordability, or how soon | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 11 | MC, Lake Forest only, 1-3 mo, $7.5-10k (one place, Presbyterian Living) | 80 | price questions, or location | Y | Y | Y (place not named) | n/a | Y | Y | Y | Y | Y | Y |
| 12 | AL, Kenilworth only (no place) | 74 | would one of those towns work | Y | Y | Y | n/a | Y | Y | Y | Y | Y | Y |
| 13 | AL, all 17, 1-3 mo, $7.5-10k | 78 | affordability, level of care, or inspections | Y | Y | Y (counts) | Y | Y | Y | Y | Y | Y | Y |
| 14 | MC, all 17, >3 mo, >$10k | 77 | affordability, inspections, or size | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 15 | AL, all 17, 1-3 mo, $5-7.5k | 78 | affordability, level of care, or inspections | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 16 | AL, Evanston+Lincolnwood, 1-3 mo, $5-7.5k | 80 | location, affordability, or level of care | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 17 | AL, Evanston+Lincolnwood+Morton Grove, 1-3 mo, $7.5-10k | 86 | location, affordability, or level of care | Y | Y | Y (3 places, 2 fees) | Y | Y | Y | Y (flex: fee and third place) | Y | Y | Y |
| 18 | AL, Evanston+Morton Grove, $5-7.5k, Westminster given a test price in range | 77 | location, affordability, or level of care | Y | Y | Y (counts, nothing named) | Y | Y | Y | Y | Y | Y | Y |
| 19 | AL, Evanston only, $5-7.5k, Westminster given a test price in range | 79 | location, affordability, or level of care | Y | Y | Y, but "One of the 4 ... They're marked" (nit) | Y | Y | Y | Y | Y | Y | Y |
| 20 | AL, Evanston+Skokie+Wilmette, $5-7.5k, Medicaid | 78 | Supportive Living Program, or private pay (= example F) | Y | Y | Y | n/a | Y | Y | Y | Y | Y | Y |
| 21 | MC, Wilmette only, >$10k, Medicaid (one place, price published) | 80 | Supportive Living Program, or private pay | Y | Y | Y | n/a | Y | Y | Y | Y | Y | Y |
| 22 | AL, Lake Forest only, $5-7.5k, Medicaid (one place, no price published) | 80 | Supportive Living Program, or private pay | Y | Y | **N**: says "with its published price", but none is published | n/a | Y | Y | Y | Y | Y | Y |
| 23 | MC, Evanston+Glenview+Highland Park+Lake Bluff, $7.5-10k, LTC insurance | 80 | location, affordability, or inspections | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 24 | MC, Wilmette only, >$10k | 80 | nearby towns, or staying in Wilmette | Y | Y | Y (Artis named, in range) | Y | Y | Y | Y | Y | Y | Y |
| 25 | AL, Deerfield only, >3 mo, $7.5-10k | 75 | nearby towns, or staying in Deerfield | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 26 | AL, Deerfield only, 1-3 mo, <$5k (one place, above range) | 77 | nearby towns, or ways families pay | Y | Y | **N** (proposal rule): names Weinberg with its above-range $7,875 | Y | Y | Y | Y | Y | Y | Y |
| 27 | AL, Deerfield only, ASAP, no range | 74 | nearby towns, or staying in Deerfield | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 28 | Unsure, Deerfield only, no range | 76 | which level of care fits, or costs first | Y | Y | Y, but the price is not tied to a kind of care (nit) | Y | Y | Y | Y | Y | Y | Y |
| 29 | MC, Bannockburn only (no place) | 75 | would one of those towns work | Y | Y | Y | n/a | Y | Y | Y | Y | Y | Y |
| 30 | AL, Winnetka+Kenilworth, ASAP (no place) | 76 | would one of those towns work | Y | Y | Y | n/a | Y | Y | Y | Y | Y | Y |
| 31 | MC, Wilmette+Kenilworth, >$10k (one place) | 77 | nearby towns, or staying in these towns | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 32 | AL, all 17, ASAP, no range | 75 | affordability, level of care, or how soon | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 33 | AL, all 17, >3 mo, <$5k, LTC insurance | 79 | affordability, level of care, or inspections | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 34 | MC, all 17, ASAP, <$5k, VA | 79 | what prices include, or how VA benefits help | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 35 | MC, Evanston only, ASAP, $7.5-10k (nothing in range) | 76 | nearby towns, or ways families pay | Y | Y | Y (lowest $11,750 not stated as monthly, no name) | Y | Y | Y | Y | Y | Y | Y |
| 36 | MC, Evanston only, >$10k | 77 | location, affordability, or inspections | Y | Y | Y (Trulee named, in range) | Y | Y | Y | Y | Y | Y | Y |
| 37 | AL, Evanston+Skokie, no date, no range | 79 | location, affordability, or level of care | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 38 | MC, all 17, ASAP, <$5k, Medicaid + own | 77 | Supportive Living Program, or private pay | Y | Y | Y | n/a | Y | Y | Y | Y | Y | Y |
| 39 | Example B (= #1) and example E: word for word | 80 / 79 | as in the proposal | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |

## Defects

1. **The Medicaid note with one place claims a price that does not exist.**
   - Where: netlify/functions/help-answer.mjs line 575.
   - What happens: for n = 1 with Medicaid, the note always says "I've attached the one licensed community there, with its published price and State record." Where the one place publishes no price, that is false.
   - Example: assisted living or memory care, Lake Forest only, Medicaid. The one place is Lake Forest Place, which publishes no price.
   - Reach: the live records produce this. It happened in 120 of my 3,960 sweep requests.
   - Why it matters: it breaks "Every fact and every figure ... comes from answer()" and the proposal's "no price summed up".
   - Tests: tools/test_find_help.mjs line 385 accepts the sentence, so nothing catches it.
   - The page summary repeats it as "The list below has the one licensed community there, with its published price and State record."

2. **With one place whose price is above the range, the place is named with that amount.**
   - Where: netlify/functions/help-answer.mjs lines 522 and 526.
   - Example: assisted living, Deerfield only, under $5,000 or $5,000 to $7,500. The note says "The one community licensed for assisted living in Deerfield is Weinberg Community. It publishes a starting price of $7,875 (not stated as monthly), above your range."
   - Rules involved: the proposal says "With nothing inside the range the lowest published amount is given without a name." (Places inside the range are named; see ops/proposals/help-note-v3-2026-12-30.md.)
   - Tests: tools/test_find_help.mjs line 354 deliberately skips the nothing-in-range check for n = 1 (`limited && n > 1`), so the tests do not hold the note to this rule.
   - Decision needed: either the note gives the amount without a name, or the owner rules that the single place may be named. The proposal's "said plainly" for one place is ambiguous on this point.

3. (nit) "They're marked on the attached list." is used after "One of the N publishes..." (line 537).
   - It can only happen when the single in-range place is Westminster Place or a same_operator place, and those publish no price today, so the live records cannot produce it.

4. (nit) With one place and the kind of care not known, the note says "Its published starting prices begin at $7,875" without naming the kind of care (line 526).
   - Example: unsure, Deerfield only. The price is Weinberg's assisted living price.
   - The proposal's shape for this case gives where prices begin for assisted living and for memory care.

5. (nit) Two questions are not in the proposal's table.
   - Lines 404-405: `townOne` ("Would that town work for you? Reply with a yes...") and `townNone`.
   - Also, `one` says "these towns" where the table has `<town>`.
   - These are reasonable fits for cases the table does not cover, but they are not the proposal's words. `townNone` asks about towns, which the form already asked. Neither question is reached with today's records in my runs.

6. (nit) Trulee's line reads "- Trulee Evanston — from $7,575 (studio) (not stated as monthly)": two brackets in a row (line 499).

7. (pre-existing, outside the PR) help.js does not render `answer.summary`.
   - The page's first block is `finding()`, which names in-range places in a non-alphabetical order (for example "Sunrise of Highland Park (from $4,900) and Montclair Senior Living and Memory Care (from $4,800)").
   - So item (3) of the task, the page's summary, is met in the API and the tests but is not seen on /help/.

Everything else holds:
- Every amount, "/month" and fee is correct.
- The page summary reads as sentences.
- The invitation stays on the list's first page, in the page's answer and before the form.
- The notice changes only in the note and the tailored later message.
- No protected file is touched.

Verdict: hold: the Medicaid one-place note says "with its published price" where none is published (help-answer.mjs:575, e.g. assisted living, Lake Forest, Medicaid), and a single place above the range is named with that amount, against "the lowest published amount is given without a name" (help-answer.mjs:522/526), which the tests skip for n = 1

Reader: agent in cse_014eaiSb5Zib7nmJxGGtqpYF

## Reader check 2026-12-30 (e26afe0)

Checked out e26afe05 in /tmp/reader-621 (clean tree, nothing changed). I read `git diff 7daea4b7..e26afe05`: help-answer.mjs and tools/test_find_help.mjs only. I reran all four suites and my own sweep. The sweep was 5,760 requests: 16 sets of towns, now including Wilmette+Kenilworth, Lincolnwood, Morton Grove, Northbrook and Bannockburn; every kind of care, date and range; own, Medicaid and VA as ways of paying; each run on the live records and again with Westminster Place and Lake Forest Place given test prices inside the range. I also read in full the request behind each defect. Results: 67 to 86 words before Warmly, mean 76.8; 24 notes over 80, each stating a fee or a third place; my word count matched `leadWords` every time; no rule failed, and no Westminster Place or Presbyterian Living place was named before "Warmly" or in the summary. The six examples of ops/proposals/help-note-v3-2026-12-30.md still come out word for word with their word counts.

- Defect 1 (Medicaid, one place, false price claim): fixed. Assisted living or memory care, Lake Forest, Medicaid now ends "I've attached the one licensed community there, with its State record." With two or more places and no price published (assisted living, Northbrook, Medicaid) it says "with their State records". The page summary follows.
- Defect 2 (one place above the range named with its amount): fixed. Assisted living, Deerfield, under $5,000 (or $5,000 to $7,500, VA) now says "The one community licensed for assisted living in Deerfield doesn't publish a starting price under $5,000 a month; its published starting price is $7,875 (not stated as monthly)." Weinberg is not named, and the question is the table's "nothing inside the range" row. This matches the proposal's "the lowest published amount is given without a name". The test now holds this for n = 1 too.
- Defect 3 ("They're" after "One of the"): fixed. With Westminster Place given a test price, "It's marked on the attached list." follows, and Westminster Place is not named.
- Nit 4 (kind of care not known, one place, price without its kind): fixed. It now reads "begin at $7,875 (not stated as monthly) for assisted living."
- Nit 5 (questions not in the table): fixed. `townOne` and `townNone` are removed. `one` now names the town of the one place, e.g. "is staying in Wilmette the priority?" for Wilmette+Kenilworth.
- Nit 6 (two brackets in a row): fixed. The line reads "- Trulee Evanston — from $7,575 (studio, not stated as monthly)". The sweep found no ") (".
- Item 7 (help.js does not show `answer.summary`): still as before. It predates this PR and lies outside it.
- New observation (nit, not from this commit): help-answer.mjs line 557 can print "one of the 2 don't publish one". For example: kind of care not known, Lincolnwood only, no range. The verb should be "doesn't" when the count is one. The proposal's example D, "three of the 5 don't publish one", is unaffected.

Suites' final lines at e26afe05:

| Test | Final line |
| --- | --- |
| `node tools/test_find_help.mjs` | `126 passed, 0 failed` |
| `node tools/test_help_compare.mjs` | `9 passed, 0 failed` |
| `node test.js` | `862/862 passed` |
| `node check-guides.js` | `14740 passed, 0 failed   (14740 checks)` |

Verdict: release

## Reader check 30 Dec 2026 (head 01f7d3e)

I am an independent reader. I made a fresh clone of `claude/help-note-v3-20261230` at /tmp/reader-621, at head 01f7d3e3. I changed no file in the repository, committed nothing, pushed nothing and contacted no one. The tree is clean.

**What I read.** `git diff e26afe0 01f7d3e` touches two files: netlify/functions/help-answer.mjs and tools/test_find_help.mjs. I checked it against ops/proposals/help-note-v3-2026-12-30.md, which is the question table with its 22:0xZ change, the rule on the top range and the six examples. I also checked it against the reference builder, help-note-v3-reference-2026-12-30.js.txt. The code changes are:
- `costCell`: no range mark when the range is `o10`.
- `finding`: `band` is false for `o10`, so the finding gives the plain count.
- `note`: `band` is false for `o10`, so the note gives count and span. The choices now are: location always, affordability not with `o10`, the level of care for assisted living only. Unless the move is as soon as possible, `NOTE_THIRD` (insurance first, then VA) takes the third place.
- Two smaller changes:
  - Kind of care not known: "(neither stated as monthly)" is said once, and the verb is "doesn't" when the count is one.
  - "It's" or "They're" marked now follows the number of places marked, those below the range included.

Both smaller changes match the reference builder line for line. The first one is needed for example D to come out word for word.

**Changed assertions.** I read every changed assertion in the test diff.
- The row range-mark check skips `o10`. The "mark without a range" check now also fails on `o10`.
- noteV3's `band` excludes `o10`. A new check says the `o10` note says nothing of range, within, inside, below or under.
- The expected choices follow the new table.
- `asks about location with all 17 towns` is removed, because the specification now always offers location. A new check, `affordability with the top range`, is added.
- The "They're after One of the" check is narrowed to `...range\. They're`. This had to change, because "One of the 10 ... and four below it. They're marked" is now correct. A new check, "It's with more than one place marked", is added in its place.
- `shouldName` excludes `o10`.
- The six examples are updated to the specification's text.
- Two new checks are added: the top range, and the way of paying in third place.

No assertion is loosened beyond what the specification change requires.

**Final lines of the four suites at 01f7d3e:**

| Test | Final line |
| --- | --- |
| `node tools/test_find_help.mjs` | `128 passed, 0 failed` |
| `node tools/test_help_compare.mjs` | `9 passed, 0 failed` |
| `node test.js` | `862/862 passed` |
| `node check-guides.js` | `14740 passed, 0 failed   (14740 checks)` |

**My sweep.** I wrote my own script outside the repository and ran 31,680 requests through note(). Each request is one combination of:
- 3 price variants: the live records; Westminster Place and Lake Forest Place given test prices inside the ranges; and the same two given test prices of $11,000 and $12,500, with Lake Forest Place also at $4,500.
- 22 sets of towns: all 17; each of 11 single towns, including no-place towns such as Kenilworth; and 10 mixed sets, including all but Evanston.
- 3 kinds of care, 4 dates and 5 ranges.
- 8 sets of ways of paying: own, ltci, va, medicaid, ltci+va, own+medicaid, unsure, va+medicaid.

The question in each note was compared with my own reading of the table: the first row that applies, with the choices in the specification's order and the third place as the specification sets it.

For every `o10` request (6,336), I also built `D.html(D.build(...))` and `pageHtml` and checked:
- No row or table cell carries a range mark.
- The finding on the list's first page and on the page is the same as with no range given, which is the plain count.
- With two or more places, the note gives the count and the span. Its finding paragraph equals the paragraph for no range, up to the tap clause and the unit.
- The note has none of "range", "within", "inside", "below", "under" or "over $10,000".

For one in three of the other requests, the page and the list were compared byte for byte with e26afe0's code.

Every note was compared with e26afe0's note. Each of the 5,409 that differ was classified by which part changed.

**Results.** There are 0 defects.
- Word counts before "Warmly" run from 66 to 89, mean 76.8. 264 notes are over 80, and every one is the shortest form. My count matched `leadWords` every time.
- Every note had "Hi there,", "Warmly," and the signature, with one question at the end.
- Every question is the table's row: 4,350 every other request, 1,450 as soon as possible, 2,360 nothing in range, 1,540 one place, 1,100 no price, 5,700 kind of care not known, 9,900 Medicaid and 5,280 no place.
- The question offers location in every every-other-request and as-soon-as-possible case. It never offers affordability with `o10`.
- With `o10` every check above held.
- No note names Westminster Place or Lake Forest Place before "Warmly", in any variant, and neither does the summary.
- The six examples come out word for word, with 80, 80, 76, 78, 77 and 78 words. I took the text straight from the specification file.

**Differences from e26afe0.**
- Most are the new choices: 1,995, plus 54 where the acknowledgment also changed.
- 2,160 are the top range.
- 880 are the kind of care not known.
- 320 are the "They're marked" agreement, for example care assisted, towns Evanston, Glenview, Highland Park and Lake Bluff, as soon as possible, $7,500 to $10,000. That note now reads "One of the 10 ... within your range, and four below it. They're marked".
- Nothing else changed. Pages and lists outside `o10` are byte for byte unchanged.

**Control run.** I ran the same sweep on e26afe0's code. It flagged the old choices, all the top-range checks and examples A, D and E, so the checks can fail.

**Observations, not defects:**
1. The "They're" agreement and the "doesn't" agreement are outside the four items the task names. They follow the reference builder and the specification's text, and they correct grammar.
2. A note from before this PR: with `o10`, the page's section "Starting prices, as each place prints them" from `answer()` still says "Assisted living starts below your range: ...". For example: assisted living, all 17 towns, 1 to 3 months, over $10,000. That text is not changed by this PR and is not among the items. The note, the rows and both findings are as the specification sets them.

Verdict: release
Reader: agent in cse_014eaiSeF1p4orGeHpHfbmcf
