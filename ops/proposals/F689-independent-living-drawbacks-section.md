# F689 proposal: "The drawbacks, stated plainly" on the independent living guide

Source: ops/strategy/F689-big-five-buyer-pages.md (Marcus Sheridan's Big 5, problems topic; ESCG worker, 4 Dec 2026).
Type: task proposal (live-page improvement), for the operator to queue through the gate. Status: proposed. Nothing was built, pushed or sent.
Page: https://evanstonseniorcareguide.com/guides/independent-living-evanston/ (main; read live 4 Dec 2026).
When: in the next pull request on this page after PR #175 (ACQ-583) merges, in the same PR as ACQ-517, under the live-page limits. Never stacked on an open PR on this page.

## Why
Autocomplete on 4 Dec 2026 completes "problems with independent living" to "disadvantages of independent living" and "pros and cons of independent living". The page already states every drawback, with sources, but spread over five sections and never under those words. Sheridan's problems topic means gathering them in one plainly titled place, including who the option does not fit. No new claim is added. Each bullet repeats a sentence the live page, or the live life plan guide, already carries and cites.

## Section text (place after "Who it tends to suit")

### The drawbacks, stated plainly

- **It is not care.** If your parent needs help getting dressed, medications handed to them or a nurse within reach, independent living is the wrong setting. A need that grows later can mean a second move.
- **There is no state inspection record to look up.** Illinois licenses assisted living and nursing facilities. This guide found no state care license for independent living, so the usual check of a care community does not apply. Ask the community what it is licensed as, and for which parts of the campus.
- **No published Illinois figure to compare against.** The survey this site uses reports no Illinois median for independent living. Comparing means getting each community's written fee schedule.
- **The monthly fee can rise, and some things are billed on top.** Ask how the fee moved in each of the last five years, and what costs extra: a second meal, a guest room, parking, transport beyond a set radius.
- **Medicare pays none of it.** Independent living is housing, not health care.
- **An entrance fee may not all come back, or not quickly.** Where a contract has an entrance fee, the refund depends on the contract, may wait until the apartment is resold, and can be reduced or lost if the community is sold or goes bankrupt. See [Life Plan contracts and entrance fees in Illinois](/guides/illinois-life-plan-contracts/).

None of these is a reason not to choose it. They are what to have answered in writing before you do.

## Claims checked (live pages, read 4 Dec 2026)
- independent-living-evanston: "independent living is the wrong setting" (help getting dressed, medications, a nurse within reach); "Independent living does not appear on that licence list ... no state care-licence category"; "the usual way of checking a care community does not apply"; "It reports no Illinois median for independent living"; "How the monthly fee moved in each of the last five years"; billed on top: "a second meal, a guest room, parking, transport beyond a set radius"; "Medicare pays none of this ... independent living is housing". The page's existing sources (IDPH Division of Assisted Living, CareScout, Medicare.gov) carry these. No new source is needed.
- illinois-life-plan-contracts: refund "depends entirely on the contract"; "whether payment waits for the apartment to be resold"; the notice's warning that the refund "may be modified or nullified pending market conditions, any future sale of this organization, or in the event of bankruptcy".
- "A second move" is the plain consequence of the page's own "wrong setting" sentence and its "what happens if care needs change" passage. The reviewer should confirm it reads as such and not as a new claim.
- No community named, no price, no ranking, no urgency. The tour form, consent text and description of Westminster Place are untouched.

## Build notes for the worker
- One h2 plus a list in the existing guide structure (build-guides.py on main). Do not add a section-id jump link from the short answer: check-guides.js allows a section id on no other guide (F35).
- Leave the title unchanged. Add "drawbacks" to the meta description only if it stays under the description length check.
- Review and verify cycle as for any live change. Every suite passes before the PR is marked ready.

## Measure
Search Console impressions and clicks for queries on this page containing "disadvantages", "pros and cons", "drawbacks" or "independent living". Also onward clicks from the page to the assessment or the tour section (cloud.json). Read at the next two Search Console reads after merge. Kill: no such impressions after two reads, about 60 days.

## Not in this proposal
The 55-and-older comparison page (a DEMAND.md Open line for the operator, worded in the note), community lists, reviews and prices.
