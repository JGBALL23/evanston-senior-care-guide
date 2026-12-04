# F569: What ranks for Illinois nursing home pre-admission screening, and what our guide lacked

## Source
- Web search, 4 Dec 2026, "illinois nursing home preadmission screening": the first results are the state's own pages: HFS provider notices of 4 Apr 2017 (prn170404a), 14 Feb 2025 (prn250214b), 16 Sep 2022 (prn220916a), 31 Jul 2008 (prn080731a), 89 Ill. Adm. Code 140.642 and 210 ILCS 45/2-201.5. Read in full with curl on 4 Dec 2026: prn250214b, prn220916a, prn080731a, prn170404a.
- Our live guide /guides/illinois-nursing-home-preadmission-screening/ on main 8bf3790.

## The idea
For a rule question, Google puts the issuing agency's newest notice first. A guide wins the click only by being the clearer, current reading of that notice for a family, so it has to cite the newest one.

## Us today
- Make Search Console read of 2 Dec 2026 (period 2-29 Nov): the page 113 impressions, position 13.8, 1 click. The query "what is a uai screening" (17 impressions) is Virginia's Uniform Assessment Instrument, as ACQ-005 already found: not ours to target.
- The page cited only the 2017 notice and said it could not state today's timeline ("This guide is reading a 2017 notice ... confirm the current turnaround with the CCU"). The 25 Nov accuracy audit checked the cited notice, not whether a newer one existed.

## The gap
HFS's notice of 14 Feb 2025 states the current turnaround (DON request at least 24 hours before discharge, CCU completion within 24 hours, Level I result usually under two hours, Level II usually under 72 hours), the DON score of 29, the family's part in a quick turnaround, and the DON exceptions (out of state, certain emergencies). The page had none of it.

## One test
Applied the same session (ACQ-543): the paragraph rewritten from the 2025 notice on the rolling accuracy review PR (branch claude/accuracy-20261204); the first independent reader reopened three scope and wording points, all fixed in 60c02b5, and a second reader check followed. Metric: clicks and position for the page in the first Make read after the change is live, against 1 click at 13.8. Kill date: 15 Jan 2027. Because audits had missed newer sources, ACQ-545 now checks the four other Illinois guides that rank near page one for newer agency sources.

## Needs Joseph
Nothing beyond the daily package merge.

## Not applied, and why
The page's title and description: changed on 28 Nov (ACQ-102) and still under measurement (the 28-day rule).
