# F761 Lily Ray on E-E-A-T for YMYL sites, against the Medicare guide (4 Dec 2026)

## Source
Read 4 Dec 2026 by a reader agent inside session cse_014eaiSan4WE9RXMDciSXgqz: her SEJ Summit E-A-T slides (amsive.com PDF, text extracted); lilyray.nyc "E-A-T: expertise, authoritativeness, trustworthiness"; her Search Engine Journal articles "5 ways to evaluate your authors for SEO" (2020) and on structured data for E-A-T (2021). Could not read: her Search Engine Land article (HTTP 403).

## The idea
On a Your-Money-or-Your-Life page, remove every mystery: who wrote it and why they are qualified (a byline linked to a bio), who checked it (a named expert reviewer), what backs each claim (sources), who runs the site and how it is funded, and how to reach it. Mark up only what is visible (Article author, reviewedBy, citation; Organization). Bios and reviewers are not ranking factors by themselves; they are what raters and readers look for.

## Us today (main 8bf3790, _dist/guides/does-medicare-pay-for-senior-care/)
Byline under the H1: yes. Sources list: yes. Funding and employer disclosure: yes, in the footer and the JSON-LD author description. Last reviewed date: bottom of the page only. Author bio with role and experience: no (the byline links to /sourcing/, which names the author only). Named expert reviewer: no. Contact route: none on the site besides the tour request. Schema: Article with a Person author; no jobTitle, reviewedBy, citation or Organization.

## The gap
The author is named but not introduced; nothing says why a reader should trust him on Medicare, and nobody independent is named as having checked it.

## One test
None applied today (see below). Metric when it is: the guide's position and clicks in the weekly Make read (PJ01).

## Needs Joseph
A real, qualified reviewer (for example a SHIP counselor or an elder-law attorney willing to be named) is his to find or decline; and an author line saying his role is his words, since it describes how he and Westminster Place are presented. Neither can be invented.

## Not applied, and why
- The author-role line and the about/contact section: how Joseph and Westminster Place are presented is outside what the worker may change (ROLE AND LIMITS).
- A reviewer: no real reviewer exists; inventing one would mislead.
- Moving the review date up and adding citation markup: a site-wide template change to the guide layout (build-guides.py) on every guide while the Medicare guide's next-step block changed with #159 (merged 3 Dec, inside 28 days) and PJ01 waits for its first measurement on 9 Dec. Measure first.

## Verdict
WATCH. Reopens at PJ01's next read (about 9 Dec): if the guide is still below position 20, the review-date placement and citation markup become one fix PR, and the reviewer question goes to Joseph as one line.
