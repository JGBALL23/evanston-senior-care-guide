# Outside links on every live page, 1 Dec 2026

Frontier question I01 (rota: links that leave the site). Read on 1 Dec 2026 from main at a376f81 (`_dist`, 64 pages).

Method: every unique `href` to another site (216 addresses, font hosts excluded) opened with curl, following redirects, with a browser user agent; ilga.gov with the system roots plus the verified Sectigo intermediate in ops/certs. For every 200 answer the page title was read to catch error pages served with 200; each redirect was compared with what the source line names.

## Result
- 215 of 216 answered 200 on the page they name, or on the same document at a new address.
- Dead: 1. Wrong page: 1. Both corrected in review pull request #133 (commit 6d16571), checked by independent readers.

| Page | Address | Found | Corrected address |
|---|---|---|---|
| /guides/check-illinois-inspection-records/ | lig.ilga.gov/legislation/ilcs/documents/021000450K1-128.5.htm | 404 | www.ilga.gov/legislation/ilcs/documents/021000450K1-128.5.htm (loads Sec. 1-128.5) |
| /guides/va-home-based-primary-care-and-aide/ | va.gov/resources/how-are-the-2-va-caregiver-support-programs-different/ | page retired; redirects to the PCAFC page | va.gov/family-and-caregiver-benefits/health-and-disability/comprehensive-assistance-for-family-caregivers/ (states the monthly stipend for eligible primary family caregivers; names PGCSS for the others) |

## ACQ-366's finding revisited
"The 11 registered statute addresses return 404" does not hold for a browser-like request: with a full browser user agent, `ilga.gov/legislation/ilcs/documents/FILE.htm` and `www.ilga.gov/...` redirect to `/documents/legislation/ilcs/documents/FILE.htm` and load the named section (Sec. 15, 10, 85, 90, 110, 1-129, 1-130, 1-132, 3-210 read). Only the `lig.ilga.gov` host fails. The supervising session's browser check of the ilga.gov addresses is therefore no longer needed for these ten.

## Redirects to the same document (no change needed now)
ilaging.illinois.gov APS page and nutrition page; cityofevanston.org/accessevanston; cms.gov QSO-25-14-NH (now the revision of 10 Mar 2025); medicare.gov SNF coverage, Part D, Part A, Part B pages, the Medigap guide PDF (renamed "Choosing a Medigap Policy") and the nursing-home guide PDF; va.gov survivors pension and its rates page; one Westminster Place page (not ours to change). If one of them stops redirecting, the next weekly inspection finds it.

## check-citations.sh on main
15 failures that are not dead links: 13 ilga.gov exit 000 (the missing intermediate; #127 teaches the script the verified chain) and truleeevanston.com 403 to the script's agent (200 to a browser agent).

Next inspection of this rota line: weekly (8 Dec 2026), and after every merged package.
