# Proposal: three compounding headlines in `loopctl.py report`

From ACQ-1356 (18 Dec 2026). The helper is not edited by that task; this is for the session that maintains it.

Add to `report` three lines, each computed by `ops/tools/compounding.py` (or the same logic) and printed with its label:

1. **Search per page by age** (estimate): impressions and clicks per page for pages live more than 28 days at the latest Make read's end, against younger pages. 16 Dec read: 133 against 47 impressions per page; 9 against 13 clicks in total.
2. **Search month over month** (verified): Search Console impressions and clicks per calendar month from the daily rows, with the number of days read.
3. **Listings still bringing** (incomplete until fixed): per outside listing, tagged visits and tour-path steps since it went live.

To make 3 complete rather than incomplete: keep per_tag counts per month (a `by_month` map next to the totals) when the monitor pass raises them. To make 1 verified per month: keep each Make page read as its own gsc-*-make.md (already the case) and compare reads 28 days apart page by page. Neither changes what is collected from visitors; both are counts already read.
