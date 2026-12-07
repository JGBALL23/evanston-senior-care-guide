# Reader review: index (homepage), tour questions, commit 6d77cb7

Branch claude/tour-questions-families-20261207, read in /tmp/reader-index, 7 Dec 2026. Independent reader; no file of the repository changed.

## What the commit changes

One collapsed `<details class="family-asks-row">` row added under the twelve tour questions (#tour), identical in index.html and _dist/index.html (+13 lines each, nothing else changed against main). It holds a summary line, one intro sentence and five numbered questions. There are no quotation marks, no links, no figures, no dates, no money amounts and no cited source in the added text.

## Quotecheck

`python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-index --slug index` printed: "index: no built page at /tmp/reader-index/_dist/guides/index/index.html / SUMMARY: index ?/? found" (exit 1). The homepage is built at _dist/index.html, not under guides/, so the tool cannot read it. I read the change by hand: it has no quotations and cites no pages, so there were none to check or fetch.

## Source behind the change

The added text has no published source. Its basis is the record in /tmp/loop/ops/esc-tour-loop.json (ACQ-685) and ops/operator/facebook-operator.md (E2 result). The owner posted one question in the Lake Forest Facebook group on 6 Dec ("what is the one thing you wish you had asked on the first tour?", about moving a parent into assisted living or memory care). Two members answered, and between them they named the five points. I did not open the Facebook thread (instruction: contact no one, and the comments are not to be quoted). I checked the five items against the supervisor's summary in ACQ-685.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Summary: "Five more that families asked us to add" | the guide's own team ("us") | ACQ-685 / E2: one owner, one group post; two members answered a question. On the page, About: "This guide is my own project" | WHO DEFECT (first person). Correction C1 |
| 2 | "We asked families what they wish they had asked on a first tour. These are their suggestions, in our words:" | "we"; families; first tour | E2 post: the owner ("I keep a free tour checklist") asked "what is the one thing you wish you had asked on the first tour?" of families who moved a parent into assisted living or memory care | Question and "first tour" are the same. "We" is a defect, Correction C2. The audience (AL / memory care families) is narrower than the section's "When you visit a place", but all five questions also apply to any residential community. Same |
| 3 | Eat a meal in the dining room. Are meals served on holidays too? | any community toured | ACQ-685 item (1) | same |
| 4 | Where exactly is the apartment: busy hallway, elevator, kitchen or road? Visit at a busy hour to hear it. | any community toured | ACQ-685 item (2) | same |
| 5 | Is any construction or renovation planned in the coming year? | any community toured | ACQ-685 item (3) | same |
| 6 | If your parent still drives: how is the parking lot secured, lit and plowed? | limited to a parent who drives, in the sentence | ACQ-685 item (4), "if your parent still drives" | same |
| 7 | How do you handle a report of missing belongings: who takes the report, what happens next, how many in the last year? | a question to any community; it makes no claim about any community | ACQ-685 item (5), "keep (5) neutral" | same |

Payer, setting, place and year: none of the added sentences states a payer, a state, a deadline, a cost or a year, so nothing is limited to a case the source does not cover. Links (d): the commit adds none, and the surrounding links are unchanged from main. Advice a family would act on (e): these are questions to ask on a tour. None names someone to call, a deadline or a cost, and each is right for the reader the section addresses (a family touring a community for a parent).

## Required corrections

C1. Summary line. The guide is written in the first person singular throughout ("where I work", "This guide is my own project", "I kept watching families…"). The source is one owner's post that says "I keep a free tour checklist". The members answered a question; they did not ask for anything to be added.
Current: `Five more that families asked us to add`
Corrected: `Five more that families suggested`

C2. Intro sentence. Source sentence (E2 post text, ops/operator/facebook-operator.md, "E2 (Sun 6 Dec, Lake Forest group …)"): "I keep a free tour checklist for North Shore families and want to add what people here learned the hard way".
Current: `We asked families what they wish they had asked on a first tour. These are their suggestions, in our words:`
Corrected: `I asked families what they wish they had asked on a first tour. These are their suggestions, in my words:`
Make the same change in index.html and _dist/index.html.

## Recommended additions

None from a source. Process note, not a text defect: the public reply under the post promised the tips "on the checklist", and the printable PDF (/downloads/senior-living-tour-checklist.pdf) is not changed by this commit. The commit message says the PDF is pinned by test_checklist_pdf and has no generator. Until it is updated, the five questions exist only on the web page.

Quotations checked: 0. Claims scope-checked: 7. Scope defects: 0. Corrections required: 2.
Verdict: publish-ready after corrections. Two who-defects ("us", "we", "our") misstate a one-person guide. The five questions and their scope are the same as the families' suggestions on record.

Reader: agent in cse_014eaiSeaCEQ2BiB9b2sM4vi
Corrections applied: claude/tour-questions-families-20261207 66be440, 2026-12-07, cse_014eaiSeaCEQ2BiB9b2sM4vi

## Reader check 2026-12-07

Commit 66be440 on claude/tour-questions-families-20261207, read in /tmp/reader-index2; index.html and _dist/index.html identical. quotecheck: "index: no built page at /tmp/reader-index2/_dist/guides/index/index.html / SUMMARY: index ?/? found" (homepage is built at _dist/index.html); the changed text has no quotation, link, figure, date or cited page, so nothing to fetch.
- "Five more that families suggested" | source: facebook-operator.md, E2 post: "A question for Lake Forest families who have helped a parent move into assisted living or memory care: what is the one thing you wish you had asked on the first tour?" and E2 RESULT "2 answers from members" | same scope: members answered a question (suggested), they did not ask to add; no "us". C1 applied.
- "I asked families what they wish they had asked on a first tour. These are their suggestions, in my words:" | source: E2 post, "I keep a free tour checklist for North Shore families and want to add what people here learned the hard way" | same scope: one owner asked, first person singular as on the page ("This guide is my own project"), "first tour" as in the question. C2 applied.
Corrections verified
Reader: agent in cse_014eaiSeaCEQ2BiB9b2sM4vi
Corrections verified: 2026-12-07, agent in cse_014eaiSeaCEQ2BiB9b2sM4vi
