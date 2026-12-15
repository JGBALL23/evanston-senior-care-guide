# directory-audit-20261215, reader B

Commit 1f1a8a8 on claude/directory-audit-20261215, read in /tmp/reader-dir2 (nothing in the repository changed).
quotecheck.py output, read in full:
- assisted-living-money-runs-out-illinois: 30 quotations, 30 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable.
- illinois-fide-snp-explained: 23 quotations, 23 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 4 short terms, 1 not found ("no longer improving", the teaser for a related guide on this site, not a quotation of a cited source; not in a changed sentence); 6 cited pages, 0 unreadable.
- younger-onset-dementia-care-illinois: 26 quotations, 26 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 12 cited pages, 0 unreadable.
I fetched these myself on 15 Dec 2026: HFS contacts page (medicaidguide/contacts.html), IDHS Contact page (dhs.illinois.gov/page.aspx?item=29757), HFS H.R. 1 FAQ (faqshowwillfedchimpactmedicaid.html), HFS Medical Benefits page (medicalclients/health/benefitshfs.html), HFS HBWD page and HFS phone directory (about/phonedirectory.html). All returned 200.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | ALMRO: HFS Health Benefits Hotline 1-800-226-0768 (TTY 1-877-204-1012) "for questions about benefits and covered services" | anyone with Illinois Medicaid benefits | HFS contacts, "Illinois Healthcare and Family Services (HFS) Health Benefits Hotline": "Get information on your benefits and covered services including All Kids and Health Benefits for workers with disabilities" | same |
| 2 | ALMRO: DHS Customer Helpline 1-800-843-6154 "for questions about, or help with, a Medicaid application" | a parent applying for Medicaid | HFS contacts, "Illinois Department of Human Services (DHS) Customer Helpline": "...or if you have questions about or need help with a Medicaid application. Phone (toll-free): 1-800-843-6154" | same |
| 3 | ALMRO footnote: contact lines read on 15 December 2026 | page footnote | pages read today give the same numbers | same |
| 4 | FIDE: HFS Health Benefits Hotline 1-877-805-5312 (TTY 1-877-204-1012) if unsure of status | parent unsure of immigration status | HFS FAQ, "What should you do if you are unsure about your status or eligibility?" | same |
| 5 | FIDE: IDHS Customer Help Line 1-800-843-6154 (TTY 1-866-324-5553) for case status, benefits, services or eligibility | IDHS customers | IDHS Contact page, "Contact IDHS": "Use the IDHS Customer Help Line for questions about case status, benefits, services or eligibility." | same |
| 6 | FIDE: hours 8:30 a.m. to 5 p.m., Monday through Friday, except State holidays | same line | IDHS Contact page: "Staff are available 8:30 am - 5:00 pm, Monday through Friday, except State holidays." | same |
| 7 | FIDE quotation "Emergency Medicaid will continue to be available for qualifying emergency medical needs regardless of noncitizen status." | a parent who loses full Medicaid for immigration status | HFS FAQ, "If someone loses full federal Medicaid coverage, can they still get emergency care?" | FOUND; same |
| 8 | FIDE quotation "Meet all Medicaid eligibility rules (including income eligibility and Illinois residency) except immigration status" plus "present with a qualifying medical emergency" | same parent; treatment of an emergency medical condition | same heading: "Emergency Medicaid pays for treatment of an emergency medical condition for people who: Meet all ... except immigration status, and Present with a qualifying medical emergency" | FOUND; same |
| 9 | FIDE footnote: IDHS line and hours read on 15 December 2026 | page footnote | IDHS page read today | same |
| 10 | YOD: IDHS Customer Help Line 1-800-843-6154 (TTY 1-866-324-5553), hours, for case status, benefits, services or eligibility | IDHS customers | IDHS Contact page, "Contact IDHS" (as rows 5 and 6) | same |
| 11 | YOD: "HFS's program page still gives the DHS Help Line as 1-800-842-1461" | the HFS Medical Benefits (AABD) page | benefitshfs.html, "How to Apply": "call the DHS Help Line at 1-800-842-1461 (TTY: 1-800-447-6404)" | same |
| 12 | YOD: "a number IDHS's own pages do not list" | every IDHS page | cited source is one page, IDHS "Contact IDHS", which lists only 1-800-843-6154 and 1-800-804-3833; a search of IDHS pages found no 842-1461 either, but that does not prove the claim for every page. HFS's own phone directory gives 1-800-842-1461 as the "Provider Eligibility Inquiry Hotline" | SCOPE DEFECT: the claim covers more than the cited source shows. Corrected: "..., a number IDHS's own contact page does not give." |

Links (d): the three cited agency pages in changed sentences return 200; the internal links in the ALMRO paragraph (/guides/illinois-supportive-living-program/, /guides/illinois-medicaid-look-back-period/) exist on main.

## Required corrections

1. younger-onset-dementia-care-illinois (build-guides.py, Medicaid paragraph): change "a number IDHS&rsquo;s own pages do not list" to "a number IDHS&rsquo;s own contact page does not give". Source: IDHS, "Contact IDHS" (dhs.illinois.gov/page.aspx?item=29757): "Customer Help Line: 1-800-843-6154 · 1-866-324-5553 TTY ... Provider Help Line: 1-800-804-3833". That page is the only IDHS source cited; it supports a claim about that page, not about every IDHS page.

## Recommended additions

1. younger-onset-dementia-care-illinois: say what 1-800-842-1461 is, so a family does not call it for an application. HFS Phone Directory (hfs.illinois.gov/about/phonedirectory.html): "Provider Eligibility Inquiry Hotline 1-800-842-1461". Scope: medical providers, HFS. Suggested sentence: "HFS&rsquo;s own phone directory lists that number as its Provider Eligibility Inquiry Hotline." with the directory cited.
2. assisted-living-money-runs-out-illinois: the guide gives a TTY for the HFS hotline but not for the DHS Customer Helpline. HFS contacts page, "Illinois Department of Human Services (DHS) Customer Helpline": "Phone (toll-free): 1-800-843-6154 TTY: 1-800-447-6404". Scope: DHS Customer Helpline, as listed by HFS.
3. illinois-fide-snp-explained (observation, not a defect): the HFS FAQ that the paragraph cites gives the IDHS line's TTY as 1-877-734-7429 ("IDHS Customer Help Line: 1-800-843-6154 (TTY: 1-877-734-7429)"), while IDHS's own page gives 1-866-324-5553. The guide attributes its TTY to IDHS's page correctly; a later session may note that the two agency pages differ.

Quotations checked: 79. Claims scope-checked: 12. Scope defects: 1. Corrections required: 1.

Verdict: publish-ready after corrections

## Reader check 2026-12-15

- ALMRO: "For questions about benefits and covered services, HFS's own contacts page gives its Health Benefits Hotline as 1-800-226-0768 (TTY 1-877-204-1012); for questions about, or help with, a Medicaid application, the same page gives the Department of Human Services Customer Helpline, 1-800-843-6154; and the fact sheet gives HFS's Bureau of Long-Term Care as 217-782-0545 or 844-528-8444 (toll free)." / HFS contacts, "HFS Health Benefits Hotline": "Get information on your benefits and covered services ..."; "DHS Customer Helpline": "... or if you have questions about or need help with a Medicaid application. Phone (toll-free): 1-800-843-6154" / same scope.
- ALMRO footnote: "Every figure on this page was read from the source listed above on 11 December 2026, except the HFS and IDHS contact lines, read on 15 December 2026." / numbers match the pages as read 15 Dec 2026 / same scope.
- FIDE: "... for questions about case status, benefits, services or eligibility, IDHS's own contact page gives its Customer Help Line, 1-800-843-6154 (TTY 1-866-324-5553), staffed 8:30 a.m. to 5 p.m., Monday through Friday, except State holidays." / IDHS "Contact IDHS": "Use the IDHS Customer Help Line for questions about case status, benefits, services or eligibility. Staff are available 8:30 am - 5:00 pm, Monday through Friday, except State holidays." / same scope.
- FIDE: "It pays for treatment of an emergency medical condition for people who "Meet all Medicaid eligibility rules (including income eligibility and Illinois residency) except immigration status" and present with a qualifying medical emergency." / HFS FAQ, "If someone loses full federal Medicaid coverage, can they still get emergency care?": "Emergency Medicaid pays for treatment of an emergency medical condition for people who: Meet all Medicaid eligibility rules (including income eligibility and Illinois residency) except immigration status, and Present with a qualifying medical emergency" / same scope.
- FIDE footnote: "... except the IDHS Customer Help Line and its hours, read on 15 December 2026." / IDHS Contact page as read 15 Dec 2026 / same scope.
- YOD: "... the Department of Human Services' own contact page gives its Customer Help Line, 1-800-843-6154 (TTY 1-866-324-5553), staffed 8:30 a.m. to 5 p.m., Monday through Friday, except State holidays;" / IDHS "Contact IDHS" (as above) / same scope.
- YOD: "HFS's program page still gives the DHS Help Line as 1-800-842-1461, a number IDHS's own pages do not list." / HFS Medical Benefits page: "call the DHS Help Line at 1-800-842-1461 (TTY: 1-800-447-6404)"; IDHS "Contact IDHS" lists only 1-800-843-6154 and 1-800-804-3833 / still wrong: "IDHS's own pages" claims every IDHS page but the only cited IDHS source is its contact page; it should read "a number IDHS's own contact page does not give" (HFS's phone directory lists 1-800-842-1461 as its "Provider Eligibility Inquiry Hotline", recommended addition).

Reopened: younger-onset-dementia-care-illinois says 1-800-842-1461 is "a number IDHS's own pages do not list", a claim about every IDHS page that the one cited IDHS page (Contact IDHS) cannot support; correct to "a number IDHS's own contact page does not give".
Reader: agent in cse_014eaiScQ8CXghycCydvKkh2
