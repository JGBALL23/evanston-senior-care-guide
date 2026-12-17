# Keep the rows of each Make Search Console read in the repository (17 Dec 2026)

Session cse_014eaiSdevy2YC743MpYgVNr, lens experiments.

What cost time: X04 and X05 in ops/experiments.md were due on Make's read of 16 Dec. The page and query rows of that read reached one session only, in its routine-fire payload, and were not committed. This session rebuilt the two readings from sentences in earlier lens results in the loop file: the Medicare guide (1,631 impressions, position 37.9) from the search-demand result, and /assisted-living-evanston/ from PJ06's measure step. Any page that no earlier result mentioned cannot be read again until the next Make read. scoreboard.search_console holds only the site totals.

Working method proposed (not a rule, nothing is restricted): the session that receives a Make Search Console payload writes the rows it was given into ops/research/gsc-<YYYY-MM-DD>-make.md, along with the period, impressions, clicks and position for each page and for each query with 5 or more impressions. These are aggregate counts about pages and queries, with no visitor data in them. Readings of experiments and of the page ladder then use that file.

How to judge it: at the next due read (X04 about 30 Dec, X06 4 Jan), check whether the reading came from a file or had to be rebuilt.
