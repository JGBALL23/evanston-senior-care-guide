# Reader review: illinois-long-term-care-ombudsman (commit b1d3f2a, branch claude/consumer-choice-20261225)

Reviewed 25 Dec 2026 by an independent reader. Scope: the sentences commit b1d3f2a added (new section "Comparing facilities before a move: the Consumer Choice reports", three paragraphs, and two new sources). Nothing else on the page changed. Clone: /tmp/reader-illinois-long-term-care-ombudsman. No file of the repository was changed.

Checker: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-illinois-long-term-care-ombudsman --slug illinois-long-term-care-ombudsman` reported 21 quotations, 21 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 6 cited pages, 0 unreadable. Five of the 21 (checker items 19-23) are in the changed sentences. The other 16 are unchanged text and were not re-reviewed here.

Sources read myself today:
- 20 ILCS 105/4.04, at https://ftp.ilga.gov/ILCS/Ch%200020/Act%200105/002001050K4.04.html. I read the whole of (c-5) and the definitions in (a)(2), (2.5) and (2.7).
- 210 ILCS 45/2-214. The cited www.ilga.gov URL returns "Access Denied" to automated clients, so I read the identical ftp.ilga.gov copy at https://ftp.ilga.gov/ILCS/Ch%200210/Act%200045/021000450K2-214.html, all of (a) to (c). I also read 210 ILCS 45/1-113, the definition of "facility" and its exclusions.
- https://webapps.illinois.gov/AGE/OmbudsmanSearch: the home page, a zip-code search for 60201 and six facility detail pages.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "The ombudsman's office also keeps reports a family can read before choosing." | Any family choosing a facility. The page is titled "...my parent's nursing home or assisted living in Illinois?" and has a section saying assisted living is included. | 20 ILCS 105/4.04(c-5) "Consumer Choice Information Reports": the reports come from "licensed long term care facilities". Under 4.04(a)(2) that term means facilities under the Nursing Home Care Act, SNF/NF, ID/DD, MC/DD and SMHRA. It does not cover assisted living, shared housing or supportive living, which (2.5) and (2.7) define separately. | SCOPE DEFECT (setting). See Correction 1. |
| 2 | Q: "to be completed by all licensed long term care facilities to aid Illinoisans and their families in making informed choices about long term care" (FOUND) | Presented as all licensed long-term care, on a page addressed to nursing home and assisted living families | 4.04(c-5)(1). "Long term care facility" here has the meaning in 4.04(a)(2): nursing homes and the other listed facility types. Assisted living, shared housing and supportive living are not included. | SCOPE DEFECT (setting): word-perfect, but a reader whose parent is in assisted living would take it to include assisted living. See Correction 1. |
| 3 | "to keep a database of the reports" | Same as row 2 | 4.04(c-5)(2) "Develop a database of Consumer Choice Information Reports completed by licensed long term care facilities" | Same once Correction 1 is made |
| 4 | "to make the information accessible to the public on the Internet" | Same | 4.04(c-5)(3) "Make this information accessible to the public, including on the Internet by means of a hyperlink on the Office's World Wide Web home page." Information on ID/DD and MC/DD facilities is made public by DHS instead. | Same (the guide does not address ID/DD or MC/DD readers) |
| 5 | The nine database categories (medical care ... family, volunteer and visitation provisions) | Same | 4.04(c-5)(2)(A)-(I): all nine match, in order | Same |
| 6 | Q: "shall complete a Consumer Choice Information Report and shall file it with the Office of State Long Term Care Ombudsman electronically" (FOUND) | "For a nursing home" | 210 ILCS 45/2-214(a) "Every facility ...". "Facility" under 1-113 means a nursing home and excludes assisted living, shared housing (1-113(10)) and supportive living (1-113(9)). | Same |
| 7 | Q: "The Report shall be filed annually" (FOUND) | Nursing home | 2-214(a): "The Report shall be filed annually and upon request of the Office of State Long Term Care Ombudsman." | Same. The quotation stops before "and upon request", but the guide makes no claim that it is filed only once a year, so this is not a defect. |
| 8 | Q: "must be completed by the facility in full." (FOUND) | Nursing home | 2-214(a) | Same |
| 9 | "the Department of Public Health checks that a facility's current report was submitted when it inspects the facility" | Nursing home | 2-214(c): "The Department of Public Health shall include verification of the submission of a facility's current Consumer Choice Information Report when conducting an inspection pursuant to Section 3-212." | Same |
| 10 | Q: "is designed to help you find a long-term care facility that meets your needs and preferences" (FOUND) | The ombudsman's website | OmbudsmanSearch, under "Welcome!" | Same |
| 11 | The website "starts from your parent's zip code or county" | Website | Same page: "Enter your zip code, select your county below, or click your county on the map to get started!" | Same |
| 12 | "What a report says is the facility's own account of itself" | Every report | 2-214(a): the facility completes and files the report. 4.04(c-5)(4) gives the Office, with the Attorney General, "the authority ... to verify that information provided by a facility is accurate". | Same (accurate as a description of who fills it in). See Recommended addition A. |
| 13 | Link to /guides/check-illinois-inspection-records/ and the two new source links | n/a | Internal link: _dist/guides/check-illinois-inspection-records/index.html is on origin/main. Every other internal link on the page is also on main. External links: the 4.04 ftp link and OmbudsmanSearch load. The www.ilga.gov 2-214 link refuses automated clients but is the standard ILGA browser URL, used 26 times in build-guides.py. | Same |

## Required corrections

**Correction 1 (SCOPE DEFECT, rows 1-2: setting).** First paragraph of "Comparing facilities before a move: the Consumer Choice reports".

Source sentences:
- 20 ILCS 105/4.04(c-5)(1): "In collaboration with the Attorney General, create a Consumer Choice Information Report form to be completed by all licensed long term care facilities to aid Illinoisans and their families in making informed choices about long term care."
- 4.04(a)(2): "'Long Term Care Facility' means (i) any facility as defined by Section 1-113 of the Nursing Home Care Act ...; (ii) any skilled nursing facility or a nursing facility which meets the requirements of Section 1819 ... or Section 1919 ... of the Social Security Act ...; (iii) any facility as defined by Section 1-113 of the ID/DD Community Care Act ...; (iv) any facility as defined by Section 1-113 of MC/DD Act ...; and (v) any facility licensed under Section 4-105 or 4-201 of the Specialized Mental Health Rehabilitation Act of 2013".
- 4.04(a)(2.5) and (2.7) define "Assisted living establishment", "shared housing establishment" and "Supportive living facility" separately.

Replace the first two sentences with:

> The ombudsman's office also keeps reports a family can read before choosing a nursing home. Illinois law tells the Office of State Long Term Care Ombudsman to create a Consumer Choice Information Report form "to be completed by all licensed long term care facilities to aid Illinoisans and their families in making informed choices about long term care", to keep a database of the reports, and to make the information accessible to the public on the Internet. In that law a "long term care facility" means a nursing home or one of a few other licensed facility types (those under the ID/DD Community Care Act, the MC/DD Act and the Specialized Mental Health Rehabilitation Act). It does not include assisted living, shared housing or supportive living, which the same section names separately, and the section does not require a report from them.

The categories sentence that follows stays as it is.

## Recommended additions (Improve; not defects)

A. **Who checks the report.** Source: 20 ILCS 105/4.04(c-5)(4), the Office shall "Have the authority, with the Attorney General, to verify that information provided by a facility is accurate". 210 ILCS 45/2-214(b) says a violation of the section "constitutes an unlawful practice under the Consumer Fraud and Deceptive Business Practices Act". Scope: nursing homes (NHCA facilities). This fits after "the facility's own account of itself", for a family that finds a report wrong.

B. **What the website shows for a parent in assisted or supportive living.** Source: OmbudsmanSearch, read 25 Dec 2026. A search for zip code 60201 lists entries with "Facility Type Nursing Facility" and entries with "Facility Type Supportive Living Facility". The nursing-facility pages show report data, for example Westminster Place: "Information Updated: 8/18/2026 ... Bed Count: 255". The supportive-living pages show only the name, address and phone, with "Bed Count:" left blank (for example TruLee Evanston and Highlands at Westminster Place). Scope: what this website shows, as of today. A suggested plain sentence: "The search also lists supportive living residences, but on the day we checked their pages showed only an address and phone number, not a report."

## Counts

Quotations checked: 5. Claims scope-checked: 13. Scope defects: 1. Corrections required: 1.

(One scope defect covers rows 1 and 2, the same paragraph, and is fixed by Correction 1. All 21 quotations on the page are FOUND by the checker. The 5 counted here are the ones in the changed text.)

Verdict: publish-ready after corrections. The "all licensed long term care facilities" quotation and the sentence before it must say the reports cover nursing homes (as 4.04(a)(2) defines the term), not assisted living, shared housing or supportive living.

Reader: agent in cse_014eaiScDH5y768xSb8jMbkq
Corrections applied: claude/consumer-choice-20261225 4347e86, 2026-12-25, cse_014eaiScDH5y768xSb8jMbkq (correction 1, additions A and B)

## Reader check 2026-12-25

Commit 4347e86 on claude/consumer-choice-20261225, read in /tmp/reader-illinois-long-term-care-ombudsman. Checker: 22/22 FOUND, 0 NEAR MATCH, 0 NOT FOUND. I read 20 ILCS 105/4.04 (ftp.ilga.gov) and 210 ILCS 45/2-214 (the cited www.ilga.gov URL loaded today, HTTP 200, with the checker's ILGA certificate bundle) myself, and OmbudsmanSearch for zip 60201 with all 11 detail pages. The commit changes no link; the unchanged link /guides/check-illinois-inspection-records/ is on origin/main.

- "The ombudsman's office also keeps reports a family can read before choosing a nursing home." Source: 20 ILCS 105/4.04(c-5)(1)-(3), "Consumer Choice Information Reports", reports "completed by licensed long term care facilities", made public on the Internet. Same scope: nursing homes, as 4.04(a)(2) defines the term (Correction 1 applied).
- "In that law a "long term care facility" means a nursing home or one of a few other licensed facility types (those under the ID/DD Community Care Act, the MC/DD Act and the Specialized Mental Health Rehabilitation Act)." Source: 4.04(a)(2), "'Long Term Care Facility' means (i) any facility as defined by Section 1-113 of the Nursing Home Care Act ...; (ii) any skilled nursing facility or a nursing facility which meets the requirements of Section 1819 ... or Section 1919 ...; (iii) ... ID/DD Community Care Act ...; (iv) ... MC/DD Act ...; and (v) any facility licensed under Section 4-105 or 4-201 of the Specialized Mental Health Rehabilitation Act of 2013". Same scope (items (i) and (ii) are both nursing homes).
- "It does not include assisted living, shared housing or supportive living, which the same section names separately, and the section does not require a report from them." Source: 4.04(a)(2.5) "'Assisted living establishment' and 'shared housing establishment' have the meanings given those terms in Section 10 of the Assisted Living and Shared Housing Act" and (2.7) "'Supportive living facility' means a facility established under Section 5-5.01a of the Illinois Public Aid Code"; (c-5) requires reports only from "licensed long term care facilities" and "each type of licensed long term care facility", and names no other setting. Same scope.
- "The Act also says the Department of Public Health checks that a facility's current report was submitted when it inspects the facility, that a violation of the section is an unlawful practice under the Consumer Fraud and Deceptive Business Practices Act, and the Act on the Aging gives the ombudsman's office, with the Attorney General, the authority to verify that what a facility reports is accurate." Sources: 210 ILCS 45/2-214(b), "Consumer Choice Information Reports": "A violation of any of the provisions of this Section constitutes an unlawful practice under the Consumer Fraud and Deceptive Business Practices Act."; 20 ILCS 105/4.04(c-5)(4): "Have the authority, with the Attorney General, to verify that information provided by a facility is accurate." Same scope: the paragraph opens "For a nursing home"; 2-214 covers Nursing Home Care Act facilities and (c-5)(4) covers licensed long term care facilities, which include them (Recommended addition A applied).
- "On 25 December 2026 its pages for supportive living residences gave a name, an address and a telephone number but no report." Source: OmbudsmanSearch, results for zip 60201, read today. The four entries with "Facility Type Supportive Living Facility" (Highlands at Westminster Place, Three Crowns Park, Mather Evanston (The), TruLee Evanston) each show the name, address, "Contact Information" with a phone number and "At A Glance Bed Count:" left blank, with no report data. Same scope: this website, this date (Recommended addition B applied). Note, not a defect: three nursing-facility pages in the same search (Aliya of Evanston, Three Crowns Park, Mather Evanston) also show only name, address, phone and bed count, while Westminster Place and Alden Estates show "Information Updated" and report data; the guide does not say every nursing home has a report on the site.

Corrections verified

Reader: agent in cse_014eaiScDH5y768xSb8jMbkq
