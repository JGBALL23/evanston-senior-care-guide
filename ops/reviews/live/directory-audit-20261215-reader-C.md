# directory-audit-20261215, reader C

Commit 47af5b8 on claude/directory-audit-20261215, read in /tmp/reader-dir3 (nothing in the repository changed, nothing committed or pushed).
The commit changes one sentence in assisted-living-money-runs-out-illinois (ALMRO) and one in younger-onset-dementia-care-illinois (YOD), in build-guides.py and the two built pages. It changes nothing in illinois-fide-snp-explained (FIDE).

quotecheck.py output, read in full:
- ALMRO: 30 quotations, 30 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable.
- FIDE: 23 quotations, 23 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 4 short terms, 1 not found ("no longer improving"). That one is the teaser for a related guide on this site, not a quotation of a cited source, and it is not in a changed sentence. 6 cited pages, 0 unreadable.
- YOD: 26 quotations, 26 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 12 cited pages, 0 unreadable.

I fetched these myself on 15 Dec 2026, and each returned 200: HFS contacts (hfs.illinois.gov/medicalclients/medicaidguide/contacts.html), Contact IDHS (dhs.illinois.gov/page.aspx?item=29757), HFS Medical Benefits (medicalclients/health/benefitshfs.html), HFS HBWD (medicalprograms/hbwd.html) and the HFS phone directory (about/phonedirectory.html).

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | ALMRO: the HFS contacts page gives the DHS Customer Helpline, 1-800-843-6154 (TTY 1-800-447-6404), for questions about or help with a Medicaid application | a parent applying for Illinois Medicaid; the number as HFS's page lists it | HFS contacts, "Illinois Department of Human Services (DHS) Customer Helpline": "...or if you have questions about or need help with a Medicaid application. Phone (toll-free): 1-800-843-6154 TTY: 1-800-447-6404" | same |
| 2 | ALMRO: the same sentence's HFS Health Benefits Hotline, 1-800-226-0768 (TTY 1-877-204-1012) (unchanged in this commit, same sentence) | Illinois Medicaid benefits questions | HFS contacts, "Illinois Healthcare and Family Services (HFS) Health Benefits Hotline": "Phone (toll-free):1-800-226-0768 TTY: 1-877-204-1012" | same |
| 3 | YOD: "HFS's program page still gives the DHS Help Line as 1-800-842-1461" | the HFS Medical Benefits (AABD) page | benefitshfs.html, "How to Apply": "call the DHS Help Line at 1-800-842-1461 (TTY: 1-800-447-6404)" | same |
| 4 | YOD: "a number IDHS's own contact page does not give" | the one IDHS contact page cited | Contact IDHS, "Contact IDHS": lists only Customer Help Line 1-800-843-6154 (TTY 1-866-324-5553) and Provider Help Line 1-800-804-3833; 842-1461 does not appear on it | same (reader B's correction applied) |

Links (d): every link in the two changed paragraphs returns 200. The internal links (/guides/illinois-supportive-living-program/, /guides/illinois-medicaid-look-back-period/) exist on main.

## Required corrections

None.

## Recommended additions

1. Still open from reader B: YOD could say what 1-800-842-1461 is. HFS Phone Directory: "Provider Eligibility Inquiry Hotline 1-800-842-1461" (scope: medical providers, HFS). The guide already sends families to 1-800-843-6154, so this is not a defect.
2. Observation, not a defect: the TTY for the same DHS line differs between agencies. HFS's contacts page gives 1-800-447-6404, which ALMRO uses and attributes to that page. IDHS's own page gives 1-866-324-5553, which YOD and FIDE use and attribute to IDHS. Each page attributes its TTY correctly.

Quotations checked: 79. Claims scope-checked: 4. Scope defects: 0. Corrections required: 0.

Verdict: publish-ready

## Reader check 2026-12-15

- ALMRO: "for questions about, or help with, a Medicaid application, the same page gives the Department of Human Services Customer Helpline, 1-800-843-6154 (TTY 1-800-447-6404)". Source: HFS contacts, "Illinois Department of Human Services (DHS) Customer Helpline": "...if you have questions about or need help with a Medicaid application. Phone (toll-free): 1-800-843-6154 TTY: 1-800-447-6404". Same scope.
- YOD: "HFS's program page still gives the DHS Help Line as 1-800-842-1461, a number IDHS's own contact page does not give." Sources: HFS Medical Benefits, "How to Apply": "call the DHS Help Line at 1-800-842-1461 (TTY: 1-800-447-6404)"; Contact IDHS, "Contact IDHS", which lists only 1-800-843-6154 (TTY 1-866-324-5553) and 1-800-804-3833. Same scope.

Corrections verified
Reader: agent in cse_014eaiScQ8CXghycCydvKkh2
