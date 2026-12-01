# F21: families' own words against our headlines (voice-of-customer mining)

Worked 1 Dec 2026 by the ESCG worker (cse_014eaiSeyeNiaEMHii2iQcoS). Verdict: **watch**.

## Source
Read 1 Dec 2026:
- Copyhackers, "Questions to Ask Yourself Before Review Mining to Find the Voice of Customer" (copyhackers.com/?p=9003).
- Copyhackers, "Unleashing the Power of Review Mining" (copyhackers.com/how-to-do-rapid-fire-review-mining/, and the same post at ?p=27331).
- Web results for public family questions about choosing assisted living in Evanston and Illinois (two searches): only directory and listing pages came back, no family discussion was readable from here.

## The idea
Don't write the headline from your own head. Collect the exact words prospects use about their problem (their problems, what they tried, what moves them, what they fear) from places they write publicly, keep them nearly verbatim in a table, and lift the most striking phrase into the headline and the first lines. Look beyond your own reviews to the whole category.

## Us today
- Our richest record of families' own words is the Search Console query list: cloud.json scoreboard.search_console_queries (Make read of 25 Nov 2026, period 26 Oct to 22 Nov; 1,242 impressions, 2 clicks).
- Checked 1 Dec 2026 on main (a376f81), title, description and h1 of the home page, /assisted-living-evanston/ and 13 guides that have impressions. The pages with the most impressions already speak in the query's words: the Medicare guide's title is "Does Medicare Pay for Assisted Living or Nursing Home Care?" and its description opens "Medicare pays $0 toward assisted living" (the cost-worded queries); the VA nursing-home title names "Does the VA Pay for Nursing Home Care?" (ACQ-284, 29 Nov); the home-health, equipment, meals, QMB, advance-directive and power-of-attorney pages carry their queries' words in the title or h1.
- Earlier search explorations (fallback log, 29 Nov to 1 Dec: search-va-nursing-home-query-title, search-preadmission-screening-uai-query, search-home-delivered-meals-eligibility-query, search-medicare-assisted-living-page-ctr) already applied this idea query by query.

## The gap
Small. One query's word is not in its page's title: "elderly abuse hotline illinois" (4 impressions, position 38.8) against "What to Do About Suspected Elder Abuse or Neglect at Home in Illinois"; the page does give the APS hotline number in its first answer. Not worth a live-page change: 4 impressions in 28 days, and a family in that moment is not choosing care, so it fails gate (2).
The real gap is that the site has no family words except search queries: no review, reply or question has come in (scoreboard totals: 0 organization replies), and public family discussion could not be read from this environment. The position problem (average 32.8) limits clicks more than wording does.

## One test
Already running, not new: the title and description changes made from query words (Medicare $0 description, PR #96; VA nursing-home title, ACQ-284) are measured in Make's weekly reads against the 25 Nov baseline (PJ01 and ACQ-012). Metric: clicks and click-through for those pages at positions under 20. Kill: PJ01's own kill rule (two iterations, six weeks each, no gain).

## Needs Joseph
Nothing.

## Not applied, and why
Copying text or names from families' posts, or linking to them (public repository; privacy rules). Fear or urgency wording in headlines (study rule: families are never pushed).

## Reopens when
A Make Search Console read shows a query of 10 or more impressions whose words no live title or h1 carries; or the first family words arrive through a reply, the tour form's free text (counted only, never copied) or an organization.
