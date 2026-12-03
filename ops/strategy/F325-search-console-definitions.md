# F325 How Search Console counts impressions, clicks and position

Read 3 Dec 2026: Search Console Help, "What are impressions, position, and clicks?" (support.google.com/webmasters/answer/7042828). Compared with how cloud.json and the projects read the Make rows.

## What it says
An impression is counted when a link appears on the current results page, "whether or not the item is scrolled into view" (carousels excepted). Position is "the topmost position occupied by a link to your property or page", taken per query and averaged; a link needs an impression to have a position. Grouped by page, all impressions of the same page in one result are combined.

## Our reading
- The scoreboard averages the days' positions weighted by impressions (step 5e), and PJ01 uses the page row's own position (32.4): both consistent with Google's definition.
- One consequence worth keeping in mind (no change needed): an impression at position 30-50 means the searcher's results page held our link, so the Medicare page's 1,239 impressions are real exposures deep in the results, which is why clicks are near zero; position, not the snippet, is the first problem there (agrees with F291).

Verdict: drop (clean).
