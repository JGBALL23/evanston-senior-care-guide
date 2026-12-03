# F279 How people read on the web: the F-pattern

Read 3 Dec 2026: Kara Pernice, "F-Shaped Pattern of Reading on the Web: Misunderstood, But Still Relevant (Even on Mobile)", Nielsen Norman Group, 12 Nov 2017, last reviewed 19 Aug 2026 (nngroup.com, whole article); Jakob Nielsen, "How Users Read on the Web", Nielsen Norman Group, 30 Sep 1997 (whole article).

## What it says
Readers who are not strongly motivated scan: across the top, a shorter line lower down, then down the left edge, so the first lines and the first words of each line get the attention. It is "the default pattern when there are no strong cues". The writer's counter: put the most important points in the first two paragraphs, "Start headings and subheadings with the words carrying most information", bold key terms, descriptive links, lists, cut filler. Nielsen 1997: 79 percent of test users scanned; "meaningful sub-headings", not clever ones; concise plus scannable plus objective text measured 124 percent better.

## For a family
An adult child arriving from "does medicare cover assisted living" reads the short answer and then the first words of the headings. A heading that says "The distinction that decides everything" tells them nothing until they read the paragraph under it.

## What our page did (main 8bf3790, read 3 Dec)
does-medicare-pay-for-senior-care already front-loads its answer ("Medicare pays $0 toward assisted living" is the first line of the short answer, changed 28 Nov for PJ01). Three headings from the first version (23 Oct) were clever, not meaningful: "The distinction that decides everything", "The five conditions, all of which must hold", "So who does pay for assisted living?".

## Applied
PR #167 (claude/medicare-headings-20261203, e0d28eb): the three headings now start with the words that carry the answer: "Skilled care or custodial care: the line that decides whether Medicare pays", "Five conditions for Medicare to cover a skilled nursing stay", "Who pays for assisted living instead of Medicare?". No sentence, figure or source changes; all suites pass; independent reader check ACQ-490.
Not changed: the short answer and the question headings added 28 Nov (inside 28 days, under measurement for PJ01).

## Measure
Before: 1,239 impressions, 0 clicks, position 32.4 (Search Console, 2-29 Nov). Read the page's clicks and position on the first two Search Console reads after it is live; keep it if clicks or position move, otherwise note it.

Verdict: act.
