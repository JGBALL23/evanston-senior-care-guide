# F826 Amazon, "Working Backwards" (Werner Vogels, All Things Distributed, 2006)

PLAN: bottleneck is reach; 0 human replies to ~25 referrer emails. This block writes the referrer offer as a press release and FAQ from a North Shore referrer's side, to find a promise that is not yet true.

## Source (read 4 Dec 2026)
Werner Vogels, "Working Backwards", allthingsdistributed.com/2006/11/working_backwards.html (WebFetch, whole post): write the press release first (what the product does and why it exists, as the outside world will see it), then the FAQ from the user's perspective, then the customer experience, then the user manual; build only what those documents need.

## The idea, applied
Press release, from a move manager's or family social worker's side: "Front desks on the North Shore can now hand a family one free page that says whom to call for each situation, with every number read on the office's own page and the check date printed on it."
FAQ a referrer would ask, with today's answer (main 209f38e, read today):
1. Is it free and without strings? Yes; the template carries the disclosure and "no referral fees".
2. Is every number right? Each was read on the office's page on 3 Dec 2026; the PDF says so and lists its sources (pdftotext of _dist/downloads/evanston-who-to-call.pdf).
3. Will a printed copy go stale? The sheet prints its check date and the site address; the loop re-reads numbers monthly (INSPECT rota I08), but nothing on the sheet says when the next check is.
4. Does it cover families outside Evanston? Not yet: the North Shore planner PDF is in package #168, merged and not yet deployed (404 live on 4 Dec).
5. Whom do I tell if a number is wrong? There is no public contact address (L17a, Joseph's decision; F464).

## The gap
Two of five answers are not yet true, and both are already tracked: the planner's deployment (the publish task) and a correction route (L17a, waiting on Joseph). Answer 3 is weak but true: the check date is on the sheet. Adding "re-checked monthly" would promise a cadence on the public page that depends on this loop's continued running; not justified without a referrer asking.

## One test
None new. If a referrer replies asking about updates or errors, that is the evidence for answer 3's line and for L17a.

## Needs Joseph
Nothing new (L17a already with him).

## Not applied, and why
No live-page change (search and technical lanes already carry six open review PRs; no referrer has asked); no new draft (ready_stock_hold).

## Verdict: watch
Reopens when a referrer replies with a question about currency or errors, or when the planner PDF is live (then answer 4 is true and the template's planner swap applies, as pj08-offer-template-spin.md already says).
