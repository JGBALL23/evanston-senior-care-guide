# Live pages Google showed to nobody, 3 Dec 2026 (frontier F342, rota I06)

Compared: the live sitemap on main 8bf3790 (71 addresses, 3 Dec 2026) with the pages list of Make's Search Console read of 2 Dec 2026 (period 2 to 29 Nov; 32 pages with impressions, taken from the read itself). First-live dates from main's history (the commit that added each page's _dist file).

## Record corrected

cloud.json scoreboard.search_console_pages for this read held 21 pages; the read itself lists 32. The 11 missing rows (elder abuse reporting 69 impressions, FIDE-SNP 68, Medicare Savings Program 47, look-back period 28, home care ombudsman 25, home-delivered meals 17, caregiver background check 13, Medicaid long-term care 13, nursing home resident rights 6, PACE 6, SHIP 1) were restored on 3 Dec; the 21 stored rows matched the read exactly. The top-40 query list matched the read. Anything that used the short list on 2 to 3 Dec (the search-demand lens of 2 Dec) saw 11 fewer pages than Google showed.

## The October nine of 1 Dec

| Page | Live since | 25 Nov read | 2 Dec read |
|---|---|---|---|
| /guides/assisted-living-cost-illinois/ | 23 Oct | 0 | 3 impressions, position 54 |
| /guides/check-illinois-inspection-records/ | 23 Oct | 0 | 3, position 11.3 |
| /guides/medicare-hospice-benefit-explained/ | 25 Oct | 0 | 1, position 1 |
| /guides/independent-living-evanston/ | 26 Oct | 0 | 1, position 5 |
| /guides/illinois-senior-health-insurance-program/ | 29 Oct | 0 | 1, position 8 |
| /guides/levels-of-senior-care-explained/ | 23 Oct | 0 | 0 |
| /guides/va-aid-and-attendance-benefit/ | 26 Oct | 0 | 0 |
| /guides/va-veteran-directed-care-program/ | 27 Oct | 0 | 0 |
| /guides/illinois-family-caregiver-support-program/ | 28 Oct | 0 | 0 |

Five now appear in Google's results, so they are indexed. Four still have no impressions after five weeks.

## The four still silent, checked 3 Dec

All four: HTTP 200 on the live site (fetched with a Googlebot user agent), no robots meta noindex, no X-Robots-Tag (the noindex header in _headers and netlify.toml covers only /t/* and /api/*), self canonical, in sitemap.xml and the /guides/ index, linked from 24 (levels), 8 (Aid and Attendance), 6 (Veteran Directed Care) and 8 (family caregiver support) built pages. A web search for each exact title or the site name with the topic found none of them (3 Dec). Nothing on the pages explains it. Only URL Inspection in Search Console can say whether Google crawled and declined them ("Crawled - currently not indexed") or has not crawled them.

## Other pages

- All nine guides first live on 17 Nov show impressions within 12 days (elder abuse, FIDE-SNP, MSP, look-back, ombudsman, meals, background check, resident rights, PACE). New pages are being found; the problem is not site-wide.
- /guides/illinois-medicaid-long-term-care/ (23 Oct) shows 13 impressions at position 6.9.
- The 35 pages first live 23 Nov to 3 Dec are too new to judge on this read.

## Result

Weaker than it should be, not broken: no fault on any page, so no pull request. For the operator, map I06a narrows from nine pages to four: URL Inspection of levels-of-senior-care-explained, va-aid-and-attendance-benefit, va-veteran-directed-care-program and illinois-family-caregiver-support-program, and Request indexing where not indexed. Next I06: after the next Make Search Console read.
