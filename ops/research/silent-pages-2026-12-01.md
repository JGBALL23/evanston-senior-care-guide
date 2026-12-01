# Live pages Google showed to nobody, 1 Dec 2026 (frontier I06)

Compared: the live sitemap on main (64 addresses, 1 Dec 2026) with the pages list of the Make Search Console read of 25 Nov 2026 (26 Oct to 22 Nov; 25 pages with impressions). First-live dates from main's history (the commit that added each page's _dist file). 39 addresses had no impressions; 29 of them went live after 8 Nov, too late to judge on this read. Ten were live 14 days or more before the read ended:

| Page | Live since | Indexable (robots, canonical) | In /guides/ index | Linked from (pages) | Exact-title web search, 1 Dec | Demand evidence |
|---|---|---|---|---|---|---|
| /guides/assisted-living-cost-illinois/ | 23 Oct | yes | yes | 17 | not found | "assisted living cost evanston il", 5 impressions at position 78 on another page |
| /guides/levels-of-senior-care-explained/ | 23 Oct | yes | yes | 23 | not found | national "levels of care" results held by directories |
| /guides/check-illinois-inspection-records/ | 23 Oct | yes | yes | 7 | not searched | none in the read |
| /guides/medicare-hospice-benefit-explained/ | 25 Oct | yes | yes | 7 | not searched | none in the read |
| /guides/independent-living-evanston/ | 26 Oct | yes | yes | 6 | not searched | none in the read |
| /guides/va-aid-and-attendance-benefit/ | 26 Oct | yes | yes | 8 | not searched | "does va pay for nursing home" 4, "does the va help with nursing home costs" 3 (shown on other pages) |
| /guides/va-veteran-directed-care-program/ | 27 Oct | yes | yes | 7 | not searched | none in the read |
| /guides/illinois-family-caregiver-support-program/ | 28 Oct | yes | yes | 7 | not searched | none in the read |
| /guides/illinois-senior-health-insurance-program/ | 29 Oct | yes | yes | 9 | not searched | none in the read (Open Enrollment ends 7 Dec) |
| /privacy.html | 23 Oct | yes | (footer) | 64 | not searched | none expected |

Cause: not a missing link (every page is linked from 6 to 23 pages, in the guides index and the sitemap, with no noindex and a self canonical). The two exact-title searches found neither page, which points to "not indexed", but only Search Console's URL Inspection can say so, and this session has no Search Console access beyond Make's read-only totals.

For the operator (Search Console, Joseph's property): URL Inspection of the nine guides above, cost guide first; "Request indexing" for each that is not on Google. No internal-link pull request: none is needed.
