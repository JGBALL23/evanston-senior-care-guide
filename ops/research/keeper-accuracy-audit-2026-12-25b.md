# Accuracy audit of keeper pages, third round (25 Dec 2026, evening)

Ledger KEEPER-ACCURACY-NOTE, next step "audit keeper pages ... until 15 notes exist". Session cse_014eaiSePAhrhqSwj5CEHPvV. Four research agents, one reader per site, no second route after a refusal. 23 keepers in all:

- Batches A and B: the rest of the unanswered pool (followup_pool.py) whose organisations could keep a resource page (congregations, a dementia nonprofit, a memory practice, a low-vision agency, veterans offices, a college 55+ programme, a neighbourhood association, a social club, a PACE organisation). **0 items checkable**: 7 keep no outside-services page, 5 sites refused the reader (Chicago Lighthouse resource guide, Lake Street Church, Winnetka Presbyterian, Hollywood-North Park CA, VAC Lake County; Lawndale partly). The unanswered pool is now used up for this play.
- Batches C and D: village, city and library keepers with no email from the guide (ops/state.json actions by domain hash; Gmail in:sent checked for the three used). **3 pages with definite findings**: Village of Deerfield (5 dead links: Patty Turner Center x4, Going Places), Village of Northbrook (EHRS and RTA links dead; plus two care-community items not used, because the guide does not vouch for communities), Glenview Public Library (SHIP described with the former name Medicare+Choice). Glencoe Library and Village of Glencoe unreadable; Wilmette, Highland Park, Lincolnwood, Park Ridge, Winnetka-Northfield Library: no definite finding; Village of Winnetka keeps no seniors page.

The worker re-read every item used in a note itself on 25 Dec (keeper page and primary page; statuses as in the tables). Notes: ops/proposals/keeper-accuracy-notes-2026-12-25b.md (an-1228dfd, an-1228gpl, an-1228nbk). Notes ready for the test: 9 of 15 after batches A-D; 10 of 15 after E-F (below).

LESSON (evidence, not a rule): keeper pages with checkable outside items are mostly municipal and library pages; nonprofits and congregations rarely keep one, and about half of all sites refuse automated readers, so a batch of eight gives about one note.

---

# Batch A

# Audit batch A (fetched 25 Dec 2026, curl -sL -A "Mozilla/5.0")

## 1. https://www.lorenzoshouse.org/ — no resource page found
Items checked: 0
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
Matched: n/a. No page lists outside helplines, agencies or support groups. Pages looked at (all HTTP 200, no redirects): /, /lighthouse, /global-light, /get-involved, /yod-academy, /highlights, /match, /clubs, /about, /nextgen, /summit. Every "Find Support" / "Get Support" link goes to Lorenzo's House's own HubSpot intake form (share.hsforms.com). The only outbound links are award and press pages (caregiver.org award list, maudesawards.org, silvereco.org, dementiasociety.org "Ginny Gives"), a sponsor (patsummitt.org), research/news articles (nature.com, bcbs.com), Google Drive PDFs and a merchandise store. None of them presents an outside service with contact details, so there was nothing to audit.

## 2. https://www.thomsonmemory.com/ — no resource page found
Items checked: 0
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
Matched: n/a. Pages looked at (all HTTP 200): /, /library (the "Neuropsychology Newsroom": its own publications and newsletters), /senior-services, /conditions/dementia-memory-loss. The only phone numbers are the practice's own: (847) 469-7537, 847-469-7540 and an "MN (612) 224-2644" click-to-call button. There are no outbound links to outside agencies, helplines or support groups. The navigation has no resources or links page.

## 3. https://chicagolighthouse.org/resource-guide/ — Unreadable
Items checked: 0
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| Resource Guide | Unreadable: HTTP 200, but the body is a bot-check page ("One moment, please..." / "Please wait while your request is being verified...", a JS challenge that reloads itself). No content was served. Per method, no other route was tried. | https://chicagolighthouse.org/resource-guide/ | 200 (challenge page) |
Matched: n/a. Also looked at https://chicagolighthouse.org/ (200) and https://chicagolighthouse.org/patients-clients/caregivers/ (200). The caregivers page links to the Resource Guide. Otherwise it lists only The Chicago Lighthouse's own programmes (Assistive Technology Center, Low Vision Examination, Bergman Institute, Children's Enrichment Programs, IIMC), its own number (312) 666-1331, and product links to shopping sites (3dcartstores.com, mytoolsforliving.com). These are not outside services, so they were not audited.

## 4. https://www.lakestreet.org/ — Unreadable
Items checked: 0
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (site) | Unreadable: HTTP 403, bot-check page titled "Checking Your Request". No other route was tried. | https://www.lakestreet.org/ | 403 |
Matched: n/a. The Stephen Ministry / care pages could not be found or read.

## 5. https://www.winnpres.org/ — Unreadable
Items checked: 0
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (site) | Unreadable: HTTP 403, Cloudflare challenge "Just a moment...". No other route was tried. | https://www.winnpres.org/ | 403 |
Matched: n/a. The Stephen Ministry / care pages could not be found or read.

---

# Batch B

# Audit B: resource pages for older adults, veterans and caregivers (checked 25 Dec 2026)

Method: curl -sL -A "Mozilla/5.0", one reader per site. When a site refused a request (403/429), no other route was tried for that site.

## 1. https://www.vaclc.org/
Items checked: 0
Unreadable: the likely resource page https://www.vaclc.org/services returned HTTP 429 (Too Many Requests). Nothing else was tried for this site.
The homepage (https://www.vaclc.org/, 200) holds only the site name, "est 1926", navigation links (services / about / contact) and social links. It lists no outside services.
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (none: resource page unreadable) | | | |
Matched: nothing to compare.

## 2. https://www.northbrookveteranscenter.org/
Items checked: 0
No resource page found. Pages read: homepage (200); /mission (200), which describes the Center's own aims and lists no outside contacts; /services (404), the target of the homepage's "Local Assistance" and "Our Leadership" links; /about (404). The site's own nav links to /services and /about are dead, but those are the keeper's own pages, not outside services. /mission names "Lovells Great Lakes Hospital" in passing, with no phone, link or hours. That is not a resource listing, so it was not audited.
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (none) | | | |
Matched: nothing to compare.

## 3. https://www.oakton.edu/academics/continuing-education/emeritus-program.php
Items checked: 0
No resource page found. The page (200) describes only Oakton's own Emeritus courses: "Find Courses" link to ce.oakton.edu, "Register", "Tuition and Fees" and Oakton Continuing Education contacts. It lists no outside helplines, agencies or programmes. Sibling Continuing Education nav pages are also Oakton's own programmes.
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (none) | | | |
Matched: nothing to compare.

## 4. https://www.hnpca.org/
Items checked: 0
Unreadable: HTTP 403 with a bot-check page titled "Checking Your Request" (robots noindex). Nothing else was tried for this site.
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (none: site unreadable) | | | |
Matched: nothing to compare.

## 5. https://www.edgewaterpcusa.org/
Items checked: 0
No resource page found. Homepage (200) checked, including its nav list and every outbound link. The outbound links go to space-sharing congregations and tenants, arts groups, PC(USA) pages, AA, Edgewater Mutual Aid and neighbourhood groups. None is a service listing aimed at older adults, veterans or caregivers, and none comes with phone numbers or hours. "Elder Training" refers to training for church (ruling) elders, not older adults.
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (none) | | | |
Matched: nothing to compare.

## 6. https://prime24.wildapricot.org/
Items checked: 0
No public resource page found. Homepage (200) lists the group's own events and membership, plus links to PrimeTimers Worldwide, the Chicago LGBT Hall of Fame and an LGBTQ Nation article. The homepage text "Check our page for LGBTQ+ films and activities around Chicago" points to /Recommendations, which redirects to /Sys/Error/404 (HTTP 404). That is a dead link on the keeper's own site, so its contents could not be audited. The "Members Only" section (/page-7745) redirects to /Sys/Login and is not public.
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (none) | | | |
Matched: nothing to compare.

## 7. https://www.lawndale.org/ (redirects to https://lawndale.org/)
Items checked: 0
Pages read: https://lawndale.org/seniors (200) and https://lawndale.org/senior-center (200). Both list only LCHC's own programmes and contacts: PACE, Senior Day Services, in-home care, transportation, Medicare help and the Senior Center at 3745 W. Ogden. They list no outside services. The only outside phone numbers are on /senior-center, in the standard USDA non-discrimination notice ((202) 720-2600 TARGET Center; (866) 632-9992). That is a general-public notice and was skipped under the method.
Unreadable: https://lawndale.org/family-senior-health-center returned HTTP 429. Lawndale was not fetched further, so the subpages most likely to list outside resources, /forcaregivers and /seniors-medicare-help (both linked from /seniors), were not read. (/health-hub was fetched by the same batch loop just after the 429 and returned 200. Its content was not used.)
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (none on pages read; likely resource subpages unreadable) | | | |
Matched: nothing to compare.

---

# Batch C

# Audit C: North Shore keeper senior pages (checked 25 Dec 2026)

Reader: curl -sL -A "Mozilla/5.0" for every fetch, one GET per URL. Sites that refused were not retried by any other route.
How keeper pages were found: homepage menus plus each CivicPlus /sitemap. The CivicPlus /Search pages render their results in JavaScript, so the static HTML had no hits.

## 1. https://www.wilmette.gov/341/Senior-Services
(wilmette.com now redirects: https://www.wilmette.com -> https://www.wilmette.gov/, 200.)
The Senior Services page covers only the Police Department's own Senior Call-In Program, so it has no outside items. The related "Social Services" page (/343) links only to a Village-hosted New Trier Township PDF and does not list senior agencies. The outside items below come from the sister page https://www.wilmette.gov/176/Senior-Subsidized-Housing-Buildings (200).
Items checked: 7

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Gates Manor ... For more information, call 847-256-5040." | Could not verify: the page gives no URL for the building or its manager | n/a | n/a |
| "Mallinckrodt in the Park ... Braeside Community Management ... call 847-504-8004" | Could not verify: no URL given | n/a | n/a |
| "Shore Line Place ... For more information, call 847-251-6212." | Could not verify: no URL given | n/a | n/a |
| "Village Green Atrium ... call 312-663-5447" | Could not verify: no URL given | n/a | n/a |

Matched: the link to "Housing Our Own Wilmette" works, and that site describes "financial assistance to seniors and individuals with disabilities", which agrees with the keeper page (https://housingwilmette.org/, 200). HODC's "847-564-2900" matches "Contact HODC ... 847-564-2900". The Cleland Place link works (https://hodc.org/building/cleland/, 200), and its "eligibility is at 60% of the area median income or less" agrees with "restricted to households at or below 60% of the Area Median Income (AMI)".

## 2. https://www.villageofwinnetka.org — no seniors page found
Items checked: 0
What I looked at:
- the homepage (200)
- the full /sitemap (200): no page title contains senior, aging, older adults, human or social services
- the site search for "senior" (200, but the results load in JavaScript, so the static page had none)
- /208/Resources (Police, 200) and /283/Transit-Options (200): neither mentions seniors
Matched: n/a

## 3. https://www.northbrook.il.us/210/Senior-Services
(The duplicate /727/Senior-Services redirects to /210.) The page itself lists no phone numbers. Its "All Senior Services Listing" link opens a directory of 46 listings: http://il-northbrook.civicplus.com/BusinessDirectoryii.aspx?...lngBusinessCategoryID=22 -> https://www.northbrook.il.us/BusinessDirectoryii.aspx?...ID=22 (200). I audited the outside agencies and facilities aimed at older adults or caregivers in that directory. I skipped Village programs, Village police and fire, and general-public listings (ComEd, food bank, LAF, YMCA, benefits.gov, the IDPH directories).
Items checked: 28

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Emergency Home Response Service (EHRS) Link: EHRS Website [https://www.illinois.gov/aging/CommunityServices/Pages/ehrs.aspx]" | **Dead deep link.** It redirects to the generic state homepage: illinois.gov/aging/...ehrs.aspx -> 301 https://www2.illinois.gov/aging -> 307 https://www.illinois.gov (title "Illinois"). The programme still exists at IDoA as "Emergency Home Response Service (EHRS)", and that page says "older adults must qualify for the Community Care Program (CCP)" | https://ilaging.illinois.gov/programs/ehrs.html | 200 (old link ends on the 200 homepage, not EHRS) |
| "Regional Transportation Authority (RTA) ... Link: Regional Transportation Authority Reduced Fare Permits Page [http://www.rtachicago.org/index.php/rider-resources/reduced-fare/reduced-fare-permits.html]" | **Dead link and renamed agency.** The link goes 301 -> https://nita.illinois.gov/index.php/rider-resources/reduced-fare/reduced-fare-permits.html, which returns 404. The agency's own site now says "The Northern Illinois Transit Authority (NITA), formerly the Regional Transportation Authority". The current page is "Discounted Fare and Ride Free Programs" (https://nita.illinois.gov/riders/free-and-reduced-fare-programs) | https://nita.illinois.gov/ | 404 (old link); 200 (NITA home) |
| "Rosewood Care Center ... Link: Rosewood Care Center Website [http://www.rosewoodnursing.com/care-center-locations/suburban-chicagoland/northbrook/]" | **Dead link: the domain has lapsed.** It redirects with a 302 to "https://www.hugedomains.com/domain_profile.cfm?d=rosewoodnursing.com", a domain-sale page | http://www.rosewoodnursing.com/... | 302 -> 403 (hugedomains) |
| "North Shore Place ... Phone: 888-832-8260" | **Different number.** The operator's property page shows "North Shore Place 1000 Sunset Ridge Rd. Northbrook, IL 60062 Main: 224-326-2600". The 888 number does not appear on the page. Redirect chain: http://www.seniorlifestyle.com/property/north-shore-place/ -> 301 https://... -> 301 https://www.seniorlifestyle.com/property/illinois/north-shore-place/ | https://www.seniorlifestyle.com/property/illinois/north-shore-place/ | 200 |
| "Oakton Community College: Emeritus Program ... Link: [https://www.oakton.edu/conted/find_classes/emeritus/index.php]" | The link no longer reaches a dedicated page. It redirects 301 -> /conted/find_classes/emeritus/ -> 301 https://www.oakton.edu/academics/continuing-education/. That page still offers "Emeritus Program (55+) ... college courses for adults aged 55 and older". The listed "847-635-1600" does appear on the page, but the department line there is "Oakton Continuing Education 847.982.9888". Programme not renamed, so not a finding. | https://www.oakton.edu/academics/continuing-education/ | 200 |
| "WiseUp – Aging with Attitude ... Phone: 847-721-1413 ... [https://nsv.clubexpress.com/content.aspx?sl=1336302328]" | Could not verify. The server sent 302 to "/404.aspx", which then returned 403. This suggests the page has been removed, but the server did not return a plain 404. | https://nsv.clubexpress.com/content.aspx?sl=1336302328 | 302 -> /404.aspx 403 |
| "Consumer Financial Protection Bureau ... The Office of Financial Protection for Older Americans is here to give seniors information" | The link works. It redirects 301 -> https://www.consumerfinance.gov/older-americans/ -> 301 /consumer-tools/educator-tools/resources-for-older-adults/, a page titled "Working with older adults" ("Page last modified May 28, 2026"). It does not name the "Office of Financial Protection for Older Americans"; could not verify whether that office still exists | https://www.consumerfinance.gov/consumer-tools/educator-tools/resources-for-older-adults/ | 200 |
| "Catholic Charities North Regional Services - Family Service Center 1717 Rand Road Des Plaines ... Phone: 847-376-2121" | Could not verify. The homepage the link reaches shows only "Need help right now? Call (312) 655 7700" and no North Regional or Des Plaines details (http -> 301 https) | https://www.catholiccharities.net/ | 200 |
| "AgeOptions ... Phone: 708-383-0258 ... [http://www.ageoptions.org/index.html]" | Unreadable: Sucuri/Cloudproxy JavaScript challenge ("You are being redirected... Javascript is required") | http://www.ageoptions.org/index.html | 307 (bot check) |
| "Alzheimer's Support Group Link: [http://www.alzheimers-illinois.org/support_groups/]" | Could not verify: "Could not resolve host: www.alzheimers-illinois.org" from this environment | http://www.alzheimers-illinois.org/support_groups/ | 000 (DNS) |
| "CJE Adult Day Services ... 847-374-0500"; "CJE Center for Healthy Living ... 773-508-1000"; "CJE Home-Delivered Meals ... 773-508-1000" | Unreadable: 406 Not Acceptable on all three cje.net URLs | https://www.cje.net/adult-day-services ; /life-enrichment/center-healthy-living ; /supportive-resources/food-services/home-delivered-meals | 406 |
| "Coalition of Limited English Speaking Elderly ... 312-461-0812" | Unreadable: http -> 301 https://clese.org/ -> 406 | https://clese.org/ | 406 |
| "North Shore Senior Center ... 847-784-6000"; "Health Benefits Assistance ... 847-784-6040"; "Lifelong Learning Program ... 847-784-6000" | Unreadable: 403 on all nssc.org URLs | https://www.nssc.org/ (and the ?pid=73 / ?pid=3 links) | 403 |
| "North Shore Senior Center: CareOptions ... 847-242-6270 ... [http://careoptions.nssc.org/]" | Unreadable: 409 Conflict | http://careoptions.nssc.org/ | 409 |
| "Northfield Township Food Pantry / Financial Assistance / Dial-A-Ride Program ... 847-724-8300" | Unreadable: 403 Forbidden on all three twp.northfield.il.us URLs | http://twp.northfield.il.us/pantry/ ; /services/general-emergency/ ; /services/dial-a-ride/ | 403 |
| "Northbrook Park District Senior Center 3323 Walters Road ... 847-291-2995" (listed twice; the second listing says "3323 Walters Avenue") | Unreadable: 503 Service Unavailable ("upstream connect error ... connection timeout") | http://www.nbparks.org/facilities_parks/senior-center/ | 503 |
| "Brandel Health & Rehab ... 847-480-6380 ... [http://www.covenantretirement.org/]" | Unreadable: 503 (upstream connection timeout) | http://www.covenantretirement.org/ | 503 |
| "Convenant Village of Northbrook ... 847-480-6380 ... [https://www.covenantnorthbrook.org]" | Unreadable: "Connection reset by peer" | https://www.covenantnorthbrook.org | 000 (TLS reset) |
| "Glen Oaks Nursing and Rehabilitation Center ... 847-498-9320 ... [http://glenoaksrehab.com/index.html]" | Could not verify: "Could not resolve host: glenoaksrehab.com" | http://glenoaksrehab.com/index.html | 000 (DNS) |
| "The Lodge of Northbrook ... 847-772-9100 ... [http://www.lodgeofnorthbrook.com/]" | Unreadable: 301 -> https://thelodgeofnorthbrook.com/ -> 403 | https://thelodgeofnorthbrook.com/ | 403 |
| "Lake Cook Health & Rehab Center ... 847-564-0505"; "Parkinson's Support Group ... 847-509-0927" | Could not verify: the listings give no URL | n/a | n/a |

Matched: NITA's own page lists "Ride Free and Reduced Fare Programs 312-913-3110", which matches the keeper's "312-913-3110". IDoA still runs EHRS under the same name. Oakton still runs the Emeritus Program (55+), and the college number 847-635-1600 appears on Oakton's page.

## 4. https://www.cityhpil.com/resident/senior_center/programs_and_services.php
(Linked from https://www.cityhpil.com/resident/senior_center/index.php, 200. Also audited the sister pages transportation_opportunities.php and dementia_friendly_highland_park.php, both 200. highlandpark.org was not needed; cityhpil.com answered with 200.)
Items checked: 13

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "PACE Handicapped Bus with door to door service – Call PACE at 312.917.4357" | Could not verify. The number does not appear on Pace's paratransit pages. Pace sends ADA paratransit applicants to "the NITA at 312-663-HELP (4357) between 8:30 am and 5:00 pm, Monday through Friday". Other numbers it lists are "800-606-1282" (feedback) and "312-341-8000" (visitor eligibility). The keeper's number may be a typo for 312-663-4357, but I did not confirm this. | https://www.pacebus.com/paratransit (also https://www.pacebus.com/ada-paratransit-service -> 301 https://www.pacebus.com/ada) | 200 |
| "Door-to-Door Medical Transport Van – Call Moraine Township at 847.432.3000"; transportation page: "Moraine Township Door-to-Door Paratransit Van ... seniors (65 years plus) ... Monday - Friday 8:30 AM - 4:00 PM $4.00 and up each way ... within a 15-mile radius ... call 847.432.3000" | Unreadable: 429 Too Many Requests | https://www.morainetownship.org/doortodoor-transportation | 429 |
| "Dementia Friends USA website [https://dfamerica.org/become-a-dementia-friend/]" and the FAQ links "What is dementia?", "What is a Dementia Friendly Community?", "list of dementia resources", "memory-cafe-directory" | Unreadable: 403 on all five dfamerica.org URLs | https://dfamerica.org/ (+ /become-a-dementia-friend/, /what-is-dementia/, /resource-listing/, /memory-cafe-directory/) | 403 |
| "Where is the Lake County Caregiver Resource & Counseling Center? [https://bacoa.org/social-service/caregiver-resource-counseling-center-for-lake-county/]" | Unreadable: 403 | https://bacoa.org/social-service/caregiver-resource-counseling-center-for-lake-county/ | 403 |

Matched: the "Senior Health Insurance Program (SHIP)" name still matches IDoA's "Senior Health Insurance Program" page (https://ilaging.illinois.gov/programs/senior-health-insurance-program.html -> 302/301 -> https://ilaging.illinois.gov/ship.html, 200). The "24/7 helpline" link goes to Alzheimer's Association "24/7 Helpline: 1.800.272.3900" (200). The AgeGuide Dementia Friendly Business link opens a form titled "Dementia Friendly Business Inquiries" (200). The Alzheimer's Society "making your home dementia friendly" PDF loads (200, %PDF).

## 5. https://www.lincolnwoodil.org/464/Social-Service-Resources
(This is the "Senior Resources" block. It is reached from the Police "Social Services" pages /270 and /396, both 200. The "Seniors Matter Rideshare Program" is the Village's own programme and was skipped.)
Items checked: 6

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "CJE Senior Life https://www.cje.net/" | Unreadable: 406 Not Acceptable | https://www.cje.net/ | 406 |
| "North Shore Senior Center https://www.nssc.org/" | Unreadable: 403 | https://www.nssc.org/ | 403 |
| "The Cook County Sheriff Office's WATR program (Wandering Aversion, Training, and Response) ... [https://www.cookcountysheriff.org/departments/community-relations/community-programs/sheriff-wandering-response-program/]" | Unreadable: 403 | https://www.cookcountysheriff.org/departments/community-relations/community-programs/sheriff-wandering-response-program/ | 403 |

Matched: "Make a report for elder abuse IL APS: 866-800-1409" matches IDoA's "Statewide, 24-Hour Adult Protective Services Hotline at: 1-866-800-1409" (https://ilaging.illinois.gov/, 200). The "Illinois Department on Aging https://ilaging.illinois.gov/" link works (200). The "Elderwerks https://www.elderwerks.org/" link works (200).

---

# Batch D

# Audit batch D: North Shore keepers, senior and caregiver pages (checked 25 Dec 2026)

Reader: curl -sL -A "Mozilla/5.0" only. Sites that refused were not retried by any other route.

## 1. https://glenviewpl.org/community-resources/
(HTTP 200. This is a general Community Resources page. Its "Older Adults" section, plus the "North Shore Senior Center Counseling & Therapy" entry under mental health, was audited. The library has no separate seniors page in its menu.)

Items checked: 30

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| SHIP: "Provides free, confidential and objective insurance counseling to people on Medicare and their families regarding Medicare, Medicare supplement insurance, Medicare+Choice products and long-term care insurance." | **Renamed programme.** SHIP page: "Education on your choices for Medicare Parts A and B, Medicare Supplements, Medicare Advantage plans, and much more." Also "Original Medicare vs. Medicare Advantage (Part C)". The page never uses "Medicare+Choice". (Federal law renamed Medicare+Choice to Medicare Advantage in 2003.) | https://ilaging.illinois.gov/ship.html | 200 |
| "North Shore Senior Center Counseling & Therapy [http://Nssc.org]" ... "Phone: 847.784.6000", "161 Northfield Road Northfield, IL 60093" | Could not verify: "Attention Required! \| Cloudflare" | http://Nssc.org | 403 |
| "North Shore Senior Center [https://www.nssc.org/]" ... "Phone: 847.784.6000" | Could not verify: Cloudflare block | https://www.nssc.org/ | 403 |
| "East-Wing Senior Center", "adults 55+", "2400 Chestnut Ave.", "Phone: 847.724.4793" | Could not verify: Cloudflare block | https://glenviewparks.org/facilities/the-east-wing-glenview-senior-center/ | 403 |
| "Social Security Administration" "Phone: 800.772.1213", Mt. Prospect office "866.931.8350", Evanston office "888.371.0791" | Could not verify: "Access Denied" | https://www.ssa.gov/ | 403 |
| "AgeOptions [https://www.ageoptions.org/]" "1048 Lake Street, Suite 300 Oak Park, IL 60301" "Phone: 708.383.0258 or 800.699.9043" | Could not verify: bot check, "Please wait while your request is being verified..." | https://www.ageoptions.org/ | 200 (challenge page) |
| "Senior Only DMV Facilities" "Phone: 800.252.8980 and press 2", "Levy Senior Center 300 Dodge Ave. Evanston, IL 60202" | Could not verify: connection failed, "HTTP/2 stream 1 was not closed cleanly: INTERNAL_ERROR" | https://www.ilsos.gov/services/services_for_seniors/home.html | 000 (no response) |
| Elderwerks "251 E NW Highway Palatine (mall at Hicks and 14)" | Could not verify the address. The homepage does not print it. /contact-us/ redirects to a registration page (/client/user/register.aspx). | https://www.elderwerks.org/ | 200 |

Matched: Village of Glenview Senior Services "2500 East Lake Ave" / "847.904.4366" (source: "2500 East Lake Avenue", "(847) 904-4366"). The link redirects https://www.glenview.il.us/senior-services -> /625/Senior-Services (301 -> 200). The source page also lists counseling, care management, caregiver support and "Adult protective services". Medicare "1.800.633.4227" and "TTY: 1.877.486.2048" match medicare.gov/talk-to-someone ("1-800-MEDICARE (1-800-633-4227)", "TTY users can call 1-877-486-2048"); medicare.gov returned 200. Illinois Department of Aging "800.252.8966" matches "Senior HelpLine: 1-800-252-8966" (200). SHIP "800.252.8966" matches the SHIP page (200). Elderwerks "855.462.0100" matches "855-462-0100" (200). AARP link returned 200. Alzheimer's Association Illinois Chapter "2200 Cabot Dr Suite 460 Lisle, IL 60532" and "24/7 Hour Helpline: 800.272.3900" match "2200 Cabot Drive, Suite 460 Lisle, IL 60532" (contact page) and "Call our 24/7 Helpline anytime: 800.272.3900"; alz.org/illinois returned 200.

## 2. https://www.wnpld.org/home-delivery
(winnetkalibrary.org redirects to https://www.wnpld.org/ (200). The keeper's homebound page is "Home Delivery" (200). It describes only the library's own service and names no outside agency. The library's own site search is a POST form; it was not submitted, and GET /search?keys= returned 404. The Community Resources page, https://www.wnpld.org/community-resources (200), was also checked for older-adult links.)

Items checked: 3 (all on /community-resources)

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "North Shore Senior Center [https://www.nssc.org/]" | Could not verify: Cloudflare block | https://www.nssc.org/ | 403 |
| "New Trier Township [https://www.newtriertownship.com/]" | Could not verify: Cloudflare block | https://www.newtriertownship.com/ | 403 |
| "Northfield Township [https://northfieldtownship.com/]" | Could not verify: Cloudflare block | https://northfieldtownship.com/ | 403 |

Matched: nothing could be confirmed. The Home Delivery page has no outside phone numbers, hours, eligibility figures or links to check.

## 3. https://www.glencoepubliclibrary.org/
Unreadable: TLS/connection reset. curl returned "(35) Recv failure: Connection reset by peer", HTTP 000. No seniors page could be located. Not retried by any other route.

Items checked: 0

## 4. https://www.villageofglencoe.org/
Unreadable: HTTP 403, Cloudflare "Just a moment..." challenge. glencoe.org was not tried, because the rule is not to read around a refusing site.

Items checked: 0

## 5. https://www.parkridge.us/ (no seniors page found)
Where I looked: the homepage menu (200) and Resident Services (/resident_service/index.php, 200); neither has a senior or aging entry. The site search at search.php?q=senior returned 200, but its results load by script, so none appeared. A web search limited to parkridge.us found no seniors page. The nearest page is the Police Social Services page, https://www.parkridge.us/your_government/city_departments/social_services.php (200). It lists "older adult needs" among the social worker's referral areas and links out to Maine Township. That one outside link was checked.

Items checked: 1

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| (no mismatches) | | | |

Matched: the "Maine Township [https://mainetown.com/community/transportation.php]" link is live (200). The page describes the township lift-van rides: "please call the Township Office at 847-297-2510 to make an appointment for a ride".

## 6. https://www.deerfield.il.us/381/Senior-Transit
(Found through the site map. Also checked the hub pages /379/Senior-Services (200) and /513/Senior-Services (200), and the Community page /31/Community (200).)

Items checked: 11

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Patty Turner Senior Center [http://www.deerfieldparks.org/parks-facilities/patty-turner-center/]" (side link on /379 and /381) | **Dead link.** http://www.deerfieldparks.org/parks-facilities/patty-turner-center/ -> 302 -> https://www.deerfieldparks.org/parks-facilities/patty-turner-center/ -> 404. The Park District's current page is "Patty Turner Center (PTC) \| Deerfield Park District" at https://www.deerfieldparks.org/202/Patty-Turner-Center-PTC (200). | https://www.deerfieldparks.org/parks-facilities/patty-turner-center/ | 404 |
| /380/Patty-Turner-Senior-Center (Village redirect page linked from /31/Community) | **Dead link.** /380/Patty-Turner-Senior-Center -> 302 -> http://www.deerfieldparks.org/parks-facilities/patty-turner-center/ -> 302 -> https://... -> 404 | https://www.deerfield.il.us/380/Patty-Turner-Senior-Center | 404 (final) |
| "Senior Center Activities [/380/Patty-Turner-Senior-Center]" on /513/Senior-Services (also the /514/Senior-Center-Activities site-map entry) | **Dead link.** /514/Senior-Center-Activities -> 302 -> /380/Patty-Turner-Senior-Center -> 302 -> deerfieldparks.org/parks-facilities/patty-turner-center/ -> 404 | https://www.deerfield.il.us/514/Senior-Center-Activities | 404 (final) |
| "http://www.deerfieldseniors.org/" (Community page) and site-map entry /388/Patty-Turner-Senior-Center | **Dead link.** /388 -> 302 -> http://www.deerfieldseniors.org/ -> 301 -> https://www.deerfieldparks.org/patty-turner-center/ -> 404 | http://www.deerfieldseniors.org/ | 404 (final) |
| Going Places: "forms are available at their office as well as on their website [http://www.westdeerfieldtownship.org/senior-health-services/]" | **Dead link.** http://www.westdeerfieldtownship.org/senior-health-services/ -> 301 -> https://www.westdeerfieldtownship.org/... -> 301 -> https://westdeerfieldtownship.org/senior-health-services/ -> 404. The programme now lives at https://westdeerfieldtownship.org/transportation-program/ (200). | http://www.westdeerfieldtownship.org/senior-health-services/ | 404 (final) |
| Going Places: "this program is for residents aged 65 and over or disabled, who have mobility challenges" | Could not verify the age figure. The Township page says only "appointment-based transportation service for residents of West Deerfield Township. If you have mobility challenges that prevent or restrict your ability to meet healthcare needs". It gives no age. | https://westdeerfieldtownship.org/transportation-program/ | 200 |
| Going Places: "One way trips are $4 and round trip rides are $6." | Could not verify: the Township page gives no fares | https://westdeerfieldtownship.org/transportation-program/ | 200 |
| Going Places: "Other locations must be within a five-mile radius of the Township." | Could not verify: the Township page gives no radius. It says "we're able to take you to other locations for your treatments and physical therapy" and "Non-medical Trips May be Available, too" (three days in advance). | https://westdeerfieldtownship.org/transportation-program/ | 200 |

Matched: Going Places phone "847.945.0614, ext. 310" matches "CALL (847) 945-0614 Ext. 310 – to schedule a trip". The programme name "Going Places", run by West Deerfield Township, matches, as do pre-registration and medical-appointment rides to area hospitals. The "visit the Township online [http://www.westdeerfieldtownship.org/]" link (also /489/West-Deerfield-Township) resolves through 301 -> 301 to https://westdeerfieldtownship.org/ (200). Naming note, not a finding: the Village calls it "Patty Turner Senior Center", while the Park District's page title is "Patty Turner Center (PTC)". The Village's own Taxi Subsidy Program was skipped as a keeper department.

---


# Fourth round, same session: batches E (suburbs) and F (Chicago North Side wards)

13 more keepers. Batch F: 6 of 7 ward sites refused the reader; the 46th Ward page (Golden Diners 'nearly 70 sites' against DFSS 'Approximately 50') is not used: the worker's own re-read got 429 (not retried) and the office has already had two emails. Batch E: Lake Bluff Transportation page, Senior Car hours (8:45 against Dickinson Hall's 9:00) re-read by the worker, note an-1228lbf; Lincolnshire's own 'Information for Seniors' menu link is 404 (not used: no page of the guide for that town); Des Plaines, Park Ridge Library, Golf, Bannockburn unreadable; Kenilworth's two outside agencies unreadable. Notes ready: 10 of 15.

# Batch E

# Audit batch E (read 25 Dec 2026, one reader: curl -sL -A "Mozilla/5.0")

## 1. City of Des Plaines: https://www.desplaines.org (redirects to https://www.desplainesil.gov/)
Unreadable: HTTP 403 "Access Denied" (Akamai edge, errors.edgesuite.net reference). I could not reach a seniors page. Items checked: 0.

## 2. Village of Lake Bluff (lakebluff.org)
The site has no menu item for seniors. A site search (https://www.lakebluff.org/search?q=senior) found three pages that deal with seniors:
- https://www.lakebluff.org/residents/transportation ("Senior Transportation Options" section)
- https://www.lakebluff.org/government/advisory-boards/78-senior-resources-commission
- https://www.lakebluff.org/departments-services/finance-department/56-senior-property-tax-rebate (this is the Village's own rebate program, so I skipped it. I checked only the outside referral it gives.)

The outside service on these pages is Dickinson Hall, the Lake Forest-Lake Bluff Senior Center, which the City of Lake Forest runs.

### 2a. https://www.lakebluff.org/residents/transportation (HTTP 200)
Items checked: 7
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "Senior Car: Drivers are available on weekdays from 8:45 a.m. - 3:00 p.m." | "Our friendly, professional drivers are available Monday-Friday from 9:00 am to 3:00 pm for local appointments, errands, and visits to Dickinson Hall." (**hours changed**) | https://www.cityoflakeforest.com/departments/dickinson_hall/senior_resources.php | 200 |
| "A handy coupon for 10 rides can be purchased from Dickinson Hall." | Could not verify: the senior center's page does not mention a 10-ride coupon. It says "Rides cost $3 each way, or $2 each way for those enrolled in the Benefits Access Program." | same | 200 |
| "Taxi Vouchers: Subsidized taxi service is offered for residents age 65 and over who do not drive." | Could not verify the "who do not drive" condition. The source says only "a $3 off ride coupon for seniors (65+)". | same | 200 |
| Ride-scheduling contact: a named staff member's direct line and email (not quoted here because it is a private individual's contact) | Could not verify. The center now says "To reserve a ride, please call (847) 234-2209." (the center's main line), and it gives a different staff line for taxi coupons. | same | 200 |

### 2b. https://www.lakebluff.org/government/advisory-boards/78-senior-resources-commission (HTTP 200)
Items checked: 2 (meeting schedule and place, composition). Staff liaison contact not quoted.
No mismatches.

### 2c. https://www.lakebluff.org/departments-services/finance-department/56-senior-property-tax-rebate (HTTP 200)
Items checked: 1 ("Lake Forest/Lake Bluff Senior Center (847-234-2209)").
No mismatches.

Matched: Senior Car "Rides are $3 each way" and "Tips are not accepted" ("Rides cost $3 each way"; "Tipping is not allowed"). Taxi "Trips must begin and end within the Lake Forest High School district", "coupons worth $3 off fare", "Sixteen coupons per 30-day period" ("within the Lake Forest High School District 115 only", "$3 off ride coupon", "16 coupons in a 30-day period"). Commission "Every two months on the 2nd Thursday at 1:00 p.m. (Dickinson Hall, 100 E. Old Mill Road, Lake Forest)" and "7 members, 5 from the City of Lake Forest and 2 from the Village of Lake Bluff" (https://www.cityoflakeforest.com/government/boards_and_commissions/senior_resources_commission.php, 200: "meets every two months, on the second Thursday, at 1:00 pm at Dickinson Hall, 100 East Old Mill Road"; "seven ... five from Lake Forest and two from Lake Bluff"). Senior Center "(847-234-2209)" (Dickinson Hall home page, 200: "100 E. Old Mill Road, Lake Forest, IL 60045 (847) 234-2209").

## 3. Village of Kenilworth: https://www.vok.org/2198/Social-Youth-Services-Resources (HTTP 200)
Note: villageofkenilworth.org (HTTP 200) is not the Village's site. It is a generic WordPress page with only a history, beach and park page. A web search identified the official site as vok.org (CivicPlus). It has no seniors page of its own. The "Senior Resources" tab sits on the Police "Social / Youth Services Resources" page, which I found through the site map (https://www.vok.org/sitemap). The CivicPlus site search loads its results by script, so curl got no results from it.
Items checked: 2 entities (8 data points). The Senior Resources tab lists the North Shore Senior Center, and the General Township Resources tab lists New Trier Township.
| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| "North Shore Senior Center [http://www.nssc.org/] Visit the Website 161 Northfield Road Northfield, IL 60093 Phone: 847-784-6000 [info@nssc.org] Email" | Could not verify: the site was unreadable (Cloudflare "Attention Required!" block page) | http://www.nssc.org/ | 403 |
| "New Trier Township [http://www.newtriertownship.com/] Visit the Website 739 Elm Street Winnetka, IL 60093 Phone: 847-446-8202 Fax: 847-446-1743 [nttinfo@ameritech.net] Email" | Could not verify: the site was unreadable (Cloudflare "Attention Required!" block page) | http://www.newtriertownship.com/ | 403 |
Matched: none (nothing could be verified).

## 4. Village of Lincolnshire (lincolnshireil.gov)
No seniors page found. The site menu ("I Want To > Find") links "Information for Seniors" to https://www.lincolnshireil.gov/i-want-to/find/information-for-seniors, which returns **HTTP 404 "Article not found"**. The link on the site's own search results page returns the same 404. I also searched the site (component/finder) for "senior", "Vernon Township", "aging", "elderly" and "older adults". None of these returned another seniors or caregiver page.
Items checked: 0. Finding: the seniors menu item on every page of the site is a dead link (404).

## 5. Park Ridge Public Library: https://www.parkridgelibrary.org/
Unreadable: TLS/connection reset (curl error 35 "Recv failure: Connection reset by peer", HTTP 000). Items checked: 0.

## 6. Village of Golf / Village of Bannockburn
- Village of Golf, https://www.villageofgolf.us (redirects to https://villageofgolf.us/): Unreadable, connection reset (curl error 35, HTTP 000).
- Village of Bannockburn, https://www.bannockburn.org/: Unreadable, HTTP 403 "Forbidden".
I could not tell which of the two keeps a seniors page. Items checked: 0.

---

# Batch F

# Audit batch F: Chicago wards 40, 46, 39, 41, 45, 44, 43

Fetched 25 Dec 2026 with curl -sL -A "Mozilla/5.0". Each site was tried with one reader only. When a site refused, I did not try another route.

## 40th Ward. https://40thward.org/city-services/seniors-veterans-disabled-people/
Domain: 40thward.org. chicago.gov/ward40 links to https://40thward.org.
Items checked: 0
Unreadable: HTTP 403 "Forbidden" page, no redirect.

## 46th Ward. https://www.46thward.com/senior-resources
Domain: 46thward.com. HTTP 200, no redirect.
Items checked: 19

| item on the keeper page (quoted as printed) | what the primary source says today (quoted) | primary source URL | HTTP status |
|---|---|---|---|
| Golden Diners: "Hot, nutritious lunches are served to older adults (over 60 years of age) at nearly 70 community sites each weekday throughout Chicago." | "Where: Approximately 50 community sites throughout the City of Chicago". The page does not mention weekday or daily service. | https://www.chicago.gov/city/en/depts/fss/supp_info/golden_diners_program.html | 200 |
| Golden Diners eligibility: "older adults (over 60 years of age)" | "Who Can Participate: Adults age 60 and older, and spouses of any age" | https://www.chicago.gov/city/en/depts/fss/supp_info/golden_diners_program.html | 200 |
| SARFS eligibility: "Senior citizens,60 years or older, who meet HUD income eligibility guidelines. For example, $58,250 maximum for a family or household of 2", "Owners or renters (with landlord's permission), living in single family homes or multi-family buildings from1-4 units" | Could not verify. The city's SARFS pages return 404 today. The DOH homeowner services page no longer lists SARFS among its programs; it lists "Home Repair Program", "Emergency Heating Repair Program" and others. The program may have ended, but I could not confirm this. | https://www.chicago.gov/city/en/depts/doh/provdrs/homeowners/svcs/sarfs.html (404); https://www.chicago.gov/sarfs (404 "Not Found"); https://www.chicago.gov/city/en/depts/doh/provdrs/homeowners/svcs.html (200) | 404 / 404 / 200 |
| SARFS "TO APPLY CALL" line: a named staff member's extension. The page does not name the agency. The number is not reproduced here. | Could not verify. The page names no agency, and the city's SARFS page is 404. | n/a | n/a |

Matched: the Metropolitan Family Services link https://www.metrofamily.org/programs-and-services/emotional-wellness/senior-services/ (200, no redirect). The "intake line at 773-371-3745" matches the North Community Center intake, "773-371-3745", at https://www.metrofamily.org/intake/ (200). The programme names and descriptions match the MFS page word for word: Adult Protective Services ("seniors ages 60 and older"), Family Caregiver Support ("seniors older than 60"), Grandparents Raising Grandchildren, Older Caregivers Project, Senior Counseling, and Senior Homeowners Program ("age 60 or older"). The DFSS link https://www.chicago.gov/city/en/depts/fss/provdrs/senior.html is 200. Its "312-744-4016 (Monday through Friday, 9 a.m. to 5 p.m.)" and "Aging@CityofChicago.org" match "Senior Services Hotline 312-744-4016 Monday through Friday 9:00 a.m. to 5:00 p.m." and "Aging@CityofChicago.org". The Golden Diners link is 200 and still on topic. I skipped the medicareplans.com link because it is a private business; it returned 403 anyway.

## 39th Ward. https://aldermannugent.com/ (no seniors page found)
Domain: aldermannugent.com, from directory listings; chicago.gov/ward39 does not link to a ward website.
Items checked: 0
Unreadable: https://aldermannugent.com/ redirects to https://www.aldermannugent.com/ and returns HTTP 403 with a "Checking Your Request" bot check, so I could not reach the site's navigation to find a seniors page. The campaign domain samanthanugent39.com returned HTTP 429 "Too Many Requests". Search results showed no seniors page for this ward.

## 41st Ward. https://chicago41.com/ (no seniors page found)
Domain: chicago41.com, from the Councilmatic listing. This domain is unconfirmed: chicago.gov/ward41 does not link to a ward website.
Items checked: 0
Unreadable: https://chicago41.com/ redirects to https://www.chicago41.com/ and returns HTTP 403 "Checking Your Request". Search results showed no seniors page for this ward.

## 45th Ward. https://www.aldermangardiner.com/senior-resources-details
Domain: aldermangardiner.com.
Items checked: 0
Unreadable: HTTP 403 "Checking Your Request". The same happened at https://aldermangardiner.com/senior-resources, which redirects to https://www.aldermangardiner.com/senior-resources and returns 403.

## 44th Ward. https://www.44thward.org/resources/seniors/
Domain: 44thward.org.
Items checked: 0
Unreadable: HTTP 403, a Cloudflare "Attention Required! ... Sorry, you have been blocked" page.

## 43rd Ward. https://ward43.org/ (no seniors page found)
Domain: ward43.org.
Items checked: 0
Unreadable: https://ward43.org/ redirects to https://www.ward43.org/ and returns HTTP 403 "Checking Your Request". Search results showed no seniors page on ward43.org.

---

