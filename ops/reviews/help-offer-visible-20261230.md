# Release check: the invitation to ask for help comparing (task ACQ-2070, branch claude/help-offer-visible-20261230)

Reader: a fresh-context agent in cse_014eaiSbJZJJTZMdX13JoJqg that built none of it; read-only. Commit read: 80f2645d on 007e10b1 (#613, since merged into main as e9ff1689).

1. Scope: HOLDS. Eight files; find-help.mjs (CONSENT_STATEMENT), the form's fields, the consent sentence and the privacy notice untouched; the table, the shared-operator line, the three questions and the folded places keep their order.
2. The five placements: HOLDS. Note: the invitation and "Just reply to this email." in place of the timing questions. List: a bordered box with "Reply to the email this list came with." in place of "Questions? Reply ...". /help/ answer: a block between the table and the three questions, with mailto:hello@evanstonseniorcareguide.com?subject=Help%20comparing; no form, button or input. FOLLOW_UP: 79 words, one question, four assurances. Before the form: a fourth tick.
3. Word limits and question marks over the 960: HOLDS (the test loops all 960 and asserts n === 960).
4. The two changed assertions: HOLDS (re-pinned, not loosened, with dated comments).
5. Wording and claims: HOLDS. The privacy notice already covers a message sent to the public address ("Any other message you send to that address ... is read the same way").
6. Build and suites from a clean tree: HOLDS. test_find_help 116/0 (browser checks ran), test.js 862/862, check-guides.js 14740/0, simple_first_check 387/387.

Defects named by the reader:
- THE NOTE SHOWS LESS IN 468 OF 960 CHOICES. The invitation (25 words with its reply line) is longer than the timing questions it replaces (15 to 22), so the note falls back to its shorter forms to stay inside NOTE_WORDS (80): 112 lose the names and prices of the places inside the range (the attached list and the page still show them), about 358 lose the opening acknowledgment or the town names, 40 take a new seventh form without "with phone numbers you can tap". The task allows the shorter forms and also says that nothing is shown less; with the fixed sentence (private table row recTNcOuH2qwSq9k1) both cannot hold inside 80 words.
- THE NO-PLACE NOTE lost its offer of another town's list. Worker's correction b4200e72: kept as a statement ("Reply with one of them and I'll send that list.") where it fits inside 80 words: 40 of the 240 no-place notes; the attached page names the towns in all 240.
- FOLLOW_UP dropped "If something was missing or wrong, a line about it helps the next family." and "senior living", to carry the invitation inside 80 words.
- With more than seven places the box stands between the questions and the table on page 1 (not rendered for overflow).

Release check: fails: the note shows less in 468 of 960 choices because of the invitation; the no-place note loses its offer of another town's list (corrected in part by b4200e72); FOLLOW_UP drops its "missing or wrong" line

DECISION FOR THE SUPERVISING SESSION (wording that families see; the sentence is fixed by private table row recTNcOuH2qwSq9k1): (a) take it as built: the shorter forms carry the invitation and every fact stays in the list and on the page; (b) raise NOTE_WORDS.max for the note only (a pinned limit, a Tests changed line); (c) a shorter form of the invitation in the note alone, the sentence unchanged everywhere else. Recommendation: (a), because the list and the page carry every fact. Until then #614 stays review-only; the worker merges nothing.
