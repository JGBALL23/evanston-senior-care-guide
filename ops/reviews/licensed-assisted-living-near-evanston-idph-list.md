# Review: licensed-assisted-living-near-evanston-idph-list (drafts eaf412e)

Independent reader, 17 Dec 2026. Clone: /tmp/reader-licensed-assisted-living-near-evanston-idph-list at eaf412e (branch drafts); no file changed, nothing committed or pushed.

quotecheck: 1 quotation, 1 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 4 cited pages, 0 unreadable. The checker "read" the IDPH Facility Lookup shell only (it is a Salesforce app), so every record fact was checked by hand: the lookup was loaded today in headless Chromium, facility type Assisted Living/Shared Housing Establishment searched (653 rows), the 12 rows with a Glenview, Kenilworth, Lincolnwood, Morton Grove, Niles, Skokie, Wilmette or Winnetka city identified from the full result list, and each of the 12 opened (Facility Information rendered; License Information read). The IDPH Assisted Living page, the Alzheimer's plan PDF and the HFS SLP Resident Fact Sheet were fetched and read.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "This is a state licensure program with no federal oversight, as the residents in both assisted living and memory care areas are private pay through an establishment contract." (under "Who pays") | IDPH-licensed assisted living/shared housing establishments in Illinois, both AL and memory care residents | IDPH Alzheimer's Disease Illinois State Plan 2026-2029, "Quality Care Measures" > "Assisted Living Facilities": establishments the IDPH Division of Assisted Living licenses under 77 Ill. Adm. Code 295; all residents, AL and memory care areas | same; FOUND, word for word |
| C1 | Illinois Medicaid's route to assisted-living-style care is a separate program, the Supportive Living Program | Illinois, Medicaid | Plan p.27: "HFS oversees the Supportive Living Program (SLP), an approved HCBS waiver for assisted living services"; HFS Resident Fact Sheet "What:" (65+, or 22-64 with physical disabilities); "Exceptions:" SLP providers exempt from the Assisted Living and Shared Housing Act | same (see Recommended additions) |
| C2 | IDPH began licensing these establishments in July 2002 | Illinois AL/SH establishments | IDPH "Assisted Living" page, Division of Assisted Living: "IDPH began licensing establishments in July of 2002" | same |
| C3 | all establishments are required to submit an annual renewal application | Illinois AL/SH establishments | same page: "All establishments are required to submit an annual renewal application with the applicable licensure fee." | same |
| C4 | Nine establishments on 17 Dec 2026: Glenview 3, Lincolnwood 2, Morton Grove 2, Niles 1, Wilmette 1; none in Skokie, Kenilworth, Winnetka | IDPH lookup, AL/SH type, eight named towns, date stated | IDPH Facility Lookup today: 653 rows; 12 rows in those towns = 9 establishments in exactly those counts; no Skokie, Kenilworth or Winnetka city | same |
| C5 | Seven of the nine records show an Alzheimer's Special Care Program | the nine current records | Facility Information > Approved Services: Yes for Arbor Terrace Glenview, Artis Wilmette, Carrington, Celebrate Niles, Emerald Place, Montclair, Vi at the Glen; No for Lincolnwood Place, Wellshire | same |
| C6 | Memory care is not a separate license; the record says whether there is an Alzheimer's Special Care Program | Illinois AL/SH licensing | Lookup offers one AL/SH facility type; record field "Alzheimer's Special Care Program"; plan: residents "in both assisted living and memory care areas" under the one licensure program | same |
| C7 | One facility type for AL and shared housing; records do not say which | the lookup | Lookup type list: "Assisted Living/Shared Housing Establishment" only; no AL-vs-SH field on the rendered records | same |
| C8 | Arbor Terrace Glenview, Carrington, Emerald Place appear twice with different licensees after a change of ownership; newest license start used | those three | Older records show status "Inactive - CHOW"; newest start dates 09/01/2026, 09/29/2026, 05/01/2026 are the ones used | same |
| C9 | Arbor Terrace Glenview: 4700 W Lake Avenue; 4700 W Lake Ave Opco LLC; expires 29 Dec 2026; 59/0/24/0; ASCP Yes | this record | Record a1wcs00000PpQtJ: same (license 09/01/2026-12/29/2026, status Probationary, not shown on page, uniformly for all rows) | same |
| C10 | Artis Senior Living of Wilmette: 335 Ridge Road; Artis Senior Living of Wilmette, LLC; 6 Feb 2027; 64 Alz; Yes | this record | same (other unit fields empty) | same |
| C11 | Carrington at Lincolnwood: 3501 Northeast Parkway; TREA SRG Carrington at Lincolnwood Owner LLC; 26 Jan 2027; 88/0/44/251; Yes | this record | same (status Probationary, not shown) | same |
| C12 | Celebrate Senior Living of Niles: 7000 N Newark Avenue; Elevate Saint Andrew LLC; 31 Jul 2027; 39/0/20/0; Yes | this record | same | same |
| C13 | Emerald Place: 1879 Chestnut Avenue; Glenview 1879 LLC; 30 Apr 2027; 0/0/66/0; Yes | this record | same | same |
| C14 | Lincolnwood Place: 7000 N McCormick Blvd; GA HC REIT II Lincolnwood TRS Sub, LLC; 29 Mar 2027; 45 permanent, 40 floating; No | this record | same (record capitalises the licensee; not a quotation) | same |
| C15 | Montclair Senior Living & Memory Care, LLC: 5520 Lincoln Ave; same licensee; 18 Aug 2027; 42/0/44/0; Yes | this record | same | same |
| C16 | Vi at the Glen: 2401 Indigo Lane; CC Lake LLC; 18 Nov 2027; 23 permanent, 13 Alz; Yes | this record | same | same |
| C17 | Wellshire Morton Grove: 8415 Waukegan Road; Wellshire Morton Grove; 24 Jun 2027; 45 permanent; No | this record | same | same |
| C18 | "This guide could not find an explanation of those field names on IDPH's pages" | IDPH pages | No help text on the unit fields in the lookup; none on the IDPH Assisted Living page; the plan PDF has no "floating". (ILGA, where 77 IAC 295 sits, did not answer from here; the sentence claims only IDPH's pages) | same |
| C19 | Prices are not on the state's record | the lookup | No price field on any tab | same |
| C20 | How to read a record: choose the facility type, open the record; tabs for the facility, its license and its surveys, where the survey reports are | a family using the lookup | Lookup: Search, then "View Details"; tabs Facility Information, Ownership Information, Surveys, License Information; Surveys tab shows "View 2567" links for some surveys only | same (see Recommended additions) |
| C21 | Lookup is the current record; a license date can change, check before relying | the lookup | consistent with annual renewal and the two Probationary licenses | same |

## Required corrections

None. The one quotation is word-for-word and used within its scope (IDPH-licensed assisted living and shared housing establishments in Illinois); every figure, date, licensee, unit count and program flag matches the lookup as it reads today; every link resolves against main (internal guides, /#tour, /#assessment, /#paying-nav and _dist/privacy.html present on main; the four cited external pages return 200; the canonical URL 404s only because the page is unpublished).

## Recommended additions (Improve; not a bar to publish-ready)

1. Supportive Living sites are not on this lookup. Source: HFS Supportive Living Program Resident Fact Sheet, "Exceptions:": "Certified providers are exempt from: Nursing Home Care Act / Health Facilities Planning Act / Assisted Living and Shared Housing Act". Scope: Illinois SLP providers. Why: a family whose parent will need Medicaid, or who reads "none in Skokie", should know that SLP settings are listed by HFS (Locate a SLF / SLF Listed by County), not on IDPH's lookup. Suggested sentence in the "Who pays" paragraph: "Supportive Living settings are certified by HFS and are exempt from the Assisted Living and Shared Housing Act, so they are not on this IDPH list; HFS lists them by county." Add who SLP serves in the same sentence or the next, from the same page, "What:": "offers older persons (65 +) or persons with physical disabilities (ages 22-64) services to remain in a community setting."
2. Survey reports are posted for some surveys, not all. Source: IDPH Facility Lookup, Surveys tab (e.g. Wellshire Morton Grove: "View 2567" shown on annual licensure surveys, none on two complaint investigations). Scope: AL/SH records on the lookup. Suggested wording: "...and its surveys, where a report (form 2567) is posted for some surveys". Optionally name the Ownership Information tab, where the licensee is shown.

Quotations checked: 1. Claims scope-checked: 22. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSbEBdSLwMaLHKhbv9o
Corrections applied: drafts 19af380, 2026-12-17, cse_014eaiSbEBdSLwMaLHKhbv9o

## Reader check 2026-12-17

Independent reader, drafts 19af380, clone /tmp/reader-licensed-assisted-living-near-evanston-idph-list; no file of the repository changed, nothing committed or pushed. quotecheck: 2 quotations, 2 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 4 cited pages, 0 unreadable. HFS Resident Fact Sheet, its "SLF Listed by County" page (200) and IDPH Assisted Living page fetched today; IDPH Facility Lookup opened today in headless Chrome (Wellshire Morton Grove record, all four tabs read).

- "...the Supportive Living Program, which HFS's fact sheet says "offers older persons (65 +) or persons with physical disabilities (ages 22-64) services to remain in a community setting."" | HFS Resident Fact Sheet, "What:": "Affordable assisted living model administered by the Department of Healthcare and Family Services (HFS) that offers older persons (65 +) or persons with physical disabilities (ages 22-64) services to remain in a community setting." | same scope (Illinois SLP, HFS; FOUND word for word)
- "The same fact sheet says certified providers are exempt from the Assisted Living and Shared Housing Act, the act IDPH's assisted living page lists under its laws and rules, so Supportive Living settings are not among the establishments above; HFS lists them by county." | HFS Resident Fact Sheet, "Exceptions:": "Certified providers are exempt from: Nursing Home Care Act / Health Facilities Planning Act / Assisted Living and Shared Housing Act"; IDPH Assisted Living page, "Laws & Rules": "Assisted Living and Shared Housing - 295 Administrative Code / Assisted Living and Shared Housing Act"; HFS SLF nav: "SLF Listed by County" (/medicalprograms/slf/table.html, 200) | same scope (Illinois SLP certified providers vs IDPH AL/SH licensure)
- "...open the establishment's record: it has tabs for the facility, its ownership, its license and its surveys, where a report (form 2567) is posted for some surveys." | IDPH Facility Lookup, record page tabs: "Facility Information / Ownership Information / Surveys / License Information"; Surveys tab (Wellshire Morton Grove): "View 2567" on the 06/18/2026 and 07/22/2025 surveys, none on the 02/28/2026 and 12/26/2024 "30D COI = Complaint Original Investigation" surveys | same scope (AL/SH records on the lookup)
- Links: no link added or changed by 19af380; the internal guides linked in the changed paragraphs (illinois-supportive-living-program, check-illinois-inspection-records, illinois-care-facility-complaint) exist on main.
Corrections verified
Corrections verified: 2026-12-17, agent in cse_014eaiSbEBdSLwMaLHKhbv9o
