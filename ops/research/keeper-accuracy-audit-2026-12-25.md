# Accuracy audit of keeper pages, unanswered pool (25 Dec 2026)

Ledger KEEPER-ACCURACY-NOTE, next step "audit the keepers of the unanswered pool (offices with one email) the same way". Session cse_014eaiScHCjKUtkPn6yAgm8E. Eight keepers from python3 -I ops/tools/followup_pool.py (elected offices, ward offices and one resource page; one email each, unanswered, no follow-up) were read by a research agent on 25 Dec 2026 against each listed service's own primary page, in the format of keeper-accuracy-audit-2026-12-24.md. Five offices keep no seniors page. The worker re-read the 50th Ward finding itself (keeper page and the City's Utility Billing page, both 200, 25 Dec).

Used: one note, an-1228c50 (50th Ward). NOT used, by the rule that a page refusing readers is not read around: the 47th Ward page (aldermanmartin.com answered the worker's own read with 429) and the Jane Addams Senior Caucus page (seniorcaucus.org answered the agent's first reader with 403/429; a second reader opened it). Their findings stand below as evidence only; the Caucus page has three definite findings (a wrong phone number for the Center for Elder and Disability Law among them), so whether a second reader counts as reading around is a question for the supervising session.

---


Method: each keeper page was fetched today. Items for OUTSIDE services aimed at older adults or caregivers were checked against the agency's own current page, fetched today. Keeper-office contacts and general-public services were skipped. Note: curl got HTTP 403 from repcassidy.com, rephoanhuynh.com and illinoissenatedemocrats.com, and HTTP 429 from seniorcaucus.org. The standard WebFetch reader opened them normally, so they were used only to look for a seniors page. ilga.gov returned 403 to both tools and was not used.

## 1. Sen. Laura Fine (SD 9): no seniors page found
Items checked: 0
No office-owned website found. senatorfine.com and senatorlaurafine.com do not resolve. Her page is on the caucus site (illinoissenatedemocrats.com/caucus-news/28-senator-laura-fine-news), which has a caucus-wide "Seniors" issue tag (/issues/seniors). That tag is news, not a resource list, and is not her office's page.

## 2. Rep. Kelly Cassidy (HD 14): no seniors page found
Items checked: 0
https://www.repcassidy.com has no seniors page. The constituent-services pages /city-state-agency-resources and /resident-resources have no seniors section.

## 3. Rep. Bob Morgan (HD 58): no seniors page found
Items checked: 0
The page sitemap of https://repbobmorgan.com lists only Home, News, About, Legislation, Contact and one press release. /seniors and /resources return 404.

## 4. Rep. Hoan Huynh (HD 13): no seniors page found
Items checked: 0
The https://www.rephoanhuynh.com Resources menu (Food, Know Your Rights, Immigrant/Refugee, Small Businesses, Homeowners, Healthcare, Rental, COVID-19, MPV) has no seniors page.

## 5. Rep. Michael Kelly (HD 15): no seniors page found
Items checked: 0
https://repkelly.com/resources/ is a general list of agencies. Its only aging item, "Illinois Department of Aging" -> https://ilaging.illinois.gov/, returns 200. The agency's own page title is "Illinois Department on Aging", so only the label wording differs.

## 6. https://50thward.org/services/ (section "Utility Charge Exemptions & Rebates")
The 50th Ward has no dedicated seniors page (checked the full page list in WordPress). This is the only senior-specific content on the site.
Items checked: 8 (age 65 sewer exemption; $50 rebate; application PDF link; utilitybill@ email; P.O. Box 6330 mailing address; eligibility link; garbage-discount rule; Assessor Senior Freeze link)

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Senior Citizen Garbage Fee Discount No application is required. If a customer is currently receiving the Cook County Senior Assessment Freeze, the Senior Garbage Fee Discount will be automatically applied to their utility bill." | "Customers who receive the Senior Citizen Sewer Charge Exemption also receive the Senior Citizen Garbage Fee Discount. No separate application is required." | https://www.chicago.gov/city/en/depts/fin/provdrs/utility_billing/svcs/apply-for-utility-charge-exemptions.html | 200 |
| "The application for the senior citizen sewer exemption or rebate can be found here" (-> https://www.chicago.gov/content/dam/city/depts/fin/Utility/UBCS_SeniorApplication_EN_250626.pdf) | Could not verify: the PDF refuses automated reading ("Access Denied"). The city's HTML page links the same file name as "Senior Sewer Application". | https://www.chicago.gov/content/dam/city/depts/fin/Utility/UBCS_SeniorApplication_EN_250626.pdf | 403 |
| "Completed forms should be emailed to utilitybill@cityofchicago.org or mailed to: City of Chicago Department of Finance Utility Billing & Customer Service P.O. Box 6330 Chicago, IL 60680-6330" | Could not verify: this is not on the city's exemptions HTML page, and the application PDF is unreadable (403). | https://www.chicago.gov/city/en/depts/fin/provdrs/utility_billing/svcs/apply-for-utility-charge-exemptions.html | 200 (PDF 403) |

Matched: "Seniors aged 65 or over" and the "annual $50 rebate" (city: "You must be 65 years of age or older", "This provides an annual $50 rebate in lieu of the exemption"). The eligibility link works. The Assessor link (cookcountyassessor.com/senior-freeze-exemption) redirects to the same agency's cookcountyassessoril.gov page (200).

## 7. https://www.aldermanmartin.com/senior
Items checked: 11 (Levy address; North Center satellite address; regional-centers link; Levy amenities; hotline number; hotline hours; DFSS link; DFSS services list; AARP Illinois link; Jane Addams Senior Caucus link; Forward Chicago link)

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "AARP Illinois" (-> https://states.aarp.org/illinois/) | 301 redirect to https://www.aarp.org/states// , a generic page titled "Find More From AARP in Your State", not an Illinois page | https://states.aarp.org/illinois/ | 301 -> 200 |
| "the North Center Senior Satellite Center (4040 N Oakley Ave)" | Could not verify: not listed. DFSS's current satellite list has 14 centers (for example "Edgewater Satellite Senior Center 5917 N. Broadway Chicago, IL 60660", "Portage Park Satellite Senior Center 4100 N. Long Ave. Chicago, IL 60641"), and none is North Center or 4040 N Oakley. | https://www.chicago.gov/city/en/depts/fss/provdrs/senior/svcs/regional_senior_centers.html ; https://www.chicago.gov/city/en/depts/fss/provdrs/senior/svcs/satellite_seniorcenters.html | 200 / 200 |

Matched: Levy "2019 W Lawrence Ave" (DFSS: "Northeast (Levy) Regional Senior Center 2019 W. Lawrence Ave."). Hotline "312-744-4016 Monday through Friday from 9 AM to 5 PM" (DFSS: "312-744-4016 Monday through Friday 9:00 a.m. to 5:00 p.m."). The Levy amenities match DFSS regional-center text (computer learning centers, fitness centers, wellness program, "Golden Diners - hot lunches ... for a donation"). The listed services (chore, home delivered meals, SHIP insurance counseling, legal assistance, well-being checks) appear on the DFSS Senior Services page. The forwardchicago.org and seniorcaucus.org links resolve.

## 8. https://www.seniorcaucus.org/assistance (menu label "Tools & Resources")
Items checked: 7 (Senior Housing Database link; DFSS resident guide link; "Chicago Department on Aging" link; seniormeals@ email; CDEL link; CDEL phone; CDEL case types). Out of scope and not checked: general-public COVID, cooling, food pantry, legal aid and disability links.

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Center for Elder and Disability Law Phone: 312-376-1800" | "Phone: 312.376.1880 Fax: 312.376.1885" | https://www.cdelaw.org/legal-help | 200 |
| "Chicago Department on Aging" (-> https://www.chicago.gov/city/en/depts/fss/provdrs/senior.html) | The page is the Department of Family & Support Services "Senior Services" page ("Department of Family & Support Services ... Senior Services"). The phrase "Department on Aging" does not appear on it. | https://www.chicago.gov/city/en/depts/fss/provdrs/senior.html | 200 |
| "City of Chicago: Senior Housing Database" (-> .../doh/provdrs/renters/svcs/affordable-rental-housing-resource-list.html) | The page is the general "Affordable Rental Housing Resource List" ("From individuals and families to seniors and the homeless ... see the attached list of affordable rental housing opportunities"). It is not a senior housing database. | https://www.chicago.gov/city/en/depts/doh/provdrs/renters/svcs/affordable-rental-housing-resource-list.html | 200 |
| "City of Chicago: Family & Support Services" (-> .../fss/supp_info/DepartmentGuide/residentguide.pdf) | Could not verify: the server refuses automated reading ("Access Denied") | https://www.chicago.gov/content/dam/city/depts/fss/supp_info/DepartmentGuide/residentguide.pdf | 403 |
| "Click here to send an email to request free home-delivered meals for a homebound senior." (mailto:seniormeals@cityofchicago.org) | Could not verify: the address is not on the DFSS meals page, which says "An in-home assessment is conducted by a case manager to determine eligibility" and "please contact the City of Chicago Senior Services Information and Assistance Call Center at 312-744-4016." | https://www.chicago.gov/city/en/depts/fss/provdrs/senior/svcs/home-delivered-meals.html | 200 |

Matched: the CDEL link resolves (200), and the case types listed match CDEL's "Types of Cases Include: Adult Guardianship Collections and Consumer Debt Divorce Power of Attorney ... Simple Will ... Landlord/Tenant Homeownership and Real Estate Tax". Aside, out of scope: the page's "Legal Aid Chicago Phone: 312-341-1070" entry links to https://www.carpls.org, the same URL as the CARPLS entry.
