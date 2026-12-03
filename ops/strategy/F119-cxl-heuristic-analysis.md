# F119 Heuristic analysis of the most-visited pages (3 Dec 2026)

## Source
CXL, "Heuristic analysis" (cxl.com/blog/heuristic-analysis/) and CXL's conversion rate optimization overview page (cxl.com/conversion-rate-optimization/), read 3 Dec 2026.

## The idea
Scope the review to one flow. Know the user. Pick a heuristic set (Nielsen's ten, or Weinschenk and Barker's twenty, which adds "match the user's social customs"). Score each problem by frequency, impact and persistence on Nielsen's 0-4 scale, with a screenshot. Several independent evaluators find more problems than one (Nielsen: five find about 75%). Fix the severe ones first.

## Us today
Pages with arrivals: the home page (Facebook posts), /guides/illinois-benefit-access-program/ (3 of the site's 8 search clicks, Make Search Console read of 2 Dec: 2-29 Nov) and /guides/does-medicare-pay-for-senior-care/ (1,239 impressions, post landings). S20 (1 Dec) already applied Nielsen's ten to the tour path. This pass walked the three pages on an iPhone 13 (Playwright, main 2b35400 served locally so the walk was not counted) and listed every link with its position.

## Findings, scored
- Benefit Access guide. The short answer (first two screens) and "How to apply" both say the application is online only. Neither said where: the only link to the Department's page sat in the source list about 7,000 px down. Heuristic: recognition rather than recall, and the next step names no place. Frequency high (the page's own task), impact moderate, persistent: severity 3. FIXED in PR #153 (both mentions link the cited Benefit Access page). An independent reader verified it the same session. Its recommended addition (local office help, Social Security number) is ACQ-440.
- Guides end in the assessment, not the tour form. Most guides carry no tour or checklist link (counted on main: 30+ of 64). This is the site's design, not a fault: the bridge leads to the assessment and the assessment result offers the tour. Choosing between versions waits for 30 arrivals at the step (rule). Severity 1. No change.
- Home and Medicare guide. Nothing new beyond the open S07/S20 items (one action under several names). Severity 2, waiting on measurement.

## One test
After #153 is live, search arrivals on the Benefit Access guide and its 28-day share of exits to ilaging.illinois.gov. The site does not count outbound clicks, so the only measure is a later Search Console read of the page and fewer "how to apply benefit access" queries landing here. Look 31 Dec.

## Needs Joseph
Nothing beyond merging the package.

## Not applied, and why
Five independent evaluators: one independent reader checks every change instead, which is the procedure's rule.
