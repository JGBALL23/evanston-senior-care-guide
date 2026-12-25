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


---

# Second batch (25 Dec 2026): library, park-district and nonprofit keepers of the unanswered pool

Read by a research agent with one reader, no second route after a refusal. Five of eight sites refused it and were not read. The worker re-read the two Center of Concern items used in the note (keeper page, alz.org helpline page, Elk Grove Township social services page; all 200, 25 Dec). Little Brothers' one finding (a dead City link) is small and was not used.

# Keeper audit 3 - older adult / caregiver resource pages (fetched 2026-12-25)

Reader used throughout: curl (one attempt per site; Indian Trails retried once with the same reader). Sites that returned a block, a bot check or a refusal were recorded as unreadable and not retried with any other tool.

## 1. Indian Trails Public Library District - https://indiantrailslibrary.org/services/adults/homebound-low-vision-services
Items checked: 0
Unreadable. The TLS connection was reset by the site during the handshake, twice. The site was not tried by any other route.

## 2. Glenview Park District - https://glenviewparks.org/facilities/the-east-wing-glenview-senior-center/
Items checked: 0
Unreadable. HTTP 403 "Attention Required! | Cloudflare" (bot block).

## 3. Prospect Heights Park District - https://phparks.org/active-adults/
Items checked: 0
No finding. The page (HTTP 200) lists only the district's own Active Adults trips, newsletters and program guides. It has no outside services for older adults or caregivers.

## 4. Center of Concern - https://centerofconcern.org/resources/ (also checked: https://centerofconcern.org/older-adult-services/ and https://centerofconcern.org/seniorask/)
Items checked: 31
Matched: AgeOptions 708-383-0258; Elderwerks 855-462-0100; Illinois Department on Aging, IDHS Senior Farmers' Market Nutrition Program and Commodity Supplemental Food Program links; BenefitsCheckUp; Barrington / Pace Dial-A-Ride 800-451-4599 (Pace reservations line); Elk Grove Township transportation "Free, lift-equipped rides for residents 55+", 224-265-6115; Maine Township 847-297-2510, its lift van and its subsidized taxi for low-income residents with disabilities; Wheeling Township transportation 847-259-7743; Older Adult Home Modification Program 847-969-0561; Advocate Lutheran General senior services link; Niles Family Services 847-588-8460 and Asbury Court 847-228-1500 (numbers only).

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Alzheimer's Association – 24 hour help line, www.communityresourcefinder.org , 800-282-3900" | "Free 24/7 Alzheimer's & Dementia Helpline \| Call 800.272.3900" | https://www.alz.org/help-support/resources/helpline | 200 |
| same item, link "www.communityresourcefinder.org" | Not reachable: "upstream connect error or disconnect/reset before headers ... connection timeout" | http://www.communityresourcefinder.org/ | 503 |
| "Elk Grove Township Social Services 847-437-0300, elkgrovetownship.com/social-service" | "contact Elk Grove Township Social Services 224-265-6111" (link redirects to /social-services/) | https://elkgrovetownship.com/social-services/ | 200 |
| "Wheeling Township Social Services 847-459-2600, wheelingil.gov/160/Social-Services-Division" | The link opens the Village of Wheeling page "Social Services \| Wheeling, IL", not Wheeling Township: "Phone: 847-459-2606". Wheeling Township's own page: "For questions or appointments call (847) 259-7730" | http://wheelingil.gov/160/Social-Services-Division ; https://www.wheelingtownship.com/Senior-Disability-Services | 200 ; 200 |
| "Schaumburg Township – Dial-A-Ride for residents 55+ and adults with disabilities, 847-285-4541" | The township transportation page gives "Hours of Operation Monday – Friday, 8:30 – 3:30pm 847-882-1929". 847-285-4541 and "Dial-A-Ride" do not appear on it. Age matches: "seniors (age 55+) and people with disabilities* (age 18+)" | https://schaumburgtownship.org/services/transportation/ | 200 |
| "Catholic Charities Affordable Senior Housing catholiccharities.net/affordable-housing/affordable-housingfor-seniors" | "Page not found - Catholic Charities" | https://www.catholiccharities.net/affordable-housing/affordable-housingfor-seniors | 404 |
| "Niles Family Services, 847-588-8460, vniles.com/259/Family-Services" | The number matches the Niles page ("Contact Info 847-588-8460"), but the keeper's hyperlink points to https://centerofconcern.org/, not vniles.com | https://www.vniles.com/259/Family-Services | 200 |
| "Asbury Court, 847-228-1500 , asburycampus.com" | The number appears on asburycampus.com, but the keeper's hyperlinks for both the number and the URL point to https://centerofconcern.org/ | https://asburycampus.com/ | 200 |
| "Summit of Uptown, 847-665-1854" | Only "847-825-1161" appears on the community's page. 847-665-1854 is not shown | https://www.arborcompany.com/locations/illinois/park-ridge-summit-of-uptown | 200 |
| "Trualta – Online resource for caregivers, www.trualta.com , 800-214-5815" | Could not verify: no phone number appears on the page ("For Caregivers - Trualta") | https://www.trualta.com/ | 200 |
| "AARP – Virtual Ethel Circles for women 60+, ... www.aarpethel.com" | Redirects to ethel.aarp.org ("Join our Ethel Circle today!"). Could not verify "60+" | https://ethel.aarp.org/ | 200 |
| "Niles Township Social Services – 847-673-9300, nilestownshipgov.com/167/Social-Services-Office" | Could not verify: bot check ("Just a moment...") | https://nilestownshipgov.com/167/Social-Services-Office | 200 (challenge) |
| "New Trier Township – Discounted taxi service and escorted transportation for eligible older adults ..., 847-446-8202" / "New Trier Township Resident Services 847-446-8202" | Unreadable: Cloudflare "Attention Required!" | https://www.newtriertownship.com/31/Resident-Services | 403 |
| "Northfield Township – Discounted taxi coupons for income-eligible adults 65+ ..., 847-724-8300" / "Northfield Township Human Services 847-724-8300" | Unreadable: Cloudflare "Attention Required!" | http://northfieldtownship.com/ | 403 |
| "Hanover Township – Dial-A-Bus for residents 55+ and adults with disabilities ..., 630-483-5656" | Unreadable: "Access Denied" | https://www.hanover-township.org/departments/aging-services/transportation | 403 |
| "Palatine Township – Curb-to-curb transportation for residents 60+ and adults with disabilities, 847-358-6907" | Unreadable: "Forbidden" | https://palatinetownship-il.gov/services/transportation-department/ | 403 |
| "County SAGE – sageusa.org/what-we-do/national-lgbt-housing-initiative" | Unreadable: Cloudflare "Attention Required!" | http://sageusa.org/what-we-do/national-lgbt-housing-initiative | 403 |
| "RRF Foundation for Aging – www.rrf.org" | Unreadable: "Not Acceptable!" | http://www.rrf.org/ | 406 |
| Brain Boosters: "Please visit Park Ridge Library or call 847-825-3123" (older-adult-services page) | Not reachable: "upstream connect error ... connection timeout" | http://www.parkridgelibrary.org/ | 503 |

## 5. Deerfield Public Library - https://www.deerfieldlibrary.org/
Items checked: 0
Unreadable. HTTP 403 Cloudflare challenge ("Just a moment...") on the home page, so no seniors / Memory Cafe page could be reached.

## 6. Rebuilding Together North Suburban Chicago - https://www.rebuildingtogethernsc.org/
Items checked: 0
Unreadable. The site served a bot interstitial ("One moment, please..." with a script that reloads the page).

## 7. The Village Chicago - https://thevillagechicago.org/
Items checked: 0
Unreadable. HTTP 403 "Attention Required! | Cloudflare".

## 8. Little Brothers - Friends of the Elderly, Chicago - https://lbfechicago.org/programs/additional-programs/
Items checked: 1
The other pages checked (/programs/, /programs/refer-a-senior/, /contact-us/) list only LBFE's own programs, at 312-455-1000.

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "We connect them with community resources such as local cooling and warming centers" (link) | Dead link: the City of Chicago server returns 404 | https://www.chicago.gov/city/en/depts/fss/provdrs/serv/svcs/how_to_find_weatherreliefinchicago.html | 404 |
