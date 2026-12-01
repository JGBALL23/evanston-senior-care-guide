# L14. How the Alzheimer's Association Illinois Chapter shows caregivers its support groups (1 Dec 2026)

## Source
Read 1 Dec 2026: alz.org/illinois (chapter home); alz.org/help-support/resources/helpline (24/7 Helpline page, text checked with curl); communityresourcefinder.org (home and the listing "Caregiver Support Group at Evanston Public Library"); a web search for the chapter's Evanston caregiver groups (results: Community Resource Finder listings hosted by the Evanston Public Library, a senior living community in Evanston and other hosts); City of Evanston "Dementia Friendly Evanston Resources" page. Main at the time of reading: our four memory care guides.

## The idea (what they do)
- First thing a caregiver sees on the chapter page: a donation pop-up and the helpline number in the header; the body leads with fundraising and events. Individual groups are not listed there; "Find Local Resources" hands off to the Community Resource Finder.
- The Community Resource Finder (run by the Alzheimer's Association and AARP) asks for one thing: a category and a city or zip. Each listing gives host, address, schedule ("meets on the 3rd Tuesday of every month"), "Event Fee: Free", "Registration Preferred (Not Required)" and the 24/7 Helpline. No last-updated date; no route for the public to suggest a resource (only provider registration).
- The Helpline page is the clearest single next step: "The Alzheimer's Association 24/7 Helpline ( 800.272.3900 ) is a free service offering support for people living with dementia, caregivers, families and the public." It says the agents "can also help you register for free in-person and virtual Caregiver Support Groups and Education Programs."
- The City's Dementia Friendly Evanston page still says "Caregiver support groups: All held virtually until further notice" while the finder lists in-person Evanston groups: the official local pages disagree, so one phone number is the safer pointer than a schedule.

## Us today
Of the four memory care guides on main, dementia-evaluation-parent-illinois mentions support groups through the Area Agency on Aging; illinois-memory-care-assisted-living, pay-for-memory-care-illinois and medicare-guide-model-dementia-care name neither the Helpline nor a way to find a caregiver support group. The Helpline number appears only on the Evanston hub, the respite and who-to-call pages.

## The gap
A family reading our memory care guides at 10 pm has no free, always-open person to call and no route to a local caregiver group. That is the step the chapter itself puts first, and it costs nothing to point to.

## One test (carry-over prepared)
A small review pull request against main adding one sourced "Free help today" line to illinois-memory-care-assisted-living and pay-for-memory-care-illinois, quoting the Helpline page exactly and citing it (proposal: ops/proposals/L14-memory-care-helpline-line.md; task queued, key frontier-L14-memory-care-helpline-line). Measure: clicks on the tel link and time on page are not tracked; the measure is tour-form views from those two guides before and after (cloud.json per page).

## Who could send us a family
The chapter has no public suggestion route and its listings are for programs, not guides; a "Community Partner" page exists but is a partnership program (Joseph's time). Not a referrer route today.

## Needs Joseph
Nothing.

## Not applied, and why
Naming specific Evanston groups or schedules: the official pages disagree on format and dates, so a schedule on our page would go stale; the Helpline routes to whatever is current. One listed host is the community where Joseph works: our pages never change how it is presented, so it is not named.

Verdict: act (one live-page line, queued).
