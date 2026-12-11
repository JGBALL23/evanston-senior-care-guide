# Experiments

The register the growth loop asks for (ops/GROWTH-LOOP.md, "Experiments"). Started on 10 Dec 2026 by the first run of the experiments lens (ESCG worker, session cse_014eaiSd7cJYrryEnfBb3PGK), from planner/projects PJ01-PJ12, ops/state.json experiments and outreach.replies_by_version, and planner.outcomes, all read that day. Figures are copied from those records; nothing here is new measurement.

Rules (changed 11 Dec 2026, ops/GROWTH-LOOP.md "Many strategies at once"): no cap on running tests, only that each can be read on its own number or tag; one change each; a number, its baseline, a read date (within 14 days, 28 for search) and a stop rule; never started if it cannot be read. A fix of a clear fault is not an experiment: it ships. Each lens run reads the rows whose read date has come, writes the result and the lesson, and keeps, changes or stops the experiment.

## Running (10)

| ID | Change | Number | Baseline | Read on | Stop rule | Where recorded |
|---|---|---|---|---|---|---|
| X01 | Partner follow-ups written as one question about one live line that touches the recipient's work (em-1211f01-f07), instead of an offer of a page | Replies from a person per email | Offer texts: 6 of 105 (state.json replies_by_version, 10 Dec) | 18 Dec 2026 | 0 or 1 reply in the first 7; fewer than 3 in the first 17 | PJ12 |
| X02 | Credibility line under the signature of every first contact to a business, healthcare or community organisation (owner's instruction of 9 Dec) | Replies from a person per first contact, by version A-D | Versions A-D before 10 Dec: A 1 of 15 (a no), B 0 of 17, C 0 of 16, D 0 of 16 | 11 Dec 2026 (first look), then per round | Read per version; do not compare a version across 10 Dec without saying so | state.json outreach.replies_by_version |
| X03 | Named next step ("Which care fits? 6 questions", ref tag g-*) straight under the short answer on seven high-impression guides (PR #155, merged 3 Dec) | landed?s=g-* and assessment starts with s=g-* | 0 before | 31 Dec 2026 (28 days) | No g-* assessment start in 28 days: the line stays (it is a fix, not a test) but no more guides get it on this evidence | ops/research/path-to-tour-2026-12-03.md |
| X04 | Medicare guide iteration 1: $0 answer, what Medicare still pays in assisted living, four questions (PR #96, merged 28 Nov) | Search Console position and clicks for the page and its main queries | 16-29 Nov: about 88 impressions a day; 30 Nov-6 Dec: about 34 a day at about position 47.8 | First Make read covering to about 13 Dec (about 16 Dec) | Two iterations live 6 weeks each with no position gain | PJ01 |
| X05 | Memory care section on /assisted-living-evanston/ (PR #97, merged 29 Nov) | Search Console impressions for Evanston memory-care or dementia queries | /assisted-living-evanston/ 10 impressions, position 51.0 (9 Dec read, unchanged from 2 Dec) | First Make read whose period ends on or after 13 Dec (about 16 Dec) | Eight weeks live with fewer than 20 impressions a week and no outside listing | PJ06 |
| X06 | Independent living guide title, H1 and description in the searched wording (PR #224, merged 7 Dec) | Search Console impressions for the local query | 2-29 Nov: 1 impression, position 5.0 | 4 Jan 2027 | Impressions not risen: old title and its check come back | state.json experiments T1 |
| X07 | "Remind me in January" calendar file and Google Calendar link beside the tour checklist | Genuine .ics requests and ?ref=cal-jan landings | 0 genuine (requests so far were data-centre and centroid addresses) | Daily Netlify read; decision by 28 Feb 2027 | Fewer than 5 reminder clicks and sign-ups, or no return visit with the tag | PJ10 |
| X08 | Listing proposal to aging-in-place villages on Evanston's south border (em-1129a, sent 7 Dec) | Listing live, em-1129a visitors, reply | None | 14 Dec 2026; kill clock to 28 Dec | No reply, listing or tagged visitor 21 days after the send | PJ07 |
| X09 | Who-to-call sheet offered to referrers (em-1209g*, em-1209n, em-1210p*, fz-4532*) | Replies, placements, genuine tagged sheet opens | Planner offers to move managers: 4 offers, 1 repeat opener, 0 replies | 12 Dec 2026 (+48-72 h of the 9-10 Dec sends) | By 31 Dec: 20 offers, no reply, placement or tagged visitor | PJ08 |
| X10 | One follow-up to nine offices that keep a residents' resource page, asked as a question about the office's own page or service with one tagged link (em-1214q01 to em-1216q09, sends 14-16 Dec) | Replies from a person per follow-up; placements on the nine pages; em-121?q visits | Same nine threads: 3 replies of 9 first emails (all 'thanks'), 0 placements at the 10 Dec reading | 24 Dec 2026 | 0 replies and no placement: stop office follow-ups in this form; 2+ answers or 1 placement: own-page question as first contact for the remaining resource-page offices | PJ14 |

Not counted as running because they cannot be read yet: PJ09 (calculator as a post hook) and PJ11 (form B posts) wait for posts that have not shipped (fb-hp-1204, fb-edg-1205b, fb-lf-1207b ready, no shipped time). PJ02 (two press tips) and PJ04 (2027 retroactive Medicaid) are watched by their projects with their own clocks.

## Finished

| ID | Change | Result | Lesson |
|---|---|---|---|
| E1 | Facebook link post, template B (costs to the cost guide with checklist and tour link), Wilmette group, 18 Nov | Drew nothing and was later gone from the group (state.json E2b baseline) | Link posts in town groups: 30 of 57 genuine visitors of 22 Nov-10 Dec came from them, all 23 Nov-1 Dec, none recorded as starting the assessment or seeing the tour form; four of seventeen were declined or removed (GROWTH-LOOP.md, 10 Dec) |
| E2 | Question post without a link, Lake Forest group, 6 Dec | 4 likes and 3 answers from members within 48 h (all 17 link posts before it: 0 and 0); five tips went onto the tour checklist on 7 Dec | A question members can answer draws answers where a link draws nothing, at least in one group |
| E2b | Same form, Wilmette group, 7 Dec | 0 reactions, 0 comments at +48 h | |
| E2c | Same form, Winnetka group, 8 Dec | 0 reactions, 0 comments at +48 h | Two venues with nothing: the Lake Forest result was the venue, not the form. Daily question posts in town groups stopped under the rule of 5 Dec; one lead scan a day stays |
| R1 | Email frames compared (state.json replies_by_version, 10 Dec) | Verify-our-line emails 11 of 35; verify frame for a new listing 3 of 6 (1 yes, 2 no: services for their own town only); own text offering a page or printable 6 of 105; linked versions A-C 1 of 48, no-link D 0 of 16 | Asking one answerable question about the recipient's own service is answered about one time in three; offering a page about one in seventy. X01 tests the question frame on follow-ups |

## Waiting ideas

Start one whenever it can be read on its own number or tag (the cap of six was removed on 11 Dec 2026). While a test waits for its read date, prepare its next version.

- Question frame on first contacts, not only follow-ups: start after X01 is read on 18 Dec, if it holds.
- Older adults weighing a move for themselves (lifelong-learning programs, emeriti and retiree groups near Evanston): no contact yet; pages that fit are independent-living-evanston, illinois-life-plan-contracts and the tour checklist (GROWTH-LOOP.md idea, 10 Dec). Belongs to the channels lens first.
- Bing and DuckDuckGo presence (a 3 Dec finding said the site did not show there): a local-seo lens question, not yet an experiment.
