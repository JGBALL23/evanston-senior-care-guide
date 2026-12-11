# Assumption tested: "Families start on Google"

Strategy Lab, lens assumptions, 11 December 2026 (session cse_014eaiSapv9DvM8GzKCYaWRa). Assumption 2 in ops/GROWTH-LOOP.md. Decision: CHANGE.

## Why this one

Most of the site's search work (PJ01 Medicare page, PJ06 Evanston local pages, the planner's search and demand lanes) is judged by Google position and clicks. If families no longer meet Google's ten links first, that yardstick misses the path, and the work that gets a page named in an answer is different from the work that gets it to position 1. Assumption 7 (offices pass the guide on unprompted) was looked at first and dropped as this sprint's subject: PJ14 already read nine office pages on 10 December (none names the guide); today's re-read of the positive repliers' pages agrees (below) and adds nothing new.

## What would show it false

Current, sampled evidence that a large share of families meet an AI answer, not a list of results, at the start; and that for local questions the answers name sources other than the pages that rank.

## What was read (all 11 December 2026)

1. Argentum, "New Argentum Research Finds AI Is Reshaping How Families Search for Senior Living", published 3 December 2026 (about 44,000 answers from six AI tools; a survey of 1,000 adults who researched senior living in the prior two years; 250 question-style Google searches). Its figures: AI answers on 98.8 percent of the 250 question searches; third-party directories about 66 percent of the sources AI used, operators' own websites about 13 percent; of families who used an assistant, 49 percent later added a community it named to their shortlist and 34 percent contacted or toured one it named; AI used a community's own site 17 points more often when that site ranked first for the community's name. The report says these are associations, not cause.
2. Search Influence, senior living search behavior research, 23 October 2026 (300 families searching now or in the last 12 months; a marketing agency's survey, method not described): 43 percent start with a search engine or an AI tool before contacting any community; Google is the most common entry point; 69 percent trust a site more when an AI answer cites it; 65 percent click through to a cited source most of the time; 57 percent seriously consider only two or three communities.
3. Five local questions put to an AI search tool (the worker's own web search, which answers with cited sources; a proxy, not Google's or ChatGPT's own answer):
   - "how much does assisted living cost in Evanston IL": sources seniorliving.org, caring.com, seniorly.com, aplaceformom.com and a copy of it, a directory clone. Ours: not cited.
   - "who do I call for help with an aging parent in Evanston Illinois": the Evanston Public Library community organizations directory (4 category pages), caring.com, home-care franchises, the City of Evanston's Dementia Friendly Evanston resources page, the Illinois Department on Aging caregiver page. Ours: not cited, although /guides/evanston-who-to-call/ answers exactly this in its first lines (read today on main: "Short answer" with the City's Senior Services number and the Senior HelpLine).
   - "respite care Evanston IL short stay": seniorhousingnet.com, care.com, the library directory (4 pages), caring.com, franchises. Ours: not cited (our respite guide stands at 13.8 in Search Console, read 9 Dec).
   - "memory care options Evanston Illinois how to choose": aplaceformom.com (6 pages and mirrors), caring.com, seniorly.com, alzheimers.net, seniorhousingnet.com, a directory clone. Ours: not cited.
   - "Illinois assisted living rate increase notice how much notice required": ilga.gov and its mirrors, justia, cornell. Ours: not cited (our rate-increase guide stands at 2.5 for the few searches that show it).
   - Also "Evanston Senior Care Guide" and "evanstonseniorcareguide.com": no page of the site is returned for its own name.
   Count: the guide cited in 0 of 5 local answers and 0 of 2 name searches. The library directory, removed since 1 December (curl today: 404), is still cited in 3 of the 5 answers; the City's dementia resources page in 2 of 5.
4. Pages of the offices that answered "we will keep it, share it or update our page" (curl and a web fetch today): State Rep. Olickal's seniors page still carries "Additional contacts adapted from the Evanston Senior Care Guide, an independently developed resource." (2 mentions); the 49th Ward seniors page (the office wrote on 8 Dec that it updated resources) shows none of the sheet's numbers and no mention; the 40th Ward seniors page, the City's 4th Ward page and its dementia resources page: no mention. One placement among six positive replies, as before.

## Decision

CHANGE the assumption. New wording: "Families start with a search page whose top is an AI answer. The answer names directories and official or library resource pages far more often than the pages that rank; a family reads it, shortlists two or three communities, and often clicks the cited source." Google position remains a measure, but not the one that decides whether a family meets the guide.

## What changes in the work from 12 December

1. MEASURE THE ANSWER, NOT ONLY THE RANK. PJ13's read on 18 December adds the five questions above, asked the same way, and records for each: cited or not, and which sources. Baseline today: 0 of 5, 0 of 2 for the name. The same panel is read again on 25 December and then weekly with the Search Console read. A local guide that is cited counts for more than one that moves from 40 to 25.
2. A LISTING ON A RESOURCE PAGE IS WORTH TWICE. Answer engines cite official and library resource pages for local "who do I call" questions, even after such a page is gone. A line on a City, library, township or elected office's resource page therefore reaches the office's own visitors and the answers that quote it. Rank listing work (PJ14's follow-ups, PJ08's sheet, the verify-and-list frame) above offers that only bring a click, and among offices first those whose pages already appear in local answers (today: the City of Evanston's Dementia Friendly Evanston resources page). Ask in the forms that are answered (a question about the office's own line, the sheet given first), and always with a tagged link, since the one live citation links with noreferrer and its visits cannot be counted.
3. THE SITE'S OWN NAME. No page is returned for "Evanston Senior Care Guide". Argentum found AI uses a site's own pages more when it ranks first for its name. Bing indexing (PJ13, submitted 11 Dec 00:49 UTC) is the first fix; the 18 December read checks the name search too. If the name still returns nothing on 25 December, that is a finding for the local-seo lens (structured data naming the site, the organization's own page), not for more guides.
4. NOT CHANGED: the guides' "short answer first" form already suits being quoted (checked on the who-to-call guide today); no page edit follows from this sprint.

## Stop rule and read dates

Read 18 and 25 December 2026 (with PJ13). If by 15 January 2027 the guide is cited in none of the five answers after Bing shows its pages, the answer-engine path is judged slow, like Google: keep the panel monthly and put no further work into it.

## Which of the four numbers

Genuine visitors who could tour (by the cited-source route), then tour-form views. Today (cloud.json scoreboard, 22 Nov to 10 Dec): 0 tour requests, 3 genuine tour-form views, 4 assessment starts, about 58 genuine visitors, 3 to 4 of them from search.
