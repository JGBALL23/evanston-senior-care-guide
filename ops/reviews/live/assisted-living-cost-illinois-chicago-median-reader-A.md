# assisted-living-cost-illinois: Chicago-area median (commit fbb60fa), reader A

Branch claude/chicago-metro-al-median-20261215, cloned to /tmp/reader-cost. The branch differs from origin/main only by fbb60fa. Checked 15 Dec 2026.

The quotecheck output: 0 quotations; 5 short terms, 1 not found; 11 cited pages, 0 unreadable. The one NOT FOUND short term, "Evanston area", is in "What this means in Evanston". This commit did not change it, so it is outside this check. The visible text of www.carescout.com/cost-of-care does not show the Chicago figure, which the page loads from its data call. I made that call myself: POST https://www.carescout.com/cost-of-care/api/cost-of-care {"path":"/state/IL/msas/"}.

## Claims table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "Half of Illinois communities charge more than $6,219 a month" | Illinois, assisted living, statewide median | CareScout tool data call, "Illinois - State", year 2025, monthly_costs.assisted_living 6219 (also the cited 2025 survey PDF) | same |
| 2 | "CareScout publishes no separate median for Evanston itself." | Evanston, survey median | Tool data call for IL lists 9 regions only: Bloomington, Champaign Area, Chicago Area (Chicago-Naperville-Elgin), Decatur, Kankakee, Peoria, Rockford, Springfield, IL Nonmetropolitan Area. None is Evanston | same (holds today) |
| 3 | "The same survey also publishes medians by metropolitan area." | 2025 Cost of Care Survey | Tool page FAQ "How many regions are included in the survey? What are Metropolitan Statistical Areas (MSAs)?": "publishes costs in 434 regions based on the 387 U.S. Metropolitan Statistical Areas (MSAs)"; the page's intro says the tool helps "explore median long-term care costs" | same |
| 4 | "$7,350 a month for assisted living in 2025 (read on 15 December 2026)" for "the Chicago, Naperville and Elgin area" | Chicago MSA, assisted living, 2025, private-pay median | Data call: "Chicago Area", area "Chicago-Naperville-Elgin", year 2025, monthly_costs.assisted_living 7350; source line "Cost of Care Survey, July through November 2025" | same |
| 5 | "which includes Evanston" | Evanston is inside that MSA | Not stated by CareScout. Census/OMB 2023 delineation file (list1_2023.xlsx): Cook County, Illinois is in CBSA 16980 "Chicago-Naperville-Elgin, IL-IN", Metropolitan Statistical Area, Central. Evanston is in Cook County | true, but no source for it is cited on the page (see Recommended additions) |
| 6 | "against the Illinois median of $6,219" | Illinois statewide, 2025 | Same data call, "Illinois - State" | same |
| 7 | "That is still a median across the whole metropolitan area, not an Evanston price." | Caveat on the MSA figure | Tool page: "The cost for any particular provider may differ significantly from the median cost of care for similar providers in your location." | same |
| 8 | Footnote: "...and the Chicago-area median from CareScout's online cost tool, read on 15 December 2026" plus a new source link, https://www.carescout.com/cost-of-care | Date of reading | The link returns HTTP 200 today. The data call returns the same figure today | same |

The page's other links were checked against main. Every internal path exists in origin/main _dist; /?pay=, /?ref= and /?tour= are query strings on the home page. The changed text adds no deadline, eligibility rule, payer rule or quotation. The advice a family would act on, "use the median as a yardstick, not as your price", is right for the reader the guide addresses.

## Required corrections

None.

## Recommended additions

- Sentence 5 ("which includes Evanston"): cite an official source for the geography, for example the Census Bureau's 2023 metropolitan delineation file (https://www2.census.gov/programs-surveys/metro-micro/geographies/reference-files/2023/delineation-files/list1_2023.xlsx). Its row reads: Cook County, Illinois — CBSA 16980 "Chicago-Naperville-Elgin, IL-IN", Metropolitan Statistical Area, Central county. That covers all of Cook County, federal (OMB) delineation, 2023. The claim is correct, so this is not a defect.
- Optional: "CareScout publishes no separate median for Evanston itself" could read "the survey publishes...". The same page says a CareScout-run website shows an "Evanston area" average. The sentence holds as written because it says "median", but naming the survey avoids the apparent tension.

Quotations checked: 0. Claims scope-checked: 8. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready

## Reader check 2026-12-15

- "A median is the middle of a range. Half of Illinois communities charge more than $6,219 a month and half charge less. It is a statewide figure, not an Evanston figure." — Source: CareScout cost tool data call "Illinois - State", 2025, assisted_living 6219 a month. Same scope.
- "CareScout publishes no separate median for Evanston itself." — Source: the same data call's Illinois region list (9 regions, none Evanston). Same scope. Optional wording under Recommended additions.
- "Treat the statewide median as the number that tells you whether a quote is roughly normal, not as the number you will pay." — Source: the tool page intro, "The cost for any particular provider may differ significantly from the median cost of care for similar providers in your location." Same scope.
- "The same survey also publishes medians by metropolitan area." — Source: tool FAQ "How many regions are included in the survey? What are Metropolitan Statistical Areas (MSAs)?": "publishes costs in 434 regions based on the 387 U.S. Metropolitan Statistical Areas (MSAs)". Same scope.
- "For the Chicago, Naperville and Elgin area, which includes Evanston, its online cost tool showed $7,350 a month for assisted living in 2025 (read on 15 December 2026), against the Illinois median of $6,219." — Source: data call "Chicago Area" / "Chicago-Naperville-Elgin", 2025, assisted_living 7350; Illinois 6219. Census 2023 delineation: Cook County is in CBSA 16980, Chicago-Naperville-Elgin, IL-IN. Same scope. Citing the Census file is a recommended addition.
- "That is still a median across the whole metropolitan area, not an Evanston price." — Source: the same data call (an MSA-level row) and the tool caveat quoted above. Same scope.
- Footnote: "...except Trulee Evanston's advertised prices, read on 12 November 2026, and the Chicago-area median from CareScout's online cost tool, read on 15 December 2026." Source link https://www.carescout.com/cost-of-care returns HTTP 200, and the figure matches today. Same scope.
Corrections verified
Reader: agent in cse_014eaiScQ8CXghycCydvKkh2
