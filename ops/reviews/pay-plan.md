# Independent reading: pay-plan content model (pay-plan-data.js, research/pay-plan-evidence.md)

Branch claude/pay-plan at commit 3054602, read in a clone at /tmp/reader-pay-plan on 13 Dec 2026. No file in the repository was changed.
How I read it: every official page that the evidence file names was fetched again today (34 pages, plus the City of Evanston Senior Social Services page, IRS Publication 503, VA Community Residential Care, the Lovell Medical Foster Home page and VA's $90-rate page). Every live guide the module links to was read in the clone's `_dist`. Every `{F:key}` was resolved from the F block of build-guides.py. All 37 `/guides/<slug>/` links in the module exist on origin/main (`_dist/guides/<slug>/index.html`).

F values used: ccp_line 1-800-252-8966; ccp_assets $17,500; pna $120; hfs_room_board $874 / hfs_double $625.50; 2027: $909 / $652; csra_2026 $143,172; csmna_2026 $4,066.50; partA_deductible $1,736 (2027 $1,776); snf_coins $217 (2027 $222); hospice_zero $0, hospice_rx_copay $5, hospice_respite_coins 5%; va_mapr_aa_single $29,093; va_survivor_aa_single $18,697; va_networth_limit $163,699; va_nh_medicaid_rate $90; adult_day_daily $91; al_median $6,219; inhome_hourly $36. Each one matches the source page as it reads today.

## Wording (rule a)

- The module has one quotation: "responsible party" (CAUTIONS). It is FOUND on the live guide illinois-nursing-home-responsible-party.
- The evidence file has 76 quoted strings. Five are the module's or the brief's own words, not source text: "how to start", "who qualifies", "Mainly people 60 and older", "ask the care coordinator" and "60 and older". The other 71 were checked against today's pages and all are FOUND. Three of them first failed only because of how the page text was extracted, and I then found them myself on the cited page: IRS "…or call 800-906-9887." (the number is a link); City "(847) 866-2919"; Lovell "To be eligible for a MFH…", at https://www.va.gov/lovell-federal-health-care-va/programs-va/va-medical-foster-home-program/ (the evidence file gives no URL for it).
- There are no NEAR MATCH quotations.

## Table: quotations, rules and figures

| # | Module claim | Module's scope | Source's scope (heading / page) | Result |
|---|---|---|---|---|
| 1 | Senior HelpLine {F:ccp_line}, 711 TRS, Mon-Fri 8:30-5 | Anyone in Illinois | ilaging helpline-main: "call our Senior HelpLine at 1-800-252-8966, Monday through Friday, from 8:30 a.m. to 5:00 p.m." | same |
| 2 | HelpLine connects to Care Coordination Unit | Illinois | ilaging CCP "How Do I Access Services?"; helpline "connect you with local care coordination services" | same |
| 3 | SHIP: free Medicare counselling, same line; Evanston appointments 847-866-2919 | People with Medicare and families; Evanston | ilaging SHIP "for Medicare beneficiaries and their caregivers"; City Senior Social Services "To make an appointment with a SHIP volunteer, please call 847-866-2919." | same |
| 4 | City Senior Services 847-866-2919 knows local options, does not provide care | Evanston | guide evanston-who-to-call | same |
| 5 | Ombudsman 1-847-448-8696, the number for residents of "nursing homes, assisted living and Supportive Living" | Evanston care homes, all ages, three settings | City page: the programme serves "people who reside in long-term care facilities (nursing homes)"; "* …a resident as a person 60 or older"; the outside-Evanston referral is for "a nursing home that is NOT located in Evanston". The State programme for assisted living is reached through the HelpLine (guide assisted-living-money-runs-out-illinois) | SCOPE DEFECT (C13) |
| 6 | Legal aid via HelpLine/AAA; "Older adults in Illinois; local service sets its own rules" | Illinois | ilaging legalassistance: no age stated; "contact your local AAA" | same |
| 7 | VA rep "Prepares and files a VA claim with you, free" / CAUTION "accredited representatives … do it free" | Every accredited representative | va.gov: "the services an accredited VSO representative provides … are always free. But an accredited attorney or claims agent can charge you fees" | SCOPE DEFECT (C9) |
| 8 | IDVA service officers free | Veterans, dependents, survivors | veterans.illinois.gov: "free assistance to veterans and their dependents and survivors" | same |
| 9 | TCE 800-906-9887; "Mainly people 60 and older" | Federal | IRS: "particularly for those who are 60 years of age and older" | same |
| 10 | Discharge planner arranges rehab and home health | Hospital patients | guide rehab-hospital… | same |
| 11 | LTC policy: triggers usually two daily activities or cognitive impairment; elimination 20-100 days, family pays first | Policyholders; describes how policies are commonly written | guide LTC (NAIC Shopper's Guide, "how policies are commonly written") | same |
| 12 | Life benefit 50%-80% of face value | ADB options | guide life-insurance (IDOI table) | same |
| 13 | "Many older policies have no such benefit" | All | guide: IDOI says "some older policies may not include one" | correction (C15) |
| 14 | ADB "usually for a terminal illness"; may affect Medicaid, may be taxable | ADB | guide (IDOI) | same |
| 15 | SNF worth: Original Medicare 2026 $1,736 deductible ($1,776 in 2027), days 1-20 $0, $217 ($222) days 21-100, day 101 all | Original Medicare, 2026/2027 | medicare.gov SNF "Costs … in 2026" | same |
| 16 | SNF helps: "in full for the first 20 days and in part after that" | Unqualified: shown to ma_plan too | medicare.gov: "$0 each day after you pay the $1,736 deductible"; "If you're in a Medicare Advantage Plan, you may be charged copayments during the first 20 days" | SCOPE DEFECT (C1) |
| 17 | SNF qualifies: "coverage is limited to 100 days in each benefit period" | Unqualified | medicare.gov: "Part A limits SNF coverage to 100 days in each benefit period." | SCOPE DEFECT (C2) |
| 18 | SNF after "a qualifying hospital stay" | Part A (stated) | medicare.gov: 3 days in a row as an inpatient, observation not counted; "Medicare Advantage Plans may also waive the 3-day minimum" | same (addition R1) |
| 19 | SNF fast appeal, "noon deadline" | SNF | guide medicare-fast-appeal: SNF "no later than noon the day before the termination date listed on the notice" | same (addition R2) |
| 20 | Home health helps: visits "are not a cost to the family" | Unqualified: shown to ma_plan | medicare.gov home health: "You pay nothing for covered services (other costs may apply)"; MA: "check with your plan" | SCOPE DEFECT (C3) |
| 21 | Home health worth: Original Medicare $0; MA check with plan | Scoped | medicare.gov | same |
| 22 | Home health: skilled need, homebound, part-time/intermittent | Medicare | medicare.gov "Who's eligible" | same |
| 23 | MA extras: "like some vision, hearing and dental" | MA plans | medicare.gov compare page | same |
| 24 | MA extras "can … bring some help at home"; "some are only for members with certain conditions" | MA | Not on the cited page | correction (C4) |
| 25 | Medicaid renewal: "the State's page says coverage ends automatically if a renewal is not returned" | Everyone with Medicaid | guide illinois-medicaid-long-term-care: HFS's renewal page "is written for people who get their care through HealthChoice Illinois"; "does not say how renewal works for someone who is not in a HealthChoice Illinois plan" | SCOPE DEFECT (C5) |
| 26 | SLP resident keeps {F:pna} $120 | SLP, Medicaid | HFS fact sheet "contribute all but $120 (PNA)" | same |
| 27 | VA at home: "not a bill to the family" / "some programmes have waiting lists" | VA-enrolled | va.gov LTC: "You may still need to pay a copay for some covered services"; "The service … is available near you". Waiting lists are not on the page | correction (C6) |
| 28 | VA: signed up, VA finds a need | Enrolled Veterans | va.gov LTC | same |
| 29 | VDC budget managed by Veteran | Enrolled Veterans | va.gov geriatrics VDC | same |
| 30 | SLP room and board 2026 $874/$625.50; from 1 Jan 2027 $909/$652 | Illinois SLP | HFS prn261207a | same |
| 31 | SLP 65+, or 22+ with physical disability | Illinois | HFS "(65 +) or … (ages 22-64)" | same |
| 32 | No SLP site in Evanston … Park Ridge | Shown as current | guide: "HFS's Cook County list, read on 17 November 2026" | correction (date, C21) |
| 33 | CCP: 60+, IL resident, citizen/eligible non-citizen, assets ≤ $17,500 (home, car, furnishings exempt), assessed need, apply for Medicaid | Illinois | ilaging CCP "Who Is Eligible?" | same |
| 34 | CCP services: in-home, adult day, emergency response, med dispenser | Illinois | ilaging CCP | same |
| 35 | CSRA $143,172, CSMNA $4,066.50, "2026 standards"; spouse with income gets the difference | Illinois, 2026, community spouse | HFS prn260122a | same (addition R14) |
| 36 | Estate claim with protections while a spouse is alive | Illinois | guide illinois-medicaid-estate-recovery | same |
| 37 | "Call free legal help for people 60 and older" | 60+ | ilaging legalassistance: no age rule. The evidence file itself says the module does not say this | correction (C11) |
| 38 | "many residents start paying privately and apply when their money runs low" | All nursing-home residents | Not on guide illinois-medicaid-pending-nursing-home | correction (C12) |
| 39 | VA pension A&A for someone who "lives in a care setting because of a disability" | Any care setting | va.gov A&A: "You're a patient in a nursing home due to the loss of mental or physical abilities related to a disability" | correction (C7) |
| 40 | MAPR $29,093 / $18,697 "(rates from 1 December 2025)"; net worth $163,699 | Shown as current | va.gov rates: "From December 1, 2025, to November 30, 2026"; still posted 13 Dec 2026 with no newer table | SCOPE DEFECT, year (C8) |
| 41 | $90 for "A Veteran with no dependents in a Medicaid-covered nursing home" | Veteran | va.gov $90 page: "If you're living in a Medicaid-covered nursing facility and you have no dependents", with sections "For Veterans" and "For survivors"; "your facility can't count this monthly payment as income" | same as far as it goes (addition R3) |
| 42 | Caregiver Support Line 1-855-260-3274; stipend only in comprehensive programme | Veteran's caregiver | guide va-caregiver-support-program | same |
| 43 | IL Veterans' Home: charge based only on income, inability to pay doesn't bar admission, max $1,659, 70-100% SC pay nothing, Chicago (773) 794-3763 | Veteran | veterans.illinois.gov Chicago page and FAQ | same |
| 44 | IVH eligibility "with Illinois service credit or a year living in Illinois"; "Husbands and wives are admitted only at the Anna and Quincy homes" | Veteran and spouse | Chicago page: "Entered the service as a resident of Illinois or has been a resident of Illinois for one year immediately preceding…"; "Is disabled … incapable of earning a living". FAQ: spouse/widow "who has no adequate means of support and unable to earn a living is entitled to admission … at Anna and Quincy, based on availability" | SCOPE DEFECT (person/place, C10) |
| 45 | GUIDE respite cap $2,625 for year from 1 July 2026; not in AL; no memory care unit since July 2026; no charge | Original Medicare, dementia | guide medicare-guide-model (CMS) | same |
| 46 | GUIDE "for people … in Original Medicare" | Original Medicare | guide: also "not be in … PACE or hospice", "not a long-term nursing home resident" | same (addition R10) |
| 47 | Hospice $0; up to $5 per prescription; 5% inpatient respite; no room and board | Original Medicare hospice | medicare.gov hospice "Costs", "Room and board" | same |
| 48 | Hospice where the person lives, incl. AL and NH | Medicare | medicare.gov "Facility" | same |
| 49 | Adult day $91/day IL 2025 median | Illinois 2025 | F / CareScout | same |
| 50 | Adult day "fits when nights at home are safe…; does not fit nights alone or wandering" | All | Not on guide adult-day-care…; source: "cannot be home alone during the day" | correction (C17) |
| 51 | Hire family via CCP provider | CCP enrollees | guide illinois-hire-family-member-caregiver | same (addition R6) |
| 52 | Caregiver Resource Center, North Shore Senior Center 847-864-3721 | Evanston & Niles Townships | guide illinois-family-caregiver-support-program | same |
| 53 | Meals "for people 60 and older who have difficulty preparing meals" | 60+ | guide: "older adults age 60 and up"; no other test stated | correction (C16) |
| 54 | Home vs AL: "a shared room costs less"; does not fit "someone who wanders, needs two people to move…" | All | Not on guide home-care-or-assisted-living-illinois | correction (C17) |
| 55 | AL $6,219/month, in-home $36/hour 2025 | Illinois 2025 | F; guide | same (addition R13) |
| 56 | HACC: resident pays 30% of income; 62+, very low income | Ann Rainey, Evanston | thehacc.org: "MUST be 62 years of age or older"; "very low income limit (50% AMI), which is $32,650 for a 1 person household" | same (addition R11) |
| 57 | MSP QMB $1,330/month, assets $9,950, 2026; changes each April; no estate claim for Medicare costs | Illinois 2026, one person | guide illinois-medicare-savings-program (IDoA chart; HFS 3757) | same (addition R7) |
| 58 | DHS Helpline 1-800-843-6154 | Illinois | HFS 3757 | same |
| 59 | Extra Help 2027: $0 premium and deductible, $5.80/$14.40; 2026 limits $23,940/$18,090 one person; automatic with Medicaid/MSP/SSI | Federal, years stated | medicare.gov drug-costs; pub 11445 | same |
| 60 | Tax: care counts "for the person or for a family member who pays" | Any payer | IRS Pub 502: "for yourself, your spouse, or your dependents", plus someone "that would have been your dependent except that" (income, joint return) | SCOPE DEFECT (C14) |
| 61 | Tax: 7.5% of AGI floor, itemised, not what insurance paid | Federal | Pub 502 | same |
| 62 | Medicare does not pay long-term care, at home or in a facility | Medicare | medicare.gov long-term care: "Medicare and most health insurance … don't pay for long-term care services, including care in a nursing home or in the community" | same |
| 63 | VA does not pay room and board in AL | VA | guide va-nursing-home-and-respite-care | same |
| 64 | PACE five regions, no Evanston zip | Illinois | guide illinois-pace-program | same |
| 65 | Money Management Program "free help with paying bills on time" (shown to everyone) | All | guide: "only for two groups: a parent already approved for the Community Care Program, or one with a substantiated Adult Protective Services case, and only in the parts of Illinois a local Program Site actually covers … does not show a Program Site reaching Evanston Township" | SCOPE DEFECT (C18) |
| 66 | Benefits check "can also find property-tax relief, transit and utility discounts and food help" | All | guide illinois-who-to-call supports only Benefit Access (licence plate discount, free transit; 65+ or disability, income-tested) | correction (C19) |
| 67 | ESS: short-term State funds, urgent need, ask the care coordinator | 60+ at home | CSFA 2556: "any senior (age 60+) or APS participant (age 18-59)"; processed by CCUs | same (family finding 6) |
| 68 | VA Medical Foster Homes: VA does not pay; Lovell lists the programme | Veterans | va.gov geriatrics; Lovell page (URL above) | same |
| 69 | DIC A&A added amount | Surviving spouse on DIC | va.gov DIC rates: "Aid and Attendance 421.00", effective 1 Dec 2025 | same (addition R16) |
| 70 | Tag "lines": "Has income or savings limits: the lines are shown" | 8 resources | No line is shown for supportive_living, medicaid_nh_single, hire_family, senior_housing or medicaid_caseworker, and the resident's own limit is not shown for medicaid_nh_spouse | correction (C20) |
| 71 | Pair msp + extra_help automatic | Federal | pub 11445 | same |
| 72 | Pair ltc + tax: only what insurance did not pay | Federal | Pub 502 | same |

## Required corrections (each with the source sentence behind it)

C1. medicare_snf.helps (SCOPE). Replace with: "Under Original Medicare it pays for the rehabilitation stay: $0 a day for the first 20 days after the Part A deductible, and in part after that; a Medicare Advantage plan may charge copayments in the first 20 days." Source (medicare.gov SNF, Costs): "Days 1–20: You pay $0 each day after you pay the $1,736 deductible … If you're in a Medicare Advantage Plan, you may be charged copayments during the first 20 days."

C2. medicare_snf.qualifies (SCOPE). Change "coverage is limited to 100 days in each benefit period" to "Part A limits coverage to 100 days in each benefit period". Source: "Part A limits SNF coverage to 100 days in each benefit period."

C3. medicare_home_health.helps (SCOPE). Replace with: "With Original Medicare, covered part-time skilled nursing and therapy visits cost nothing (Medicare.gov adds that other costs may apply); in a Medicare Advantage plan, ask the plan." Source: "You pay nothing for covered services (other costs may apply)"; "If you get your Medicare benefits through a Medicare Advantage Plan (Part C) or another Medicare health plan, check with your plan for more information about your home health benefits."

C4. ma_extras.helps / qualifies. The cited page names only "some vision, hearing and dental services". Replace helps with: "Depending on the plan, extras such as some vision, hearing and dental services can lower other bills; whether a plan offers any help at home is a question for the plan." Remove "some are only for members with certain conditions", or cite an official page that says it.

C5. medicaid_caseworker.qualifies (SCOPE). Replace with: "Answer every Medicaid renewal letter. HFS's renewal page, which is written for people in a HealthChoice Illinois health plan, says: 'If you do not respond, your coverage will automatically end.' For anyone else, ask the DHS caseworker how renewal works." Source: guide illinois-medicaid-long-term-care, quoted in row 25. The evidence file's medicaid_caseworker row must record the same scope.

C6. va_health_home. In helps, change "so it is not a bill to the family" to "though a copay may apply to some services". In qualifies, change "some programmes have waiting lists" to "a service is offered only where it is available near the Veteran". Source (va.gov LTC): "You may still need to pay a copay for some covered services"; "The service (or space in the care setting) is available near you".

C7. va_pension_aa.what. Change "or lives in a care setting because of a disability" to "or is a patient in a nursing home because of a disability". Source (va.gov A&A): "You're a patient in a nursing home due to the loss of mental or physical abilities related to a disability".

C8. va_pension_aa.worth / qualifies (SCOPE, year). Change "(rates from 1 December 2025)" to "(VA's rates for 1 December 2025 to 30 November 2026; VA had not posted the next year's rates when this was read on 13 December 2026)". Give the net worth limit the same period. Source (va.gov rates): "From December 1, 2025, to November 30, 2026, the net worth limit … is $163,699."

C9. DOORS.va_rep.does and CAUTIONS.va_fee (SCOPE). Change to: "A Veterans Service Organization's accredited representative or a State service officer prepares and files a VA claim with you, free; an accredited attorney or claims agent can charge fees." Change the caution to: "Accredited Veterans Service Organization representatives and Illinois service officers file VA claims free; ask before paying anyone." Source: "the services an accredited VSO representative provides on your VA benefit claims are always free. But an accredited attorney or claims agent can charge you fees for their services."

C10. il_veterans_home.qualifies and SET_ASIDE il_veterans_home.why (SCOPE, person and place). Replace with: "Honorably discharged with qualifying service, who entered the service as an Illinois resident or lived in Illinois for the year before applying, and who because of disability is unable to earn a living; admission depends on a bed. The State's FAQ says a husband, wife or widow of such a Veteran who lived in Illinois for the year before applying and has no adequate means of support is entitled to admission at the Anna and Quincy homes, based on availability." Remove "only" from both places. Sources: the Chicago page Eligibility section and the homes FAQ, quoted in row 44.

C11. medicaid_nh_spouse.start. Delete "for people 60 and older". The legal-assistance page states no age rule, and the evidence file says the module does not use it. Also correct the evidence file's statement that the module does not say "60 and older".

C12. medicaid_nh_single.what. Delete "many residents start paying privately and apply when their money runs low". The cited guide does not say it, and it reads as spend-down advice, which the owner's rule excludes. A sourced alternative from the guide: "Eligibility usually begins with the month of application and can reach back up to three months before it (two months from 1 January 2027)."

C13. DOORS.ombudsman.who and phone_note (SCOPE). Replace who with: "Residents 60 or older of long-term care facilities in Evanston (the City's page names nursing homes), people considering a move to one, and their families." In phone_note, change "For a home outside Evanston" to "For a nursing home outside Evanston". Add: "For assisted living or Supportive Living, reach the State's Long-Term Care Ombudsman Program through the Senior HelpLine, 1-800-252-8966." Sources: the City page, quoted in row 5; guide assisted-living-money-runs-out-illinois: "reach it through the Senior HelpLine at 1-800-252-8966 (711 TRS)". The page prints the number only as the link tel:18474488696, so "847-448-8696" is the plainer form.

C14. tax_medical.what (SCOPE, person). Replace with: "Part or all of the cost of care can count as a medical expense on a federal tax return: on the person's own return, or on the return of a family member who pays, if the person was that family member's dependent (or would have been except for their income)." Source (Pub 502): "for yourself, your spouse, or your dependents"; "You can include medical expenses you paid for an individual that would have been your dependent except that: The person received gross income of $5,200 or more in 2025 …"

C15. life_benefit.qualifies. Change "Many older policies" to "Some older policies". Source (guide, IDOI): "some older policies may not include one in their terms".

C16. meals.qualifies. Replace with: "For people 60 and older, the Department's page says; it states no income test, and the local provider decides." Source (guide): "home-delivered meals are for older adults age 60+. It does not state an income test".

C17. adult_day.qualifies, home_or_al.what and home_or_al.qualifies. Remove the unsourced fit rules ("nights at home are safe", "wandering", "needs two people to move", "a shared room costs less than a private one"), or cite an official source for them. Sourced replacements: adult day is for older adults who "cannot be home alone during the day due to a physical, social and/or mental impairment" (IDoA, on the adult-day guide); "Original Medicare doesn't pay for 24-hour-a-day care at home, so overnight help at home is paid for some other way" (home-care guide).

C18. ALSO.money_management (SCOPE). Replace with: "The Volunteer Money Management Program: free volunteer help with a budget and bills for low-income older adults already in the Community Care Program or with an Adult Protective Services case, where a local site covers the area. The State's list did not show one reaching Evanston Township, so ask the Senior HelpLine." Restrict `show` accordingly, or keep it shown to all with this wording. Source: the guide's Short answer, quoted in row 65.

C19. ALSO.benefits_check. Remove "property-tax relief … utility discounts and food help", which the linked guide does not support, or cite official pages for them. Sourced replacement: "The Benefit Access Program (a licence plate discount and free rides on public transit, for people 65 or older or with a disability, under an income limit); apply online, with help on 1-800-252-8966."

C20. TAGS.lines. "the lines are shown" is not true for supportive_living, medicaid_nh_single, medicaid_caseworker, hire_family or senior_housing, nor for the resident's own limit in medicaid_nh_spouse. Either show the line from the live guide (for example the $17,500 resource disregard on illinois-medicaid-long-term-care, or HACC's "$32,650 for a 1 person household"), or change the tag to "Has income or savings limits".

C21. supportive_living.qualifies. Date the list claim: "the State's Cook County list, read on 17 November 2026, showed none in Evanston …" (guide wording).

C22. Evidence file. (a) In the ltc_policy/door legal row, correct the "60 and older" statement (see C11). (b) In the medicaid_caseworker row, add the HealthChoice Illinois scope (see C5). (c) Add the Lovell MFH URL: https://www.va.gov/lovell-federal-health-care-va/programs-va/va-medical-foster-home-program/. (d) Record the VSO-only scope of "always free" (see C9).

## Recommended additions (not defects; apply them like corrections, and a later session verifies them)

R1. medicare_snf. "You don't have to pay the Part A deductible for skilled nursing facility care if you already paid it for care you got in a hospital during the same benefit period." "Time you spend at the hospital under observation or in the emergency room before you're admitted doesn't count toward the 3-day" stay. "Medicare Advantage Plans may also waive the 3-day minimum inpatient hospital stay." (medicare.gov SNF; Original Medicare, except the last sentence, which is about MA.)
R2. medicare_snf, for a missed noon deadline (fast-appeal guide). In a Medicare health plan: "you can request a fast reconsideration from your plan". With Original Medicare: "you can still ask the BFCC-QIO to review your case, but different rules and time frames apply".
R3. va_pension_aa and the $90 pair. The rate also applies to a survivor with no dependents (va.gov $90 page, section "For survivors"), and "your facility can't count this monthly payment as income toward your cost of care. You would keep the full $90 for personal expenses."
R4. supportive_living. HFS notice of 8 May 2026 (on the guide): "any admission criteria requiring potential residents to pay privately for a set period prior to applying for Medicaid is not allowed"; a private-pay resident later found eligible at admission is refunded the excess. HFS fact sheet: "Each Medicaid-eligible resident must have income equal to or greater than the current SSI". The guide names the closest dementia care setting: Asbury Court, Des Plaines.
R5. medicaid_nh_spouse and medicaid_nh_single (Illinois). Eligibility "usually begins with the month you apply" and can reach back up to three months before it (two months from 1 January 2027). The application goes to DHS, with a needs screening through the Department on Aging or DHS (guide illinois-medicaid-pending-nursing-home).
R6. hire_family. The provider "may choose to hire any family member (including a spouse) … who meets qualifications, passes a background check, completes 24-hours of pre-service training, and agrees to be supervised by the provider" (IDoA, on the guide). This matters to a wife caring at home.
R7. msp. "Add $25 to incomes because Illinois automatically disregards $25" (IDoA chart, 2026), and Medicare.gov: "Even if you don't think you qualify, you should still apply."
R8. ltc_policy. If a claim is refused: the IDOI Consumer Assistance line (866) 445-5364; complaints must be made in writing; "Illinois law allows 21 days for an insurer or agent to respond to a complaint" (guide). Also: "Companies don't pay for care provided by family members" (Shopper's Guide, on the guide).
R9. life_benefit. "Illinois law also lets life insurance companies pay up to 75% of the policy's face value for some specific medical conditions, such as heart attack, Alzheimer's Disease, or major organ transplant" (IDOI, on the guide). This matters to a family facing dementia.
R10. guide_model. Not for someone in hospice, PACE or a Medicare Advantage plan, or a long-term nursing home resident (guide). Hospice and GUIDE both appear for "memory", so the module should say they do not combine.
R11. senior_housing. HACC, Ann Rainey Apartments: the "very low income limit (50% AMI), which is $32,650 for a 1 person household". This needs a guide figure or an F key first.
R12. tce. In Evanston, AARP Foundation Tax-Aide runs at the Evanston Public Library, Jan-April (847-448-8600 or 311), for "simple returns only. For more complex returns, please seek paid tax assistance." (City Senior Social Services page.) An itemised medical deduction may fall outside that, so the family should ask first.
R13. home_or_al. Give the guide's monthly in-home figure next to the hourly one: "$6,864 is based on 44 hours of care a week" (CareScout 2025, on the guide). An hourly figure set against a monthly one misleads.
R14. medicaid_nh_spouse. "The CSMNA and CSRA will increase every year"; "The CSRA determination only occurs once" (HFS prn260122a). The 2027 figures arrive in January.
R15. va_mfh. va.gov geriatrics: "The charge for a Medical Foster Home is about $1,500 to $3,000 each month based on your income and the level of care you need." This needs an F key or a guide first.
R16. dic_aa. va.gov DIC rates (effective 1 Dec 2025): the added Aid and Attendance amount is $421.00 a month. This needs an F key or a guide first.

## Read as a family that believes it cannot afford care

1. News (widow on Social Security, assisted living): Supportive Living exists, Medicaid pays the care, room and board is $874 a month and she keeps $120. But no site is near Evanston, the module gives no phone number for the State's list or for HFS (fact sheet: 217-782-0545 or 844-528-8444), and it does not say her income must be at least the SSI amount or that a site may not make her pay privately first (R4). She cannot tell whether to call.
2. Missing number: the tag "Has income or savings limits: the lines are shown" appears on Medicaid and Supportive Living rows that show no line. She is left to guess whether her savings are under the $17,500 Illinois disregard (C20).
3. Spend-down: medicaid_nh_single says "many residents start paying privately and apply when their money runs low". That reads as advice to spend down first, which the owner's rule keeps out of the tool. Retroactive eligibility (R5) is the actionable fact instead (C12).
4. Wife whose husband needs a nursing home: the first step is "Call free legal help … or the Senior HelpLine". The legal door has no direct number, and the HelpLine then refers her to an Area Agency on Aging. One named number would help: the guide gives AgeOptions, 708-383-0258, for suburban Cook. Her protected allowances (CSRA $143,172, CSMNA $4,066.50) will be news, but they are 2026 figures and change in January (R14).
5. Wife caring at home: the module does not tell her that she herself can be the paid Home Care Aide (R6).
6. Emergency Senior Services: "ask the care coordinator". A family not yet in the Community Care Program has no care coordinator. The first step should be: call the Senior HelpLine and ask for the Care Coordination Unit.
7. Widow of a Veteran: the pension amounts are labelled as from 1 December 2025 with no end date, though VA's period ended 30 November 2026 (C8). She is not told that the $90 nursing-home rate also applies to survivors and is hers to keep (R3). The DIC and Medical Foster Home rows give no amount (R15, R16). She is not told that a survivor must not have remarried; the guide says so.
8. Widow of a Veteran, Illinois Veterans' Home: "Husbands and wives are admitted only at Anna and Quincy" reads like a closed door. The State's actual rule (entitled, based on availability, if without adequate means of support) is narrower in some ways and more open in others (C10).
9. Any family filing a VA claim: "Never pay anyone" together with "accredited representatives … do it free" could lead a family to trust an accredited attorney who charges (C9).
10. Reads like a promise: medicare_snf ("in full for the first 20 days") and medicare_home_health ("not a cost to the family") read as guarantees to a parent in a Medicare Advantage plan (C1, C3). va_health_home "not a bill to the family" ignores VA copays (C6).
11. Being asked about money: the PRINT worksheet ("What comes in each month", "The difference") is on paper and private. That is acceptable, but a page that says it "asks nothing about money" should present it as optional.
12. Advice to cut back: home_or_al's "a shared room costs less than a private one" and the fit rules (wandering, nights alone) are unsourced, and to a family they read as advice to accept less care (C17).
13. Tax row: a widow on Social Security often itemises nothing. The row says so, but it sends her to TCE without saying that the Evanston Tax-Aide site takes simple returns only (R12).
14. Senior housing: "very low income" with no figure. The HACC page's $32,650 for one person would let her tell at once whether to apply (R11).

Quotations checked: 72. Claims scope-checked: 72. Scope defects: 10. Corrections required: 22.
Verdict: publish-ready after corrections (10 open scope defects, among them Medicaid renewal applied beyond HealthChoice Illinois, Original Medicare cost rules shown to Medicare Advantage members, VA fee-free claim applied to attorneys and agents, and Pub 502 dependent rule; none needs new research beyond the pages already cited, and recommended additions R1-R16 should follow)

Reader: agent in cse_014eaiSbLZMYG1dJtje7PdiL
Corrections applied: claude/pay-plan 24731d8, 2026-12-13, cse_014eaiSbLZMYG1dJtje7PdiL (C1-C22; C20 by changing the tag text, lines to be shown in stage 2; R1-R16 not applied, carried to stage 2)
