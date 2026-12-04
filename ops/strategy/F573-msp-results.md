# F573: What ranks for "medicare savings program illinois", and what our guide lacked

## Source
- Web search, 4 Dec 2026, "medicare savings program illinois": first results HFS 3757 "Medicare Savings for Qualified Beneficiaries" (hfs.illinois.gov), the Department on Aging's 2026 MSP chart (PDF), and three Illinois Legal Aid Online pages. Read with curl on 4 Dec 2026: HFS 3757 in full; our live guide /guides/illinois-medicare-savings-program/ on main 8bf3790.

## The idea
For a state benefit, Google ranks the agency's own brochure and chart first. A guide earns the click by answering the question that stops a family from applying, with the agency's own words.

## Us today
- Make Search Console read of 2 Dec 2026: the guide 47 impressions at position 40.9; "medicare savings program illinois" at 20.6, "qmb medicaid" at 76.0 and "qualified medicare beneficiary" at 72.0, 0 clicks.
- The guide's 2026 figures match the Department on Aging's 2026 chart (QMB $1,330 a month for one person). HFS 3757's figures are older (QMB $1,215; a $164.90 Part B premium); the guide already explains why it uses the dated chart.
- HFS 3757 says: "The State of Illinois will not place a claim on your estate for the amount of Medicare cost-sharing expenses paid by the state." The guide said nothing about estate recovery, the fear that most often stops families from applying for anything Medicaid pays.

## The gap
The one sentence that answers "will the state take the house for this?" was on the first result and not on our page.

## One test
Applied the same session: commit 07db196 on accuracy PR #173 adds that sentence, scoped to the Medicare costs these programmes pay, links our estate recovery guide for other Medicaid services, and warns that the brochure's income figures are older than the chart. An independent reader checks it (ACQ-553). Metric: impressions and clicks for the guide and for "medicare savings program illinois" in the first Make read after it is live, against 47 impressions and 0 clicks. Kill date: 31 Jan 2027.

## Needs Joseph
Nothing beyond the daily package merge.

## Not applied, and why
The national QMB queries (positions 72-76): the guide is an Illinois page, and Medicare.gov answers the national question.
