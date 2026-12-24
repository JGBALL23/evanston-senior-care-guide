# Accuracy audit of the answerers' resource pages (24 Dec 2026)

Task ACQ-1618 part 2 (test X17, ledger KEEPER-ACCURACY-NOTE), session cse_014eaiScE4hrUeb8wF9prcnf. The seven resource pages kept by organisations that answered (ops/operator/answerers.md) were read by a research agent against each listed service's own primary page, fetched 24 Dec 2026. The keepers' own offices and general-public services (311, 988, police and the like) were left out. Sites that refused automated reading were recorded and not read around. Notes for the four pages with a finding: ops/proposals/keeper-accuracy-notes-2026-12-24.md.


How this was done: each keeper page was fetched on 24 Dec 2026 and every phone number, hours entry, programme name, eligibility figure and outbound link it gives for an outside service for older adults or caregivers was listed. Each item was then checked against the agency's or organisation's own page, which I fetched myself. Below I list only items where the primary source says something different, plus items I could not verify. Out of scope: the keeper's own office, programmes and pages, and general-public services that are not aimed at older adults or caregivers (311, 988, crisis teams, police, poison control, vital records, the Treasurer, IDFPR, unclaimed property). HTTP status is for a GET request; "A → B" shows a redirect chain.

## 1. https://staterepkevinolickal.com/seniors-older-adults/

Items checked: 22

No finding. The AgeOptions, IDoA, CJE, MOW, Benefit Access, BenefitsCheckUp and CRC links all returned 200. These all matched ilaging.illinois.gov: Senior HelpLine 1-800-252-8966, Monday to Friday 8:30–5, 711; APS 1-866-800-1409, 24 hours, age 60+, anonymous reports accepted; IDPH 1-800-252-4343; HFS SLP 1-844-528-8444; CCP age 60+ and its services; North Shore Senior Center - Niles 847-864-3721.

## 2. https://the48thward.org/health-safety

Items checked: 1 (Senior Well Being Check link to 311). The other lines on the page are general-public services, so they are out of scope.

No finding. The 311 link returned 200. The City's Senior Well-Being Check page (https://www.chicago.gov/city/en/depts/fss/provdrs/senior/svcs/senior_well_beingcheck.html, 200) sends requests to 311.chicago.gov.

## 3. https://www.49thward.org/seniors

Items checked: 28. The tab text is loaded by script, so I read it from the site's own Wix page data for this page.

| item on the keeper page (as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Seniors must reapply annually for both the Senior Citizen Exemption and the Senior Freeze Exemptions" | "Once this exemption is applied, the Assessor's Office automatically renews it for you each year." / "No. Senior exemptions renew automatically, meaning you only have to apply once." (The Senior Freeze still says "Applicants must apply annually.") | https://www.cookcountyassessoril.gov/senior-citizen-exemption | 200 |
| "To qualify for the Senior Citizen Exemption for Tax Year 2018, the property owner must have: been born prior to or in the year 1953" | "65 years of age or older (born in 1960 or prior)" | https://www.cookcountyassessoril.gov/senior-citizen-exemption | 200 |
| "To qualify for the Senior Freeze Exemption for Tax Year 2018 … been born prior to or in the year 1953 … a total household income of $65,000 or less for [income] Tax Year 2017" | "Must be born in 1960 or prior." "Have a total adjusted gross household income of no more than $65,000 for 2024." (The dollar limit is the same; the years are not.) | https://www.cookcountyassessoril.gov/senior-freeze-exemption | 200 |
| "Applications typically open in January and remain open until mid-March." | Could not verify. The primary gives no dates, only: "The normal filing period has ended. Applications will be processed as Certificates of Error." | https://www.cookcountyassessoril.gov/senior-citizen-exemption | 200 |
| "Seniors receiving the Senior Freeze Exemption automatically receive both the Homeowner and Senior Citizen Exemptions." | Could not verify. The Senior Freeze page does not say this. (The Senior Exemption page confirms only: "Seniors receiving the Senior Exemption automatically qualify for the Homeowner Exemption.") | https://www.cookcountyassessoril.gov/senior-freeze-exemption | 200 |
| "The Chicago Department on Aging uses the Benefits CheckUp to assist Chicago residents' age 60 and older to determine their eligibility for more than 70 city, state, and federal benefits" | The page is headed "DFSS Senior Services": "BenefitsCheckUp is a free and confidential online service that can help older adults and people with disabilities identify city, state and federal benefit programs for which they may be eligible." The name "Department on Aging" does not appear, and the "60" and "more than 70" figures are not stated (could not verify). | https://www.chicago.gov/city/en/depts/fss/provdrs/senior/svcs/benefits_checkup.html | 301 → 200 |
| Senior Sewer Rebate: "email utilitybill@cityofchicago.org … or by mail to … P.O. Box 6330 Chicago, IL 60680-6330" | Could not verify. Neither address is on the exemptions page, and the linked Senior Sewer Application PDF refused the automated request. (The page confirms 65+, the "$50 rebate" and 312.744.4426.) | https://www.chicago.gov/content/dam/city/depts/fin/Utility/UBCS_SeniorApplication_EN_250626.pdf | 403 (unreadable) |

## 4. https://hr.northwestern.edu/benefits/caregiving/senior-adult-care/index.html

Items checked: 5. These are the outside national and local links: AARP, Family Caregiver Alliance, National Alliance for Caregiving, Aging Life Care and North Shore Senior Center. Northwestern's own benefits (Senior Care Planning, backup care, EAP) are the keeper's own and were left out.

No finding. All five links loaded with status 200; AARP and caregiving.org got there through a 301 redirect.

## 5. https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_services/dementia_friendly_evanston_resources.php

Items checked: 60 (56 distinct outside links plus 4 schedule, phone or programme items). City of Evanston pages and documents are the keeper's own.

| item on the keeper page (as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Good Memories Sing Along Cafe'" → https://soundsgoodchoir.org/gm-sing-along/ | Dead link. Page title: "Page not found - Sounds Good! Choir" | https://soundsgoodchoir.org/gm-sing-along/ | 404 |
| "Fall prevention" → https://alzfdn.org/falls-prevention/ | Dead link. "Page not found \| Alzheimer's Foundation of America … It looks like you followed an outdated link to our website." | https://alzfdn.org/falls-prevention/ | 404 |
| "CJE Adult Day Services" → https://www.cje.net/ads | The link now lands on the CJE homepage ("Home - CJE SeniorLife"), not the programme page. The site's own menu links Adult Day Services at https://cje.net/supportiveservices/adultdayservices/ (200). | https://www.cje.net/ads | 301 → https://cje.net/ads 301 → https://cje.net/ 200 |
| "the Alzheimer's Association's Wandering Support Program" → …/safety/medicalert-with-24-7-wandering-support | Could not verify. The link redirects to a general page titled "Wandering". Neither that page nor /help-support/caregiving/safety/wandering mentions MedicAlert or a wandering support programme. | https://www.alz.org/help-support/caregiving/stages-behaviors/wandering | 301 → 200 |
| "Northwestern Medicine: Feinberg School of Medicine - Mesulam Center for Cognitive Neurology" | "The Mesulam Institute for Cognitive Neurology & Alzheimer's Disease at Northwestern University Feinberg School of Medicine…" | https://www.brain.northwestern.edu/about/index.html | 307 → 200 |
| "Evanston Virtual Memory Café … Weekly on Thursdays from 2-3pm … No registration is required" | Unreadable. The site answered the automated request with a redirect to http://www.google.co.uk, so I could not verify this. | https://evanston.libnet.info/events?term=Virtual+Memory&r=months&n=6 | 302 (unreadable) |
| "OAsis … Monthly on 3rd Saturday from 1 pm – 2 pm … Robert Crown Community Center, Rms. B-C … Call 847-448-8630" | Unreadable (same redirect to google.co.uk), so I could not verify this. 847-448-8630 is not on epl.org's home page, which gives "(847) 448-8600". | https://evanston.libnet.info/events?term=Oasis&r=months&n=6 | 302 (unreadable) |
| "Mayo Clinic" (dementia symptoms page) | Unreadable (automated request refused) | https://www.mayoclinic.org/diseases-conditions/dementia/symptoms-causes/syc-20352013 | 403 |
| "Become a Dementia Champion" → dementiafriends.org.uk | Unreadable. The TLS certificate check failed ("unable to get local issuer certificate"), so no HTTP status was returned. | https://www.dementiafriends.org.uk/DF_WEBC_RegisterChampionIntro | none (TLS failure) |

## 6. https://www.cookcountyclerkofcourt.org/divisions/probate-division

Items checked: 14 (Chicago aging links, Guardianship and Advocacy Commission, Office of the Public Guardian, IDoA numbers and link). The Clerk's own office, the minors' guardianship desk and general-public offices were left out.

| item on the keeper page (as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Offices of Public Guardian of Cook County … Location: 69 West Washington St., Room 1800, Chicago, IL 60602. Phone: 312-603-0800" | "ADULT GUARDIANSHIP & DOMESTIC RELATIONS DIVISIONS 69 W. Washington Street 7th Floor Chicago, IL 60602 (312) 603-0800". The phone matches; the room/floor does not. | https://www.publicguardian.org/ | 200 |
| "Guardianship and Advocacy Commission" → http://www.illinois.gov/sites/gac/Pages/default.aspx | The link no longer reaches GAC; it ends on the State of Illinois homepage. GAC's own site lists "Chicago Regional Office 160 N La Salle Street Suite S500 Chicago Illinois 60601 (312) 793-5900", so the address and phone match. | https://gac.illinois.gov/aboutus/regional-offices.html | 301 → 301 (www2.illinois.gov/sites/gac) → 307 → https://www.illinois.gov 200 |
| "City of Chicago - Department of Aging" → http://www.cityofchicago.org/city/en/depts/fss/provdrs/senior.html | The page is headed "Senior Services / Chicago Department of Family and Support Services"; the name "Department of Aging" does not appear. | https://www.chicago.gov/city/en/depts/fss/provdrs/senior.html | 301 → 200 |
| "Illinois Elder Abuse 24 Hour Protective Services Hotline: 1-866-800-1409 or 1-888-206-1327 (TTY)" | Could not verify the TTY number. IDoA's APS pages give only "the statewide, 24-hour Adult Protective Services Hotline: 1-866-800-1409". 1-888-206-1327 appears on none of the IDoA pages I fetched. | https://ilaging.illinois.gov/protectionadvocacy/abuse.html | 200 |

## 7. https://www.skokielibrary.info/community-resources (Older Adults category only)

Items checked: 11. The Older Adults filter (field_cr_type_target_id[249]) lists three entries: Center of Concern, Meals on Wheels Northeastern Illinois and Skokie Park District.

| item on the keeper page (as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| Meals on Wheels Northeastern Illinois, Hours: "Monday–Friday 8 am-4 pm, Saturday 10 am–1 pm" | "Monday – Friday : 8AM – 4PM  Saturday : 10AM – 2PM  Sunday : Closed" | https://mealsonwheelsnei.org/contact | 200 |
| Meals on Wheels Northeastern Illinois, "View resource" → https://mealsonwheelsnei.org/programs | Dead link | https://mealsonwheelsnei.org/programs | 404 |

Pages read: 7. Pages with a finding: 4. Items checked: 141.
