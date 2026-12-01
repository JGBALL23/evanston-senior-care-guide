# S17: Google's people-first questions on the Evanston pages

Worked 1 Dec 2026 by the ESCG worker (cse_014eaiScovS4XD9jwFboYvDL). Verdict: **act** (task ACQ-331 added; it starts at 06:00Z because the day's live-page limit is used).

## Source
- Google Search Central, "Creating helpful, reliable, people-first content" (developers.google.com/search/docs/fundamentals/creating-helpful-content, read 1 Dec 2026): content and quality questions (original information, complete description, a heading that summarizes); expertise questions (clear sourcing and background about the author or site; written or reviewed by someone who knows the topic); Who, How and Why (is it self-evident who wrote it; bylines where expected; is the use of automation self-evident and explained; made primarily to help people).

## The idea
Pages that rank for advice about health and money show plainly who wrote them, how they were made and checked, and give a complete, original answer. The questions are a self-check, not a recipe.

## Us today (main 71be59e, 1 Dec 2026)
| Question | /assisted-living-evanston/ | nursing-homes-evanston | independent-living-evanston |
|---|---|---|---|
| Original, complete, local | yes: Evanston license checks, local offices, costs with source | yes | yes (HACC building status, waitlist route) |
| Clear sourcing | sources listed; **no link to /sourcing/**, **no publishingPrinciples** in structured data | link to /sourcing/ and publishingPrinciples (ACQ-190, PR #94) | same |
| Last reviewed date shown | no | yes | yes |
| Who wrote it (visible byline) | employment disclosure only | no visible byline | no visible byline |
| How it was made (AI use explained) | not on the page | /sourcing/ explains the checks; no AI line | same |
The who-and-how line on every page is map item T1 (it names Joseph and says how the guides are made): his decision, not repeated here. The who-to-call page (#106) is not live yet.

## The gap
The most visited local page is the one Evanston page without the sourcing link and structured data that every guide got from ACQ-190. That part needs no decision. A "Last reviewed" date is left out until a real review date exists.

## One test (added: ACQ-331)
Review pull request against main that adds only the /sourcing/ link line and publishingPrinciples to /assisted-living-evanston/. Metric: impressions and position for queries naming Evanston on that page across the next two Search Console reads (5 impressions at position 78.2 on 25 Nov). Kill: none needed (true information); if no movement after two reads, the page's next rung is decided by the ladder (P1).

## Needs Joseph
T1 (byline and AI line), already pending.

## Not applied, and why
A byline or AI-use sentence (T1, his); a review date not backed by a real review; any change to the page's title, description, tour link or disclosure (the page's elements changed within 28 days, and how Westminster Place appears is not the worker's to change).
