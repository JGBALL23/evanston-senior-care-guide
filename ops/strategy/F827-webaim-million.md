# F827: WebAIM Million, the six most common accessibility failures (4 Dec 2026)

*Source*: WebAIM, "The WebAIM Million: The 2026 report on the accessibility of the top 1,000,000 home pages", webaim.org/projects/million/, read 4 Dec 2026 (summary and the six common-failure sections).

*The idea*: Six kinds of failure account for 96% of the errors WebAIM detects on home pages, and they have been the same six for 7 years: low contrast text (83.9% of pages), missing image alternative text (53.1%), missing form input labels (51%), empty links (46.3%), empty buttons (30.6%), missing document language (13.5%). Fixing these few types would improve accessibility the most.

*Us today*: F37 (2 Dec) fixed the one contrast token that failed (PR #142). F154 (3 Dec) ran axe-core on four live pages and found nothing to fix. The whole sitemap (75+ pages after package #168) has not been measured against the six.

*The gap*: unknown for most pages. A static read of main 209f38e _dist (78 HTML files, done under F828 in this session) found 0 empty internal links. Contrast, labels and buttons need a rendered page.

*One test*: the planned measurement was axe-core 4.10.2 in Playwright (iPhone 13 profile) on every sitemap URL, limited to the rules behind the six failures. **The session's permission check refused that run** (4 Dec 2026, about 12:10Z). Per the procedure it was not retried and no other route was tried.

*Needs Joseph*: nothing. The supervising session may want to check why a read-only accessibility scan of the live site was refused.

*Not applied, and why*: nothing applied. The measurement was refused.

Verdict: watch. Reopens when a session can run a rendered accessibility check of the live pages (the F154 method).
