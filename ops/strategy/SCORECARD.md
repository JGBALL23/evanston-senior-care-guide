# Scorecard: what each strategy is judged by, and when it is kept, changed, scaled or stopped

Written by the supervising session on 15 Dec 2026, on the owner's words of 14 Dec 2026: "Prioritize meaningful business outcomes over activity volume." "Do not prematurely abandon promising strategies simply because they have not generated immediate results. Consider sample size, conversion timelines, and long-term compounding value. However, establish evidence-based criteria for continuing, improving, scaling, or discontinuing each strategy."

The goal is a tour request from a family that could tour. Everything else on this page is a step toward it or a cost. A reply, a page, a sprint, a send and an hour worked are activity: none of them is a result.

## Baseline (read 14 Dec 2026)

| Number | Value | Source |
|---|---|---|
| Tour requests, ever | 0 | scoreboard |
| Qualified visitors, 28 days | 60: Facebook 31, referral 5, search 6, other 18 | `loopctl.py metrics --days 28` |
| Qualified visitors, 8 to 14 Dec | 12: Facebook 2, referral 4, search 1, other 5 | `loopctl.py efficiency` |
| Qualified visitors, 1 to 7 Dec | 14: Facebook 7, referral 1, search 2, other 4 | same |
| Tour-form views, 28 days | 4 (3 of them 8 to 14 Dec) | same |
| Assessment starts, 28 days | 4 (3 of them 8 to 14 Dec) | same |
| Partner emails sent | 301 in all, 262 in the 28 days | ops/state.json |
| Replies from a person | 30 (counted from the actions on 15 Dec; 31 was one too many) | ops/state.json |
| Placements live (a page of someone else's that names the guide) | 2, since 7 and 11 Dec | ops/research/placement_watch.json |
| Search clicks, three months | 24 | Search Console overview, 14 Dec |
| Local query with impressions | one: 14 impressions at position 74 | Search Console read of 9 Dec |
| Live pages | 109; 41 of 106 guides never named in anything sent | sitemap; ops/research/ranked-but-never-sent-2026-12-14.md |

What these numbers allow: at about two qualified visitors a day, no tour request in a month is what any conversion under about 2% produces. The form cannot be judged on 4 views. The shortage is families arriving, not pages, and not yet the form.

## The strategies

Each line: the leading sign (early, not a result), the measure (what counts), and the rule.

1. **Placements** (keepers of pages families already read name the guide). Leading sign: a kind reply from a keeper; `placement_watch.py` finds the guide on the page. Measure: referral visitors and tour-path steps from that page. SCALE a kind of keeper when one placement of that kind sends 2 or more visitors in 30 days. KEEP while 100 keeper emails bring at least one placement. CHANGE the ask (what the keeper needs), not the volume, when they do not. STOP a class after 14 sends with no reply from a person. Reads: weekly watch; 11 Jan 2027.
2. **Other partner emails.** Baseline: about one visitor per 50 to 100 sends; replies 0 to 18% by frame, about seven in ten for a question about one line of ours. Leading sign: a reply. Measure: tagged visitors and placements. KEEP a class with a reply in 14 sends and a route to families. STOP at 0 of 14. Up to 50 a weekday is a ceiling; a day's list is what has a purpose. Read: 11 Jan 2027.
3. **Facebook group posts.** Baseline: about 4 genuine visitors a link post in November; 2 in all from 6 to 13 Dec. The owner, 17 Dec 2026: email outreach and Facebook are "our two proven distribution channels", and both are to be continued, expanded and improved. So daily posting continues inside his limits (one a day, seven in seven days, one per group in seven days), and the reads choose where and how: a group whose three posts brought nobody gets a changed form or a different page before more of the same; a form that averages 2 or more visits a post over five posts is repeated in more groups. (Until 17 Dec this line held a rule that would have ended daily posting; its threshold was met.) READ 17 Dec 2026 (supervising session): by tag alone the three posts brought 2 visits (the worker's count, 15:42Z); counting every Facebook-referred visit to the posted guide in its first 48 hours they brought 4 (Lake Forest 1, Wilmette 0, Winnetka 3 before its admins took the post back to pending). A phone app often drops the tag, so the second count is the one this line uses from now on. DECISION, revised the same day on the owner's words: daily posting continues; the reads steer groups and forms.
4. **Search.** Baseline: 24 clicks in three months, 6 search visitors in 28 days, most pages at positions 20 to 50 on national questions, local questions near zero. Leading sign: impressions and position at each read (16, 23, 30 Dec, 4 Jan). Measure: search visitors, first of all to the tour-path pages. KEEP the lift of pages at positions 8 to 15 and the local pages. New guides: three a day at most (page limit, owner 29 Nov 2026) and only for a topic with evidence of demand; a page is not judged before 90 days. A second lift of the same page needs new evidence (a read, a query, a defect), not a date.
5. **Tour path.** Baseline: 4 form views, 4 assessment starts, 0 requests; the payment tool has been live since 13 Dec (first read 20 Dec). Leading signs: assessment starts, payment-tool finishes, checklist opens, form views per 100 qualified visitors. No change to the form or the assessment is argued from conversion numbers (owner, 16 Dec 2026, replacing the ten-view trigger of 14 Dec): the supervising session reviews at 25, 50 and 100 genuine tour-form views (ops/cloud.json metrics.conversion_reviews; 2 on record), and until a review only a defect or an inaccuracy is repaired. A tour request is its notification email or a POST answered 200 on /api/plan-visit, never counter files alone; steps are read as totals, never as one visitor's path.
6. **Things to hand out** (printables, tools, sheets). Judged by the placements and tagged visitors of what carries them, never by having been built.
7. **Research (the Strategy Lab).** Baseline, 14 Dec 15:09 to 23:54Z: 60 sprints, 59 offered beyond cadence; 40 recorded something built in 60 minutes in all, 20 were empty in 210 minutes; 38% of session time ended in nothing found. 17 Dec 2026 (the owner: no cooldown, waiting period or research limit that he did not authorize, and no artificial productivity targets): the lab and the opportunity look are always open and never rested, and nothing forces a sprint. History: on cadence (15 to 17 Dec) the treadmill went and so did the looking (12 minutes on 15 Dec; on 17 Dec the worker used 3.0 of the window's first 5.3 hours while every lane cooled and the look rested). Judged by what the finds become: the share of looks that lead to something shipped within 14 days, and the placements, visits and tour-path steps of what they shipped. Hours of looking are reported, never targeted and never capped; if empty looks pass a third of session time on two days, that is evidence to put before the owner, not a brake to add. Reads: 19 and 24 Dec.
8. **The workforce itself.** Baseline, 24 hours to 14 Dec 23:55Z: 38 sessions, 14.0 hours, median 15 minutes, 27 closed context-full, 8.93 deliverables a session hour, 3.36 million characters of helper output. The window (6 AM to 10 PM Chicago) is capacity. Judged by results per session hour and per character read, not by hours filled.

9. **Hospital discharge, through professional channels** (opened 15 Dec 2026 on the owner's words). Baseline: no first email has ever gone to the people who prepare a family for a discharge; seven of the nine best-ranked unsent guides are about that moment. First an investigation (ops/research/hospital-discharge-channels-2026-12-15.md): the routes, what each needs, what stops it. Leading sign: a route that passes every safeguard and a keeper's reply. Measure: tagged visitors to the discharge guides and tour-path steps from them. No patient information is ever asked for or stored; no hospital's endorsement is implied. KEEP, CHANGE or STOP is set by the investigation's own project and kill rule.

10. **Asking an organisation about its own line** ("is this line about you right?", "may we list this service?"). Baseline, 16 Dec 2026: 41 sent, 18 answered (44%), 13 of the answers with a correction or an addition; every other kind of email 3% to 7%. The pool was the 75 phone numbers the site prints; the owner's source rule of 15 Dec lets it grow with the public and nonprofit services of the towns we serve. Leading sign: an answer. Measure: corrections applied, a listing on the organisation's own page, tagged visitors and their tour-path steps. SCALE while at least three in ten of the desks asked answer. STOP adding a town when ten of its services have been asked and none answered. Never a listing the organisation did not confirm.

## Rules for reading

- A strategy is judged on its own unit and sample: a post run of 5, a class of 14 sends, a page at 90 days, 10 form views. Below the sample the verdict is "too early", and that is said.
- A lesson goes where the next session meets it: a verdict in the project, a method line in planner/improve, a line here when a rule changes.
- A read date is the latest moment to act on a number, not the earliest: meaningful new evidence is acted on the day it arrives (owner, 14 Dec 2026).
- Spare capacity goes first to families arriving through places that last (placements, search), then to handing out what already exists; something new is built last.
- An empty queue or a research cadence is not evidence that nothing is worth doing (owner, 15 Dec 2026). The look for new opportunities is always open (owner, 17 Dec 2026); it is judged by what its finds become, never by its minutes.
- These lines are the evidence and the criteria by which a strategy is judged (owner, 14 Dec 2026). They are not governing rules: only the owner makes, changes or removes those (ops/GOVERNANCE.md, 17 Dec 2026). A lesson is written here as evidence, never as a prohibition.
- This page changes only with a dated line and the number behind it.

**SERIES BREAK, 16 Dec 2026.** Until 15 Dec the rows above counted distinct visitors, told apart with single request details. From 16 Dec they count VISITS read from the host's totals (the privacy page says the site counts actions, not people; rule VISITORS' PRIVACY). A reader who loads twice counts twice, so a week from 16 Dec on is compared with later weeks, and with earlier ones only as a rough guide.
