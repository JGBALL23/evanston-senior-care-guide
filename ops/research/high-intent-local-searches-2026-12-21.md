# High-intent local searches and the pages that wait for them (21 Dec 2026, investigation area high-intent-searches)

Session cse_014eaiSbVQupSyD6sctZbqvw. Sources read today: (1) the Search Console rows carried by this run's start (read 16 Dec, period 16 Nov to 13 Dec 2026); (2) the live page https://evanstonseniorcareguide.com/assisted-living-evanston/ (curl, 200, title, headings); (3) a web search for "memory care evanston il" and (4) for "assisted living cost evanston il" (one index, not Google); (5) the open pull requests #418, #432 to #439, #452 (titles and state by gh api).

## FACT
- 16 queries name a care type and Evanston (assisted living, memory care, dementia, Alzheimer's, cost). Together: 151 impressions in four weeks, 0 clicks, impression-weighted position 71.8. Memory, dementia and Alzheimer's care: 8 queries, 80 impressions, positions 68 to 90. Assisted living (incl. cost): 8 queries, 71 impressions, position 67.4; "assisted living cost evanston il" alone 28 at 73.6.
- At positions near 70 an impression is counted only when a searcher reaches page seven or so, so 151 is a floor, not the number of such searches. UNKNOWN: the true monthly count.
- All of these land on /assisted-living-evanston/, a general page; it has a memory-care section but there is no live page for memory care in Evanston, for its cost, or for the communities side by side.
- Page one (search 3 and 4) is held by lead-generation directories (A Place for Mom, Seniorly, Caring.com, seniorliving.org, SeniorHousingNet, MemoryCareFind, AssistedLivingMagazine), a home-care franchise page, and one City of Evanston resource page. They disagree with each other on counts (3 to 86 communities) and prices ($3,930 to $5,917 a month for assisted living). None is an independent page built from the state's and CMS's own records.
- The pages built for exactly these searches exist and are verified: #433 memory care in Evanston (the state's record), #437 what each community publishes about price, #432 the four licensed establishments side by side, #434 nursing homes with CMS's record, #418. All wait on the owner's line D (his words of 19 Dec), and the page of all communities (ACQ-1435) waits on his answers.

## HYPOTHESIS
- These are the searches of a family choosing now (the constraint's own wording), and they are the only measured searches where the guide has an answer the first page lacks: a record-based, non-selling page. Each week line D waits is a week these pages cannot start to age or rank.
- Reaching page one from position 70 is not quick; directories hold strong links. The pages are a necessary step, not a sufficient one.

## Card for the owner (to add to line D; not applied by the worker)
Line D in numbers: 16 local decision searches, 151 impressions in four weeks (a floor), 0 clicks, position about 72; 80 of them are memory or dementia care, for which no live page exists and #433 is ready. Recommendation: a yes to #433 and #437 first (they answer the two largest groups of searches: memory care, and cost), the rest of line D when you have time. Cost to you: reading two one-screen notes in ops/reviews/owner/.
