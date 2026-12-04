# F685: Chronic-disease programs that meet older adults weekly (DSMES, CDSMP, A Matter of Balance, cardiac and stroke follow-up) in Evanston and the North Shore, as PJ08 referrers

## Source

Read on 4 Dec 2026 with curl or a web fetch of each organization's own page (web searches were used only to find the pages):

- skokieparks.org: home page and /programs/active-adults-60 (Skokie Park District, Active Adults 60+)
- glenviewparks.org: home page and /facilities/the-east-wing-glenview-senior-center/ (Glenview Park District, The East Wing)
- mortongroveparks.com: /adult-programs/ and /contact-us/ (Morton Grove Park District)
- prparks.org/Activities/General-Interest/Senior-Activities (Park Ridge Park District, S.T.A.R.)
- saintfrancisevanston.org: home page, /events/ and /contact-us/ (Saint Francis Hospital, Evanston, now part of Prime Healthcare; the old Ascension Evanston heart page returns 404)
- healthcare.ascension.org/illinois/specialty-care/cardiology/specialties/cardiac-rehabilitation (the Ascension Illinois cardiac rehab page, which no longer covers Evanston)
- northshore.org stroke-support-group-events PDF (Endeavor Health stroke support group, Evanston and Highland Park hospitals)
- nm.org/patients-and-visitors/classes-and-events/mended-hearts-chicago (Northwestern Medicine)
- Could not be read today: eriefamilyhealth.org /healtheducation/ and /diabetes (HTTP 503, Retry-After 3600), nbparks.org (503 or connection failure), winnetkacommunityhouse.org (no response), lung.org Better Breathers Club Park Ridge/Niles event page (404).
- The evidence-based workshop side (A Matter of Balance, Take Charge/CDSMP, Tai Ji Quan, Bingocize, AgeOptions/Illinois Pathways, McGaw YMCA, Illinois Extension virtual CDSMP) was studied earlier the same day in F633 (ops/strategy/F633-workshop-hosts.md). It is not repeated here; the table carries its verdicts forward.

## The idea

The groups that meet older adults every week for a chronic condition (diabetes classes, balance workshops, cardiac and stroke follow-up) see people at the moment their health starts to shape where and how they will live. If such a group hands out resource sheets, a one-page who-to-call sheet fits that pile. The question was who runs these groups near Evanston, whether they hand out sheets, and whether each publishes a general address.

## Us today

- PJ08 has about 50 email items in growth.json "ready" and 17 records in growth.json "orgs". Endeavor Health (WATCH, no general route), AgeOptions/Illinois Pathways (WATCH, no North Shore workshop), City of Evanston Senior Services/Levy Center, North Shore Senior Center, CJE, North Suburban YMCA and Maine Township are already covered there.
- F633 (4 Dec) found no A Matter of Balance or CDSMP series in the study area from Dec 2026 to mid-2027.
- The who-to-call PDF answered HTTP 200 (168,645 bytes) on 4 Dec 2026.

## The gap

There are few such programs here, and they rarely publish an address. In this area the disease-specific weekly groups (diabetes education, stroke and cardiac support) are run by hospital systems. Their pages give a phone line, a portal or a named coordinator, never a general inbox: Endeavor (already listed), Saint Francis/Prime and Northwestern Medicine. No program page anywhere says it hands out outside resource sheets. The only weekly older-adult program that has a general address and is not yet a referrer is the Skokie Park District Active Adults 60+. It is a fitness and social program with balance classes and a monthly Medicare 101 drop-in, not a disease programme. Earlier notes recorded it as phone only. Its footer does carry a general address.

## One test

Proposal em-1209a (ops/proposals/skokie-park-district-active-adults.md), not before 9 Dec 2026. The metric is a reply, or at least 1 arrival tagged em-1209a, within 21 days of sending. Kill date: 21 days after sending with neither. The skokieparks.org route then closes, and the park-district channel is not repeated for Glenview or Northbrook.

## Needs Joseph

Nothing.

## Not applied, and why

- Hospital programs (diabetes education, cardiac rehab, stroke support) are not contacted through named coordinators' addresses or communications staff, because the rules allow only published general addresses. Endeavor is also already a referrer record.
- Senior living providers that run wellness programs (CJE, Mather) are left out. A proposal from a Westminster Place employee to a competing provider is low fit (as in growth.json for CJE).
- Contact forms (Morton Grove Park District, Glenview Park District home page) are never submitted.

## Programs checked

| Program (who runs it) | What its own page shows, 4 Dec 2026 | Resource sheets? | Published general address? | Verdict and reason |
|---|---|---|---|---|
| Active Adults 60+, Oakton Community Center (Skokie Park District) | Weekly 60+ classes, including Dynamic Strength & Balance and Tai Chi Chih (the page cites blood pressure and balance). Also a free monthly Medicare 101 drop-in, "health and wellness fairs" and the Prime Times guide. | The page mentions no outside resource sheets. It offers its own brochure. | Yes, info at skokieparks.org (footer). | ACT: a weekly 60+ audience on Evanston's border with a general address, and not yet a referrer. Proposal em-1209a. |
| The East Wing Glenview Senior Center (Glenview Park District) | Chair yoga, Sit and Be Fit, Tai Chi; a Health and Education Series on some Wednesdays; blood pressure checks; SHIP Medicare help. | Not mentioned. | No. Only staff members' named addresses; the home page has a form and phone. | WATCH: reopens if a general address is published. Glenview senior services are also contracted to North Shore Senior Center, which is already a referrer. |
| Morton Grove Park District adult programs | "No activities found"; the programs are in the PDF activity guide; Club Fitness. | Its "Important Phone Numbers" and "Community Links" links point to its own pages. | No. Contact form and phone only. | DROP: no older-adult program on the page and no general address. Morton Grove Family and Senior Services is already a referrer. |
| S.T.A.R. senior activities (Park Ridge Park District) | Senior activities; one foot-health talk with a diabetes section. A Matter of Balance ran in fall 2026 and is over (F633). | Not mentioned. | No. Phone and a contact page link. | DROP: outside the Evanston/North Shore area and no general address. |
| Saint Francis Hospital, Evanston (Prime Healthcare) | The events page lists only a hiring event. No diabetes education, cardiac rehab, stroke or support-group page was found. The Ascension heart page for Evanston returns 404. | Not mentioned. | No. Only named communications staff and the main phone. | DROP: no weekly program on its own pages, no general address. Reopens if Prime posts classes on saintfrancisevanston.org/events. |
| Stroke support group and diabetes/endocrinology classes (Endeavor Health, Evanston and Highland Park hospitals) | The stroke group is for survivors, families and caregivers and has covered community resources. Its PDF says events are currently virtual. | Topics include "resources available within the community". No sheet is named. | No. The contact is a named coordinator. | DROP: Endeavor is already in growth.json (WATCH, no general route). |
| Diabetes groups: Managing My Diabetes, Diabetes Month-by-Month, Diabetes Prevention (Erie Family Health, Evanston/Skokie Health Center) | Could not be read: the site returned HTTP 503 all day. A search snippet shows an 8-week weekly group for established patients and a health-promotion department inbox. | Unknown. | Possibly a department inbox, not verified on its own page today. | WATCH: recheck the Erie pages when they load. It qualifies only if its own page shows that inbox and an Evanston/Skokie location. |
| Mended Hearts Chicago (national nonprofit; listed by Northwestern Medicine) | No meeting place or schedule; no North Shore location. | "Educational forums"; no sheet named. | No. Only Northwestern Medicine's general phone. | DROP: not North Shore, no general address. |
| Diabetes education (Northwestern Medicine, Lake Forest) | No Lake Forest diabetes class page was found; NM diabetes pages list west and south suburban sites. | - | - | DROP: no program page in the area. |
| Better Breathers Club, Niles site (American Lung Association) | The event page returns 404 today. | - | - | DROP: page gone; run by a national association through a facilitator. |
| Northbrook Park District senior center (Northbrook Community Center) | The site returned 503 or failed to connect all day. | Unknown. | Unknown. | WATCH: unread; recheck. |
| Winnetka Community House | The site did not respond. | Unknown. | Unknown. | WATCH: unread; recheck. |
| A Matter of Balance, Take Charge/CDSMP, Bingocize series (AgeOptions/Illinois Pathways; Evanston Public Library aha!; McGaw YMCA; Illinois Extension virtual CDSMP; CJE; Mather) | Covered in F633 on the same day: no 2026-27 series in the study area. | The CDSMP book only (Extension, virtual). | See F633. | Carried forward from F633 (WATCH or DROP); AgeOptions, Levy Center/City of Evanston, NSSC and CJE are already referrer records. |

## Verdict: act

One program qualified: the Skokie Park District Active Adults 60+. Its proposal is em-1209a, from 9 Dec 2026. Every disease-specific weekly program in the area is run by a hospital with no general inbox, is already listed (Endeavor), or could not be read today (Erie, Northbrook, Winnetka). Reopens when Erie Family Health's pages load, or when a North Shore A Matter of Balance or CDSMP series appears on ilpathwaystohealth.org.
