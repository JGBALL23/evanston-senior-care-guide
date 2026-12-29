# Reader review: town-record-pages-591

Pages: the 8 town pages /senior-living-<town>/ (Deerfield, Glenview, Highland Park, Lake Bluff, Lincolnwood, Morton Grove, Northbrook, Wilmette) and the 16 record pages /senior-living-<town>/<place>/, built by tools/build_towns.py from data/town-records.json, at commit cab68a1 on claude/town-record-pages-20261228. I read them in a fresh clone at /tmp/reader-town-record-pages-591. I changed no repository file, committed nothing and contacted no one. The administrator's name is not copied here, and none of the pages carries it.

Reader: independent reader, 28 December 2026.

## How I read

- **IDPH Facility Lookup** (https://llcs.dph.illinois.gov/s/facility-lookup), read 28 Dec 2026 with headless Chromium (Playwright).
  - Facility type Assisted Living/Shared Housing Establishment, Search with no name: 657 rows. I opened each record by its position in the paged list (Next Page, then View Details at row i mod 10) and read all four tabs: Facility Information, Ownership, Surveys, License.
  - I opened 24 positions. These were the 16 current entries, the earlier holders' entries (Arbor Terrace Glenview and Arbor Terrace Highland Park, Carrington, Emerald Place, North Shore Place, Sheridan at Green Oaks, Brookdale Northbrook) and Encore at the Lodge (Northbrook, Closed).
  - I re-opened Northbrook Inn a second time.
  - Long Term Care Facility list: 3,850 rows. I opened the 19 active entries whose city is one of the eight towns, to check the sheltered care beds behind the town pages.
  - In the browser I also confirmed the lookup's interface: typing "Vi at" lists the names, and pressing Search with that part of a name answers "No Results!".
- **CMS Provider Information** (dataset 4pq5-n9py, processing date 2026-11-01) read through the data.cms.gov API. The dataset page answers 403 to curl and 200 in the browser.
- **Rule and statute pages** on ftp.ilga.gov (77 Ill. Adm. Code 295.800, 295.1050, 295.1070, 295.2050; 210 ILCS 9/32; 210 ILCS 45/1-124) and the CMS memo QSO-20-01-NH (PDF).
- **Starting prices:** each place's own price page that the record page links, read 28 Dec 2026 in the browser. The Montclair page answers 502 to the headless browser and 200 to curl, so I read it with curl.
- **quotecheck.py.**
  - `--site /tmp/reader-town-record-pages-591 --slug town-record-pages-591` prints "no built page at …/_dist/guides/town-record-pages-591/index.html" (`SUMMARY: town-record-pages-591 ?/? found`). These pages are not under /guides/.
  - I then ran it with `--all` on copies of the 24 built pages, in a scratch tree outside the repository: 0 quotations of four or more words. The only flagged items were short terms, all checked by hand below.
  - Pages it could not read, which I fetched myself:
    - montclairalmc.com/pricing/ and /contact/: 200 with curl.
    - data.cms.gov/provider-data/dataset/4pq5-n9py: 200 in the browser; values read through the API.
- **Links against main** (origin/main 34c66344): every internal href, checked against main's _dist tree plus the 24 new pages. Every outside href checked with curl, and in the browser for those that answered 403.

## Table

Results: "same" means the value or claim matches the source and is used in the source's scope. "SCOPE DEFECT" means the claim reaches beyond what the source covers.

### Quotations (all under four words; quotecheck lists them as short terms)

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "View 2567" is the State's report; "View 2567/POC" is the place's plan of correction | every record page, Surveys tab | IDPH lookup, Surveys tab: both labels appear on the records (for example Wellshire 07/22/2025, which shows both) | same, FOUND |
| Q2 | Pressing Search with part of a name answers "No Results!" | every record page, "Open a report yourself" | IDPH lookup: typed "Vi at", the list appeared; Search answered "No Results!" | same, FOUND |
| Q3 | "Nothing posted" | the guide's own label, defined on the page as "the record shows no document for that visit" | n/a (the guide's own term) | same |
| Q4 | Its page does not say "a month" (Weinberg, Modena, Lincolnwood Place, North Shore Place, Artis) | each place's linked price page | Own pages read 28 Dec 2026. None has "a month", "/month" or "per month" by a price. Artis has "a month" only in a family testimonial ("once a month" support group), not by a price | same, verified absent by a price |
| Q5 | Type-in names: "Weinberg", "Arbor Terrace G", "Emerald", "Vi at", "Arbor Terrace H", "Sunrise of H", "Modena", "Carrington", "Lincolnwood P", "Montclair", "Wellshire", "Axelson", "Inspirations", "North Shore Pl", "Northbrook Inn", "Artis" (16) | "Open a report yourself" | Each is the start of the record name in the IDPH list (positions 444, 623, 561, 477, 624, 35, 603, 640, 189, 524, 6, 227, 590, 606, 331, 105) | same, FOUND |
| Q6 | "Two entries carry this name: the current license and an earlier holder's" (Arbor Terrace Glenview, Arbor Terrace Highland Park, Carrington, Emerald Place, North Shore Place) | those 5 pages | IDPH list: two rows each (76/623, 112/624, 29/640, 431/561, 182/606). The earlier one is "Inactive - CHOW" | same |

### Record values (license, holder, name, address, units, program, last yearly inspection)

Each row was read on the current entry and compared field by field.

| # | Place (position) | Guide's values | Record, 28 Dec 2026 | Result |
|---|---|---|---|---|
| R1 | Weinberg Community (444) | Active 19 Jun 2026 to 18 Jun 2027; COUNCIL FOR JEWISH ELDERLY; 125 permanent, 40 Alzheimer's, floating and independent blank; Program Yes; last yearly 9 Jun 2026 | identical | same |
| R2 | Arbor Terrace Glenview (623) | Probationary 1 Sep 2026 to 29 Dec 2026; 4700 W Lake Ave Opco LLC; 59/0/24/0; Yes; 7 Nov 2025 | identical. Earlier entry 76 is Inactive - CHOW | same |
| R3 | Emerald Place (561) | Active 1 May 2026 to 30 Apr 2027; Glenview 1879 LLC; 0/0/66/0; Yes; 4 Jun 2025 | identical | same |
| R4 | Vi at The Glen (477) | Active 19 Nov 2026 to 18 Nov 2027; CC LAKE LLC; name "VI AT THE GLEN (Assisted Living)"; 23 permanent, 13 Alzheimer's, others blank; Yes; 1 Nov 2025 | identical | same |
| R5 | Arbor Terrace Highland Park (624) | Probationary 1 Sep 2026 to 29 Dec 2026; 1000 Central Ave Opco LLC; 64/0/22/0; Yes; 9 Jan 2025 | identical | same |
| R6 | Sunrise of Highland Park (35) | Active 20 Jul 2026 to 19 Jul 2027; SUNRISE HIGHLAND PARK SENIOR LIVING, LLC; 56 permanent, 19 Alzheimer's, others blank; Yes; 5 Mar 2026 | identical | same |
| R7 | Modena Green Oaks (603) | Active 27 Feb 2026 to 26 Feb 2027; TLREOF Chicago Operator LLC; 64/0/64/78; Yes; 29 Jul 2025 | identical (top license row). See recommended addition A2 | same |
| R8 | Carrington at Lincolnwood (640) | Probationary 29 Sep 2026 to 26 Jan 2027; TREA SRG Carrington at Lincolnwood Owner LLC; 88/0/44/251; Yes; 25 Nov 2025 | identical | same |
| R9 | Lincolnwood Place (189) | Active 30 Mar 2026 to 29 Mar 2027; GA HC REIT II LINCOLNWOOD TRS SUB,LLC; 45 permanent, 40 floating, others blank; No; 24 Feb 2026 | identical | same |
| R10 | Montclair (524) | Active 19 Aug 2026 to 18 Aug 2027; MONTCLAIR SENIOR LIVING & MEMORY CARE, LLC; 42/0/44/0; Yes; none since 1 Jan 2025 (town card: "none on the record") | identical. The Surveys tab lists no yearly inspection at all | same |
| R11 | Wellshire Morton Grove (6) | Active 25 Jun 2026 to 24 Jun 2027; WELLSHIRE MORTON GROVE; 45 permanent, others blank; No; 18 Jun 2026 | identical | same |
| R12 | Covenant / Axelson (227) | Active 30 Jul 2026 to 29 Jul 2027; COVENANT LIVING COMMUNITIES AND SERVICES; name AXELSON ASSISTED LIVING; 58 permanent, others blank; No; 7 Oct 2025 | identical | same |
| R13 | Inspirations of Northbrook (590) | Active 30 Sep 2026 to 29 Sep 2027; VOP Northbrook LLC; 44/26/0/0; No; 17 Jul 2025 | identical | same |
| R14 | North Shore Place (606) | Active 1 Feb 2026 to 31 Jan 2027; BlueStone North Shore OpCo LLC; 148/0/40/0; Yes; 27 Jan 2026 | identical | same |
| R15 | Northbrook Inn Memory Care (331) | Active 30 May 2026 to 29 May 2027; NORTHBROOK MEMORY CARE, LLC; 49 Alzheimer's, others blank; Yes; 1 May 2026 | identical | same |
| R16 | Artis Wilmette (105) | Active 7 Feb 2026 to 6 Feb 2027; ARTIS SENIOR LIVING OF WILMETTE, LLC; 64 Alzheimer's, others blank; Yes; none since 1 Jan 2025 (town card: 11 Mar 2024) | identical. The last annual on the record is 03/11/2024 | same |

### Visits since 1 January 2025

For each visit I compared the exit date, every survey type and every posted document. The total is 90 visits on 16 pages.

| # | Place | Visits on the page | Result |
|---|---|---|---|
| V1 | Weinberg | 6 | same |
| V2 | Arbor Terrace Glenview | 7 | same; includes the 2 Dec 2025 desk audit |
| V3 | Emerald Place | 11 | same; 20 Feb 2025 has no survey type |
| V4 | Vi at The Glen | 2 | same |
| V5 | Arbor Terrace Highland Park | 8 | same; both 18 Feb 2026 rows and both 9 Jan 2025 rows |
| V6 | Sunrise of Highland Park | 5 | same |
| V7 | Modena Green Oaks | 10 | same |
| V8 | Carrington | 6 | same |
| V9 | Lincolnwood Place | 9 | same |
| V10 | Montclair | 3 | same |
| V11 | Wellshire | 3 | same |
| V12 | Covenant / Axelson | 1 | same |
| V13 | Inspirations | 5 | same |
| V14 | North Shore Place | 9 | same |
| V15 | **Northbrook Inn, 1 May 2026** | page: "State report and the place's plan of correction" | **Correction C3.** The record (read twice) shows only "View 2567/POC" for survey CEIG11, exit 05/01/2026, with no "View 2567". The 2 Jul 2025 row is the same as the record |
| V16 | Artis Wilmette | 3 | same |

### Starting prices against each place's own linked page

| # | Place | Guide | Own page, 28 Dec 2026 | Result |
|---|---|---|---|---|
| P1 | Weinberg | AL from $7,875 (one bedroom); MC no price; page does not say "a month" | "One-Bedroom Starting at $7,875"; no memory care price | same |
| P2 | Arbor Terrace Glenview | AL $6,145 a month; MC $8,800 a month; early memory loss $7,040 | "Apartments starting at $6,145 / $7,040 (Bridges) / $8,800"; the page calls it "a month-to-month rental community" | same |
| P3 | Emerald Place | MC from $6,999 a month | "$6,999/month" | same |
| P4 | Vi at The Glen | AL and MC no price; IL entrance fee from $459,900 (one bedroom; 0%, 60% or 90% comes back); monthly fee not printed | Juniper 1 BR "Entrance fees starting at $459,900". "The return option you choose (0%, 60% or 90% at Vi at The Glen) determines what percentage of your entrance fee will be returned to your chosen beneficiary upon termination of your contract" | same; see A3 |
| P5 | Arbor Terrace Highland Park | AL $5,245 a month; MC $9,450 a month; early memory loss $6,130 | "Apartments starting at $5,245 / $6,130 / $9,450"; "paid as one monthly payment" | same |
| P6 | Sunrise of Highland Park | AL $4,900 a month (studio); MC $8,400 a month (shared suite; studio $10,300) | "$4,900+ Per Month", Studio; "Companion Suite $8,400+ Per Month"; "Studio $10,300+ Per Month" | same |
| P7 | Modena Green Oaks | AL $7,450 (one bedroom); MC $7,200 (shared room; studio $8,725); IL $6,100 (one bedroom) | AL Willow A 1 BR $7,450; MC Shared Bedroom $7,200 and Studio $8,725; IL Birch A 1 BR $6,100 | same |
| P8 | **Carrington** | AL $7,100 a month "(studio, care charges extra)"; MC $9,100 (shared studio; private $11,500); IL $4,875 "(studio; a one-time fee of the first month's rent)"; "One-time fee: $6,000 for assisted living and memory care" | Figures match. The page says "*Assisted Living Care Options and Rates Vary Based on Individual Needs \| Independent Living Community Service Fee: First Month's Rent \| Assisted Living & Memory Care Community Service Fee: $6,000." It does not say care is charged extra, and it does not say the fee is one-time | **Correction C6** |
| P9 | Lincolnwood Place | "rates starting at $3,800", kind not named | "Rates starting at $3,800*" under "Premium Floor Plans" | same |
| P10 | Montclair | AL $4,800 a month (studio; community fee $5,500); MC $7,700 a month (studio; community fee $5,500) | "Community Fee $5,500 … Studio $4,800 Per month"; MC "Community Fee $5,500 Studio $7,700 Per month" | same |
| P11 | Wellshire | AL no price printed | no $ figure | same |
| P12 | **Covenant / Axelson** | AL no price; "Independent living: an entrance fee and a monthly fee, no amount printed", linked as "The page with its independent living price" | The linked IL page has no "entrance", "fee" beside a price, "monthly" or any price. The AL page says "nor will you have to pay an entrance fee to enter one of the areas noted above" (Assisted Living, Skilled Nursing, Rehabilitation) | **Correction C4** |
| P13 | Inspirations | AL and IL no price | no $ figure | same |
| P14 | North Shore Place | "rates starting at $10,104", kind not named | "Rates starting at $10,104*" | same |
| P15 | Northbrook Inn | MC no price | no $ figure | same |
| P16 | Artis | MC from $10,995 (studio); page does not say "a month" | "STARTING AT Studio Suite $10,995.00" | same |

### Rules, figures and instructions

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| S1 | "Illinois calls for a visit to every assisted living place each year"; "the State makes an unannounced visit to every place each year" | IL assisted living | 77 IAC 295.1070(a), "Annual On-Site Review…": "an annual unannounced on-site visit at each assisted living and shared housing establishment" | same |
| S2 | "a place must report a serious incident within 24 hours" | IL assisted living | 295.2050(a)–(b): "serious" means harm or injury to a resident; report "within 24 hours after the occurrence" | same |
| S3 | Type 1, 2 and 3 definitions | IL assisted living | 295.1050 "Violations" | same (paraphrase faithful) |
| S4 | Floating license: the licensed units can move, and services may be given only in a licensed unit | Lincolnwood Place, Inspirations | 210 ILCS 9/32 | same |
| S5 | "Sheltered care … the law defines it as maintenance and personal care" | Lincolnwood Place, town cards | 210 ILCS 45/1-124: "'Sheltered care' means maintenance and personal care." | same; see A5 |
| S6 | Probationary license: issued after a change of ownership, 120 days, reviewed in the last 30 days, then a regular license if the place meets the rules | Arbor Terrace Glenview, Arbor Terrace Highland Park, Carrington | 295.800(a)(4), (b), (c) | same; see A1 for (d) |
| S7 | Vi and Lincolnwood Place nursing homes: rating 5 of 5; 47 and 40 certified beds; Medicare only; last standard health inspection 26 Jun 2025 and 21 Nov 2025; CCNs 146107 and 145786 | those two pages | CMS Provider Info, processing date 2026-11-01 | same |
| S8 | **"Care Compare puts a red icon with a white hand beside a nursing home cited for abuse."** | every nursing home, any abuse citation | QSO-20-01-NH, "Abuse Indicator". The icon is only for facilities (1) "cited for abuse where residents were found to be harmed (Scope/Severity of G or higher) on the most recent standard survey, or on a complaint survey within the past 12 months", or (2) cited for potential-harm abuse (D or higher) in that window and also in the previous one. The memo does not describe the icon's colour or shape | **SCOPE DEFECT, C1** |
| S9 | **Covenant: "Medicare's nursing home data of 1 November 2026 has no entry at this address."** | the community's nursing home | CMS Provider Info 2026-11-01 lists CCN 145527 BRANDEL HEALTH AND REHAB, 2155 Pfingsten Road, Northbrook: legal business name COVENANT HEALTH CARE CENTER, INC.; chain COVENANT LIVING; Medicare and Medicaid; 102 beds; overall rating 5; last standard health inspection 2026-07-02. IDPH LTC lists it as Active. An inactive "AXELSON MANOR" sits at 2195 Foxglove | **Correction C5** |
| S10 | "Nothing posted" means no document; it does not say what was found | all record pages | the IDPH Surveys tab shows no link when no document is posted | same |
| S11 | Open a report: type part of the name, choose from the list, do not press Search | all record pages | IDPH lookup behaviour, checked in the browser | same |

### Town pages

| # | Guide's claim | Guide's scope | Source's scope | Result |
|---|---|---|---|---|
| T1 | Deerfield, Glenview, Highland Park, Lake Bluff, Lincolnwood, Northbrook, Wilmette: "The N places the State licenses in <town> for assisted living or sheltered care" (1, 4, 2, 1, 2, 5, 1) | every licensed assisted living or sheltered care place in the town | IDPH AL list (657 rows; all active entries in these towns are on the pages; Encore at the Lodge is Closed; Sheridan and Brookdale are inactive). IDPH LTC list: sheltered care beds above 0 only at Belmont Village Glenview (182), Arden Courts Northbrook (56) and Lincolnwood Place (26) | same (7 rows) |
| T2 | **Morton Grove: "The 2 places the State licenses in Morton Grove for assisted living or sheltered care"**; title "Every Licensed Place" | every place licensed in Morton Grove for AL or sheltered care | IDPH LTC: BELLA TERRA MORTON GROVE, 8425 Waukegan Road, Active: Sheltered Care Capacity 2, Skilled Nursing Capacity 211, Total Licensed Beds 213. The page leaves it out | **SCOPE DEFECT, C2** |
| T3 | Belmont Village Glenview card: sheltered care, Unrestricted, 29 Dec 2024 to 28 Dec 2026, next 29 Dec 2026 to 31 Dec 2027; 182 beds; Program Yes; last yearly 3 Oct 2024 | Glenview page | IDPH LTC entry 84 | same |
| T4 | Arden Courts (Northbrook) card: Unrestricted, 1 Oct 2026 to 30 Sep 2027; 56 beds; Yes; last yearly 23 Feb 2023 | Northbrook page | IDPH LTC entry 192 (last "Annual Lic. Only", exit 02/23/2023) | same |
| T5 | AL cards: license, units, program, last yearly inspection | town pages | same values as R1–R16 | same |
| T6 | "See every licensed place that fits, in 17 towns" | /help/ | /help/ (this branch) names 10 towns with places and 7 with none | same |
| T7 | "A starting price is not the total cost. It is the lowest price a place prints, usually for its smallest apartment and often before care." | all pages | the site's own definition; consistent with P1–P16 | same |

### Links

| # | Check | Result |
|---|---|---|
| L1 | **Internal links against main (34c66344)** | **Correction C7.** /help/ and /senior-living-prices/ (on all 24 pages) are not in main's _dist and answer 404 on the live site. They come from earlier commits of this branch stack (6b8a6449, 4adea5f5, b8bdc683…). Every other internal link exists on main: /guides/, /guides/check-illinois-inspection-records/, /downloads/senior-living-tour-checklist.pdf, /sourcing/, /privacy.html and the new pages themselves |
| L2 | 41 outside links | All 200, except data.cms.gov dataset page (403 to curl, 200 in the browser) and arden-courts.org/communities/northbrook/ (403 to curl and to the headless browser). The second is the operator's own site (a script block, not a dead page); a person should open it by hand before publishing |

## Required corrections

**C1 (SCOPE DEFECT; Vi at The Glen and Lincolnwood Place, and Covenant if C5 adds a record)**

- Guide: "Care Compare puts a red icon with a white hand beside a nursing home cited for abuse. Look for it on every nursing home's record."
- Source, CMS QSO-20-01-NH, "Abuse Indicator": "we are adding an icon to highlight facilities that meet the following criteria: 1) Facilities cited for abuse where residents were found to be harmed (Scope/Severity of G or higher) on the most recent standard survey, or on a complaint survey within the past 12 months; or 2) Facilities cited for abuse where residents were found to be potentially harmed (Scope/Severity of D or higher) on the most recent standard survey or a complaint survey within the past 12 months, and on the previous (i.e., second most recent) standard survey or on a complaint survey in the prior 12 months".
- The icon's colour and shape are not in the cited source.
- Corrected sentence: "Care Compare marks with an abuse icon a nursing home cited for abuse that harmed a resident on its latest standard inspection or a complaint inspection in the past year, or cited for abuse that could have caused harm in both of the last two such periods. A home without the icon may still have a lesser abuse citation, so read its inspection results." If the red-and-white-hand description is kept, cite a Medicare.gov page that describes it.

**C2 (SCOPE DEFECT; /senior-living-morton-grove/)**

- Guide: "The 2 places the State licenses in Morton Grove for assisted living or sheltered care, in alphabetical order…". The title says "Every Licensed Place".
- Source, IDPH Facility Lookup, Long Term Care Facility, BELLA TERRA MORTON GROVE, 8425 Waukegan Road, Facility Information: "Sheltered Care Capacity 2 … Skilled Nursing Capacity 211 … Total Licensed Beds 213", status Active.
- Corrected sentence: "The 2 places the State licenses in Morton Grove for assisted living, in alphabetical order, each with the same facts from the State's record. Bella Terra Morton Grove, a nursing home at 8425 Waukegan Road, also holds a long term care license that includes 2 sheltered care beds." Alternatively, add a Bella Terra card like the Belmont and Arden cards. The builder's dek should change for every town to say what the set is, for example "licensed for assisted living, and the sheltered care places that /help/ lists", so that it stays true.

**C3 (/senior-living-northbrook/northbrook-inn-memory-care/; data/town-records.json)**

- Guide, row 1 May 2026: "State report and the place's plan of correction".
- Source, IDPH Facility Lookup, NORTHBROOK INN MEMORY CARE, Surveys tab: survey CEIG11, exit 05/01/2026, "Annual Lic. Only = Annual Licensure Only Survey", "View 2567/POC". There is no "View 2567". Read twice on 28 Dec 2026.
- Corrected row: "1 May 2026 · Yearly licensing inspection · The place's plan of correction". In the data, set posted to ["plan"].

**C4 (/senior-living-northbrook/covenant-living-of-northbrook/; data/printed-prices.json "entrance": true)**

- Guide: "Independent living: an entrance fee and a monthly fee, no amount printed", with the link "The page with its independent living price".
- Source: https://www.covlivingnorthbrook.org/independent-living-seniors-northbrook-il/ (read 28 Dec 2026) names no entrance fee, no monthly fee and no price. Its only "fee" is in "you might be surprised — it can be more affordable than you think".
- Corrected line: "Independent living: no price printed". Link text: "The page with its independent living homes". If an entrance fee is meant, cite the Covenant page that says so.

**C5 (/senior-living-northbrook/covenant-living-of-northbrook/, "The nursing home at the same community")**

- Guide: "Medicare's nursing home data of 1 November 2026 has no entry at this address."
- Source: CMS Provider Information, processing date 2026-11-01, CCN 145527, "BRANDEL HEALTH AND REHAB", 2155 PFINGSTEN ROAD, NORTHBROOK. Legal business name "COVENANT HEALTH CARE CENTER, INC.", chain "COVENANT LIVING", provider type "Medicare and Medicaid", 102 certified beds, overall rating 5, standard health inspection date 2026-07-02. IDPH LTC also lists BRANDEL HEALTH AND REHAB, Active, 102 beds. Covenant's own site offers "Skilled Nursing" at the community and names no other nursing home.
- Corrected text: "Medicare lists Covenant Living's Northbrook nursing home under another address: Brandel Health and Rehab, 2155 Pfingsten Road. Medicare's overall rating: 5 of 5. 102 certified beds, Medicare and Medicaid. Last standard health inspection: 2 July 2026." Add a link to https://www.medicare.gov/care-compare/details/nursing-home/145527, followed by the C1 sentence. Before publishing, a person confirms with Covenant that Brandel is its on-site nursing home.

**C6 (/senior-living-lincolnwood/carrington-at-lincolnwood/; data/printed-prices.json notes)**

- Guide:
  - "Assisted living: from $7,100 a month (studio, care charges extra)"
  - "Independent living: from $4,875 a month (studio; a one-time fee of the first month's rent)"
  - "One-time fee: $6,000 for assisted living and memory care"
- Source (floor-plans-and-pricing, read 28 Dec 2026): "*Assisted Living Care Options and Rates Vary Based on Individual Needs | Independent Living Community Service Fee: First Month's Rent | Assisted Living & Memory Care Community Service Fee: $6,000."
- Corrected lines:
  - "Assisted living: from $7,100 a month (studio; its page adds that care options and rates vary with each person's needs)"
  - "Independent living: from $4,875 a month (studio; a community service fee of the first month's rent)"
  - "Community service fee: $6,000 for assisted living and memory care"

**C7 (all 24 pages; links against main)**

- /help/ and /senior-living-prices/ are not on main (origin/main 34c66344 _dist has neither) and answer 404 on the live site.
- These pages may publish only together with, or after, the pages that add /help/ and /senior-living-prices/. If they publish alone, remove those links.

## Recommended additions (not defects; apply as Improve and verify in a later session)

**A1 (Arbor Terrace Glenview, Arbor Terrace Highland Park, Carrington)**

- 77 IAC 295.800(d), "Probationary License": "If the Department finds that the establishment does not meet the requirements for licensure but has made substantial progress toward meeting those requirements, the license may be renewed once for a second probationary license for a period not to exceed 120 days from the expiration date of the initial probationary license."
- Scope: any probationary license in Illinois assisted living.
- Both Arbor Terrace licenses end 29 December 2026, so a family reading in the next weeks should know that the next license may be a regular one or a second probationary one. Suggest: "If the State finds the place does not yet meet the rules but has made substantial progress, it may issue one more probationary license of up to 120 days. Check which kind follows this one."

**A2 (Modena Green Oaks, Inspirations of Northbrook, Emerald Place, North Shore Place)**

- The same rule as the Arbor and Carrington pages, applied to every place: the record shows a new holder and probationary licenses, but these pages do not say so.
- IDPH License tab:
  - Modena: Probationary 02/27/2026 to 06/26/2026, then Probationary 06/26/2026 to 10/23/2026. The earlier entry is SHERIDAN AT GREEN OAKS, Inactive.
  - Inspirations: Probationary 10/01/2025 to 03/28/2026, then 03/28/2026 to 07/25/2026. The earlier entry is BROOKDALE NORTHBROOK, Inactive - CHOW.
  - Emerald Place: Probationary 05/01/2025 to 08/29/2025. The earlier entry is Inactive - CHOW, licensee ANTHEM GLENVIEW MANAGEMENT LLC.
  - North Shore Place: Probationary 02/01/2026 to 05/31/2026. The earlier entry is Inactive - CHOW, licensee BMSH I NORTHBROOK IL LLC.
- Suggest the Carrington sentence on each page: "The visits below that ended before <date> were made under the earlier holder." For Modena and Inspirations, also say that the State issued a second probationary license (295.800(d)).

**A3 (Vi at The Glen)**

- Own page, "How Our Pricing Works": "plus the cost of assisted living, memory support and skilled nursing rolled into your contract", and "Those fees will not increase if you need to transition into our supportive or skilled care environments".
- Scope: residents who move in under Vi's entrance-fee contract.
- "Assisted living: no price printed" is right for someone moving straight into assisted living. Add, in the same line, that for an entrance-fee resident the page says assisted living and memory support are included in the contract.

**A4 (Montclair record page)**

- "The record lists no yearly inspection since 1 January 2025, so ask when the last one was."
- The record's Surveys tab lists no yearly inspection at all, and the town card already says "none on the record". Suggest: "The record lists no yearly inspection at all, so ask when the last one was."

**A5 (Lincolnwood Place)**

- IDPH LTC entry LINCOLNWOOD PLACE, 7000 N McCormick Boulevard: "Sheltered Care Capacity 26", Total Licensed Beds 66, Unrestricted to 31 Jan 2027, next license 1 Feb 2027 to 31 Jan 2028.
- Scope: this campus's long term care license.
- The page says sheltered care is "another kind of State license" without saying this place holds one. Suggest: "Its long term care license covers 26 sheltered care beds and 40 nursing beds."

Quotations checked: 21. Claims scope-checked: 73. Scope defects: 2. Corrections required: 7.

Verdict: publish-ready after corrections: the record values on all 16 pages and all 90 visits since 1 January 2025 match the State's lookup except one posted document (C3). Two scope defects (C1 abuse icon, C2 Morton Grove completeness), two unsupported price wordings (C4, C6), one "no entry" sentence that Medicare's data contradicts (C5) and the link dependency on /help/ and /senior-living-prices/ (C7) must be corrected first.

Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3
Corrections applied: C1, C4, C6 on claude/record-prices-20261228 a497b6c and 6a7f73c (also on #590, and the abuse icon sentence on the live Evanston list); C2, C3, C5 on claude/town-record-pages-20261228 f22654a; 28 Dec 2026, cse_014eaiSbXJGWfE9fgJPgjFk3. C7 waits for #581. Recommended additions not applied.

## Reader check 2026-12-28

Independent reader, a fresh clone at /tmp/reader-town-record-pages-591-v (claude/town-record-pages-20261228 at f22654a, which contains a497b6c and 6a7f73c). I changed no repository file, committed nothing and contacted no one. quotecheck.py `--slug town-record-pages-591` again found no built page under /guides/. I then ran it with `--all` on copies of the 18 changed built pages in a scratch tree: 0 quotations of four or more words on the changed sentences. The only flags were short terms already checked, plus two unchanged Evanston list quotations. I fetched both myself: "Life Plan Community for those 62 and better" is on thematherevanston.com/, and "A 62+ Adult Community" is on presbyterianliving.org/our-locations/ten-twenty-grove/ (in the browser; curl gets 403). Both FOUND. I read the IDPH Facility Lookup on 28 Dec 2026 in headless Chromium: facility type, Cook and Lake counties, Search, then paging the list. I opened all 20 Long Term Care entries in the eight towns and Northbrook Inn Memory Care. I read Medicare.gov in the browser, CMS Provider Information (processing date 2026-11-01) through the API, the CMS memo QSO-20-01-NH (PDF), and the Carrington and Covenant pages.

- **Record pages: the abuse icon sentence** (The Mather, Three Crowns Park, Westminster Place, Vi at The Glen, Lincolnwood Place; tools/build_records.py). The sentence: "Care Compare puts an abuse icon beside a nursing home cited for abuse that harmed a resident, on its latest standard inspection or a complaint inspection in the past 12 months, or cited for abuse that could have harmed residents both in the past 12 months and in the 12 months before."
  - Source 1, QSO-20-01-NH, "Abuse Indicator": "1) Facilities cited for abuse where residents were found to be harmed (Scope/Severity of G or higher) on the most recent standard survey, or on a complaint survey within the past 12 months; or 2) … potentially harmed (Scope/Severity of D or higher) on the most recent standard survey or a complaint survey within the past 12 months, and on the previous (i.e., second most recent) standard survey or on a complaint survey in the prior 12 months".
  - Source 2, Medicare.gov "Preventing abuse in nursing homes", read today: "When you browse facilities, you'll see this icon by facilities that have been recently cited for resident harm or potential harm for abuse or neglect."
  - Still wrong, in two ways. The second criterion drops "the most recent standard survey … and the previous standard survey", which can be older than 12 months. The sentence also says "abuse" where Medicare.gov's page as it reads today says "abuse or neglect".
  - Corrected sentence: "Care Compare puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed a resident or could have harmed residents. Under CMS's rule (memo QSO-20-01-NH), that means harm found on its latest standard inspection or a complaint inspection in the past 12 months, or possible harm found both on its latest standard inspection or a complaint inspection in the past 12 months and on the one before it or a complaint inspection in the 12 months before that."
- **Evanston list: the abuse icon sentence** (/senior-living-evanston/; tools/build_hub.py; also on the live page). The sentence: "Care Compare also puts an abuse icon beside a nursing home cited for abuse that harmed a resident in the past 12 months, or that could have harmed residents in each of the past two years".
  - Source: the same two sources as above.
  - Still wrong. The first criterion drops "on the most recent standard survey", so a home cited with harm on a standard inspection 13 to 15 months ago carries the icon even though this sentence says it would not. "Abuse" should read "abuse or neglect", as Medicare.gov says.
  - Corrected sentence: "Care Compare also puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed a resident (on its latest standard inspection, or a complaint inspection in the past 12 months), or that could have harmed residents on each of its last two inspections or 12-month periods: look for it on every record."
- **Covenant Living of Northbrook, independent living** (record page and /senior-living-prices/): "Independent living: no price printed".
  - Source: covlivingnorthbrook.org/independent-living-seniors-northbrook-il/, read today in the browser (curl gets 403). It has no $ figure, no "entrance" and no "monthly". The AL page says "nor will you have to pay an entrance fee" for the areas it names.
  - Same scope (C4 verified).
- **Covenant Living of Northbrook, nursing home**: "It has a separate State license and its own entry in the State's lookup. Ask the community for its nursing home's name, so you can open its record on Medicare Care Compare."
  - Source: IDPH LTC "BRANDEL HEALTH AND REHAB, 2155 PFINGSTEN ROAD, NORTHBROOK", Active, Skilled Nursing Capacity 102. CMS Provider Information, CCN 145527: legal business name "COVENANT HEALTH CARE CENTER, INC.", chain "COVENANT LIVING", overall rating 5, standard inspection 2026-07-02.
  - Same scope; nothing in it is untrue (C5 verified).
  - Recommended addition (Improve): name Brandel Health and Rehab with its Care Compare link and the corrected abuse icon sentence, once Covenant confirms that Brandel is its on-site nursing home.
- **Carrington at Lincolnwood, assisted living** (record page, /senior-living-prices/, data/help-places.json, netlify/functions/help-places.mjs, the /help/ answer): "Assisted living: from $7,100 a month (studio; care options and rates vary based on individual needs)".
  - Source: srgseniorliving.com/lincolnwood-il-carrington/floor-plans-and-pricing/, read today: "Murphy – From $7,100/mo.* Assisted Living Studio" and "*Assisted Living Care Options and Rates Vary Based on Individual Needs".
  - Same scope; this is a paraphrase, with no quotation marks.
- **Carrington at Lincolnwood, the fee line** (record page, /senior-living-prices/): "Community service fee: $6,000 for assisted living and memory care".
  - Source, the same page: "Assisted Living & Memory Care Community Service Fee: $6,000."
  - Same scope.
- **The /help/ answer** (netlify/functions/help-answer.mjs priceWords): "a community service fee of $6,000". It comes after the assisted living and memory care lines.
  - Source: the same sentence on the same page. Carrington is the only place with a fee in data/help-places.json.
  - Same scope.
- **Carrington at Lincolnwood, independent living** (record page and /senior-living-prices/; data/printed-prices.json note): "Independent living: from $4,875 a month (studio; a one-time fee of the first month's rent)".
  - Source, the same page: "Independent Living Community Service Fee: First Month's Rent".
  - Still wrong. C6 required this line as well, and none of the three commits changed it. The page does not say "one-time".
  - Corrected line: "Independent living: from $4,875 a month (studio; a community service fee of the first month's rent)".
- **Town page deks, all eight** (tools/build_towns.py): "The N places in <town> that the State licenses for assisted living, or for sheltered care alone, … A nursing home can also hold sheltered care beds; nursing homes are not listed here."
  - Source: the IDPH Long Term Care list for the eight towns (20 entries, read today), Facility Information.
    - Sheltered care with no other beds: only BELMONT VILLAGE GLENVIEW (Sheltered 182, Skilled 0) and ARDEN COURTS (NORTHBROOK) (Sheltered 56, Skilled 0).
    - Sheltered care beds inside a nursing home: BELLA TERRA MORTON GROVE (Sheltered 2, Skilled 211) and LINCOLNWOOD PLACE (Sheltered 26, Skilled 40; it is listed through its assisted living license).
    - Every other entry has no sheltered care beds.
  - The counts 1, 4, 2, 1, 2, 2, 5, 1 hold. Same scope (C2 verified).
- **Northbrook Inn Memory Care, row of 1 May 2026**: "1 May 2026 · Yearly licensing inspection · The place's plan of correction".
  - Source: IDPH lookup, Surveys tab, read today: "Survey ID # CEIG11 … 05/01/2026 … Annual Lic. Only = Annual Licensure Only Survey … View 2567/POC". There is no "View 2567".
  - Same scope (C3 verified).
- **Links against main** (origin/main 34c66344): /help/, /senior-living-prices/ and the town pages are still not on main. C7 is still open: these pages publish only together with, or after, #581. The changed sentences add no new links.

Reopened: the abuse icon sentence on the record pages and on the Evanston list does not match its sources (it says abuse where Medicare.gov's page today says "abuse or neglect"; the Evanston list drops "the most recent standard survey" and the record pages drop it from the second criterion), and Carrington's independent living line still says "a one-time fee of the first month's rent" where its page says "Independent Living Community Service Fee: First Month's Rent" (part of C6 not applied); C7 still waits for #581.

Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3
Corrections applied: claude/record-prices-20261228 abce356 (the reader's corrected abuse icon sentences word for word, Medicare.gov Preventing abuse page cited on the record pages; Carrington independent living fee), merged into claude/town-record-pages-20261228 227db7f; 28 Dec 2026, cse_014eaiSbXJGWfE9fgJPgjFk3.

## Reader check 2026-12-28 (second)

Independent reader, a fresh clone at /tmp/reader-town-record-pages-591-w (claude/record-prices-20261228 at abce356; also checked the Carrington record page on claude/town-record-pages-20261228 at 227db7f). I changed no repository file, committed nothing and contacted no one. quotecheck.py `--slug town-record-pages-591-w` found no built page under /guides/; run with `--all` on copies of the five changed built pages, it found 0 quotations of four or more words in the changed sentences (the only flags were the two unchanged Evanston list quotations already verified FOUND, and short terms). I read today: the CMS memo QSO-20-01-NH (PDF, pages 1-2), Medicare.gov "Preventing abuse in nursing homes" (the page's own text, from its Care Compare app bundle, since the page renders in script), and srgseniorliving.com/lincolnwood-il-carrington/floor-plans-and-pricing/.

- Record pages (The Mather, Three Crowns Park, Westminster Place; tools/build_records.py), the abuse icon sentence: "Care Compare puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed a resident or could have harmed residents. Under CMS's rule (memo QSO-20-01-NH), that means harm found on its latest standard inspection or a complaint inspection in the past 12 months, or possible harm found both on its latest standard inspection or a complaint inspection in the past 12 months and on the one before it or a complaint inspection in the 12 months before that." Sources: Medicare.gov, Preventing abuse in nursing homes, first paragraph: "When you browse facilities, you'll see this icon by facilities that have been recently cited for resident harm or potential harm for abuse or neglect." QSO-20-01-NH, "Adding an 'abuse icon' to facilities cited for abuse": "1) ... harmed (Scope/Severity of G or higher) on the most recent standard survey, or on a complaint survey within the past 12 months; or 2) ... potentially harmed (Scope/Severity of D or higher) on the most recent standard survey or a complaint survey within the past 12 months, and on the previous (i.e., second most recent) standard survey or on a complaint survey in the prior 12 months (i.e., from 24 months ago to 12 months ago)". Same scope (nursing homes on Care Compare; both criteria complete).
- Record pages, the new source line: "Medicare.gov, Preventing abuse in nursing homes" linking https://www.medicare.gov/care-compare/resources/nursing-home/preventing-abuse. The link answers 200 and is that page (heading "Preventing abuse in nursing homes"; the sentence above is on it). Same scope.
- Evanston list (/senior-living-evanston/; tools/build_hub.py), the abuse icon sentence: "Care Compare also puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed a resident (on its latest standard inspection, or a complaint inspection in the past 12 months), or that could have harmed residents on each of its last two inspections or 12-month periods: look for it on every record." Sources: the same two sentences above. Still wrong, in two ways. (1) "on each of its last two inspections or 12-month periods" is not the memo's second criterion: two complaint inspections both in the past 12 months would be "its last two inspections" but do not meet it, and the memo's mixed case (latest standard inspection plus a complaint inspection 12 to 24 months ago) is in neither reading. (2) The Evanston list cites neither Medicare.gov's Preventing abuse page nor QSO-20-01-NH, so the rule it states has no source on the page. Corrected sentence: "Care Compare also puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed a resident (on its latest standard inspection, or a complaint inspection in the past 12 months), or that could have harmed residents both on its latest standard inspection or a complaint inspection in the past 12 months and on the standard inspection before it or a complaint inspection in the 12 months before that: look for it on every record." Add to the Evanston list's sources the two lines the record pages carry: "Medicare.gov, Preventing abuse in nursing homes" and "CMS, the consumer alert icon for abuse citations" (QSO-20-01-NH).
- Carrington at Lincolnwood, independent living (data/printed-prices.json note; /senior-living-prices/ and /senior-living-lincolnwood/carrington-at-lincolnwood/ both print it): "Independent living: from $4,875 a month (studio; a community service fee of the first month's rent)". Source, the same page today: "Sullivan – From $4,875/mo. Independent Living Studio / One Bathroom 500 sq. ft." and "Independent Living Community Service Fee: First Month's Rent". Same scope (C6 verified); a paraphrase, no quotation marks.
- Links against main (origin/main): the changed sentences add one external link (above, valid) and no internal link. C7 is still open: /help/, /senior-living-prices/ and the town pages are not on main, so these pages publish only with or after #581.

Reopened: the Evanston list's abuse icon sentence misstates the second criterion ("on each of its last two inspections or 12-month periods" is not QSO-20-01-NH's "most recent standard survey or a complaint survey within the past 12 months, and ... the previous standard survey or ... a complaint survey in the prior 12 months") and the list cites no source for it; use the corrected sentence above and add the Medicare.gov and QSO-20-01-NH source lines. The record pages' sentence, the new Medicare.gov source line and Carrington's independent living line are verified; C7 still waits for #581.

Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3
Corrections applied: claude/record-prices-20261228 5dda3db (the Evanston list's sentence no longer restates the tests; two source lines), merged into claude/town-record-pages-20261228 6804984; 28 Dec 2026.

## Reader check 2026-12-28 (third)

Independent reader, a fresh clone at /tmp/reader-town-record-pages-591-x (claude/record-prices-20261228 at 5dda3db). I changed no repository file, committed nothing, pushed nothing and contacted no one. quotecheck.py `--slug town-record-pages-591` found no built page under /guides/. Run on a scratch copy of the built Evanston list, it found 2 quotations, both in unchanged sentences, both NOT FOUND because the two cited pages could not be read by curl. Earlier checks had already found both by hand on those pages: "Life Plan Community for those 62 and better" and "A 62+ Adult Community". The changed sentence holds no quotation. A rebuild of tools/build_hub.py in a scratch copy reproduces the committed HTML byte for byte, and _dist/ and the root copy are identical. I read these today:
- CMS memo QSO-20-01-NH (PDF, 7 Oct 2019; the URL answers 200 after a lower-case redirect).
- Medicare.gov "Preventing abuse in nursing homes". The URL answers 200. Its text comes from the Care Compare app bundle /care-compare/react/app.BYuF0P0L2.js, because the page renders in script.

- Evanston list (/senior-living-evanston/; tools/build_hub.py INTRO_CARDS["nursing"]), the sentence: "Care Compare also puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed a resident or could have harmed residents; CMS's memo QSO-20-01-NH sets which citations count. Look for it on every record."
  - Source 1, Medicare.gov, Preventing abuse in nursing homes, first paragraph: "When you browse facilities, you'll see this icon <icon></icon> by facilities that have been recently cited for resident harm or potential harm for abuse or neglect."
  - Source 2, QSO-20-01-NH, "Adding an 'abuse icon' to facilities cited for abuse". It covers "abuse (including neglect and exploitation)", and its criteria are: "1) Facilities cited for abuse where residents were found to be harmed (Scope/Severity of G or higher) on the most recent standard survey, or on a complaint survey within the past 12 months; or 2) ... potentially harmed (Scope/Severity of D or higher) on the most recent standard survey or a complaint survey within the past 12 months, and on the previous (i.e., second most recent) standard survey or on a complaint survey in the prior 12 months".
  - Same scope. The sentence and Medicare.gov cover the same thing: nursing homes on Care Compare, the icon, recent harm or potential harm, abuse or neglect. It no longer restates the memo's tests, so nothing in them is misstated. It names the memo as the rule, which the memo is.
  - The memo calls the site "Nursing Home Compare". That is Care Compare's former name, and Care Compare's own page today describes the same icon.
- Evanston list, new source line "Medicare.gov, Preventing abuse in nursing homes" linking https://www.medicare.gov/care-compare/resources/nursing-home/preventing-abuse. It answers 200, its title is "Preventing abuse in nursing homes", and the sentence above is on it. Same scope.
- Evanston list, new source line "CMS, memo QSO-20-01-NH: the consumer alert icon for abuse citations" linking https://www.cms.gov/Medicare/Provider-Enrollment-and-Certification/SurveyCertificationGenInfo/Downloads/QSO-20-01-NH.pdf. It answers 200 and is that memo. Its subject is "Consumer Alerts added to the Nursing Home Compare website and the Five Star Quality Rating System", and its icon criteria are as quoted above. Same scope. The label paraphrases the memo and carries no quotation marks.
- Links against main (origin/main 34c66344): the changed sentence adds no internal link, and both new external links are valid. Main's live list still has the older sentence: "a red icon with a white hand beside a nursing home cited for abuse". C7 is unchanged: /help/ is still not on main.
- Recommended addition (Improve; not a defect). The list tells a family to look for the icon but not whom to call about suspected abuse. Medicare.gov, Preventing abuse in nursing homes, third paragraph, says: "If you feel that you, or someone you know, has been abused, please contact your state survey agency. If there is an emergency, including a suspected crime, you should call 911 or your local emergency number immediately." Its scope is any nursing home resident, or someone who knows one, in any state. For Evanston the state survey agency is the Illinois Department of Public Health, and a later session must check its complaint line before adding it.

Corrections verified
Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3. Corrections verified at 5dda3db (third check). All corrections of this packet are verified; open only C7 (publish with or after #581) and the recommended additions.
Additions applied: A1-A5 on claude/town-record-pages-20261228 8f03d30 (by field: holder_since, second_probationary, no_annual_on_record, nursing_home.state.skilled, printed-prices care_included/care_url); sources read 28 Dec 2026; 28 Dec 2026, cse_014eaiSdPyYy59BHQ7FrFEtR. The A1 sentence also prints on the Evanston probationary page (trulee-evanston), by the same rule.

## Reader check 2026-12-28

(Fourth check: the recommended additions A1-A5 as applied in 8f03d30.) Independent reader, a fresh clone at /tmp/reader-town-record-pages-591 (claude/town-record-pages-20261228 at 8f03d30). I changed no repository file, committed nothing, pushed nothing and contacted no one. quotecheck.py `--slug town-record-pages-591` found no built page under /guides/. Run with `--all` on scratch copies of the 11 changed built pages, it found 0 quotations of four or more words. The only flags were short terms in unchanged sentences, and the changed sentences hold no quotation marks. The root and _dist copies of every changed page are identical. I read these today, 28 Dec 2026:
- 77 Ill. Adm. Code 295.800 on ftp.ilga.gov (200).
- The IDPH Facility Lookup in headless Chromium: the License tab of Trulee, both Arbor Terrace places, Carrington, Modena and Sheridan at Green Oaks, Inspirations, both Emerald Place entries, both North Shore Place entries, and both Lincolnwood Place entries (assisted living and Long Term Care), plus Montclair's Surveys tab.
- viliving.com, "How Our Pricing Works" for Vi at The Glen (200).

- A1, the probationary pages (Trulee Evanston, Arbor Terrace Glenview, Arbor Terrace Highland Park, Carrington): "If the State finds the place does not yet meet the rules but has made substantial progress, it may issue one more probationary license of up to 120 days. Check which kind follows this one."
  - Source: 295.800(d), "Probationary License": "If the Department finds that the establishment does not meet the requirements for licensure but has made substantial progress toward meeting those requirements, the license may be renewed once for a second probationary license for a period not to exceed 120 days from the expiration date of the initial probationary license."
  - Same scope: Illinois assisted living, Part 295.
  - Each of the four is on its first probationary license, the only entry on its License tab:
    - Trulee: 11/01/2026 to 02/28/2027.
    - Both Arbor Terrace places: 09/01/2026 to 12/29/2026.
    - Carrington: 09/29/2026 to 01/26/2027.
  - So "one more" holds, and every page already cites 295.800.
- A2, Modena Green Oaks: "The record shows the current holder's first license from 27 February 2026, a probationary one … The State then issued a second probationary license, which Illinois allows once when a place does not yet meet the rules but has made substantial progress. It now holds a regular license. The visits below that ended before 27 February 2026 were made under the earlier holder."
  - Source, the License tab of TLREOF Chicago Operator LLC:
    - Probationary 02/27/2026 to 06/26/2026.
    - Probationary 06/26/2026 to 10/23/2026 (119 days).
    - Active 02/27/2026 to 02/26/2027.
  - The earlier entry, SHERIDAN AT GREEN OAKS (licensee THE SHERIDAN AT GREEN OAKS), has its own licenses up to 08/07/2026.
  - 295.800(d) as above.
  - Same scope.
- A2, Inspirations of Northbrook: the same sentences with 1 October 2025.
  - Source, the License tab of VOP Northbrook LLC:
    - Probationary 10/01/2025 to 03/28/2026.
    - Probationary 03/28/2026 to 07/25/2026 (119 days).
    - Active 10/01/2025 to 09/30/2026, then Active 09/30/2026 to 09/29/2027.
  - Same scope.
  - The first probationary term ran about 178 days, not 120. The guide states the rule's 120 days, not this license's term, so this is not a defect.
- A2, Emerald Place: "The record shows the current holder's first license from 1 May 2025, a probationary one … It now holds a regular license. The visits below that ended before 1 May 2025 were made under the earlier holder."
  - Source, the License tab of Glenview 1879 LLC:
    - Probationary 05/01/2025 to 08/29/2025.
    - Active 05/01/2025 to 05/01/2026, then Active 05/01/2026 to 04/30/2027.
  - The earlier EMERALD PLACE entry belongs to ANTHEM GLENVIEW MANAGEMENT LLC.
  - Same scope. The visits on 20 Feb and 3 Feb 2025 come before that date.
- A2, North Shore Place: the same sentences with 1 February 2026.
  - Source, the License tab of BlueStone North Shore OpCo LLC:
    - Probationary 02/01/2026 to 05/31/2026.
    - Active 02/01/2026 to 01/31/2027.
  - The earlier entry belongs to BMSH I NORTHBROOK IL LLC.
  - Same scope.
- A3, Vi at The Glen: "With an entrance-fee contract: its page says the contract includes the cost of assisted living, memory support and skilled nursing, and that those fees do not increase on a move to its supportive or skilled care". The link text is "Its page on how its pricing works".
  - Source, "How Our Pricing Works", intro: "plus the cost of assisted living, memory support and skilled nursing rolled into your contract".
  - Source, "Understanding our pricing structure": "Those fees will not increase if you need to transition into our supportive or skilled care environments". The page describes the entrance-fee ("Inclusive Care, or Type A") contract.
  - Same scope: limited to an entrance-fee contract, a paraphrase without quotation marks. The lines "Assisted living / Memory care: no price printed" stand for direct admission.
- A4, Montclair: "The record lists no yearly inspection at all, so ask when the last one was."
  - Source, the Surveys tab: ZJ0C11 08/26/2026 "7D COI = Complaint Original Investigation"; QQDQ11 10/03/2025 "30D FRI"; Q7Q411 01/24/2025 "7D FRI". No annual survey.
  - Same scope.
- A5, Lincolnwood Place: "It has a separate State license, for 40 skilled nursing and 26 sheltered care beds, and its own entry in the State's lookup."
  - Source, the IDPH Long Term Care entry LINCOLNWOOD PLACE, Facility ID 6013213, Long Term Care Details: "Sheltered Care Capacity 26", "Skilled Nursing Capacity 40", "Total Licensed Beds 66", CCN 14-5786. It is Unrestricted to 01/31/2027, and the next license runs 02/01/2027 to 01/31/2028.
  - Same scope (this campus's nursing home license).
- Links against main (origin/main 79b28e8): the changed sentences add two external links, 295.800 and Vi's how-pricing-works page. Both answer 200 and are the cited pages. They add no internal link. C7 is unchanged: /help/ and /senior-living-prices/ are still not on main, so these pages publish only with or after #581.

Corrections verified
Reader: agent in cse_014eaiSdPyYy59BHQ7FrFEtR. Corrections verified at 8f03d30 (additions A1-A5). Open only C7 (publish with or after #581).

## Reader check 2026-12-29

Commit 2f21a944 on claude/town-record-pages-20261228. It changes only five titles, each in three places: `<title>`, og:title and the JSON-LD "name". It also changes the rule in tools/build_towns.py, which now keeps "Starting Price" in a title only when the page prints an assisted living, memory care or unnamed-kind price. Read in a fresh clone at /tmp/reader-town-record-pages-591, with no file changed. quotecheck `--slug town-record-pages-591` again prints "no built page at …/_dist/guides/town-record-pages-591/index.html", because these pages are not under /guides/. Run with `--all` on scratch copies of the five built pages, it finds 0 quotations and 0 unreadable cited pages. The only short terms it lists ("Axelson", "No Results!", "View 2567", "View 2567/POC", "Nothing posted") are in body text this commit leaves unchanged, and the earlier packet checked them. Rebuilding with tools/build_towns.py in a scratch copy reproduces the committed files with no diff. Each source page is byte-identical to its _dist copy.

- "Vi at The Glen, Glenview: Assisted Living License and Inspections"
  - Source: the page's own section "The starting price it prints" shows "Assisted living: no price printed / Memory care: no price printed / Independent living: entrance fee from $459,900".
  - Same scope. The page prints no assisted living or memory care price, and the new title no longer suggests one. The independent living fee is still on the page, and the title makes no claim about it.
- "The Wellshire Morton Grove, Morton Grove: Assisted Living License and Inspections"
  - Source: "The starting price it prints": "Assisted living: no price printed".
  - Same scope.
- "Covenant Living of Northbrook (Axelson Assisted Living), Northbrook: Assisted Living License and Inspections"
  - Source: "The starting price it prints": "Assisted living: no price printed / Independent living: no price printed".
  - Same scope.
- "Inspirations of Northbrook, Northbrook: Assisted Living License and Inspections"
  - Source: "The starting price it prints": "Assisted living: no price printed / Independent living: no price printed".
  - Same scope.
- "Northbrook Inn Memory Care, Northbrook: Assisted Living License and Inspections"
  - Source: "The starting price it prints": "Memory care: no price printed".
  - Same scope.
- The rule, checked against the other 11 record pages:
  - Every page that still says "Starting Price" in its title prints a care price or an unnamed-kind rate. These are Weinberg, the two Arbor Terrace pages, Emerald Place, Sunrise, Modena, Carrington, Lincolnwood Place ("rates starting at $3,800"), Montclair, North Shore Place ("rates starting at $10,104") and Artis.
  - The five Evanston pages use their own title form, and the commit does not touch them.
  - Same scope.
- Stale copies: no file in the branch still pairs any of the five names with "Starting Price". The H1s ("…: State license and inspection record") and the meta descriptions never mentioned a price and are unchanged.
- Links against main (origin/main baabf6b1): the commit adds and removes no links.
  - Every internal href on the changed pages resolves on main, except the town and record pages this branch adds.
  - /help/ and /senior-living-prices/ are now on main, so the earlier open condition C7 (publish with or after #581) is met.

Corrections verified

Reader: agent in cse_014eaiSeBykdN59KstADzh39
