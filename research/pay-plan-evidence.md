# Pay plan: evidence for the content model (stage 1)

Built by the ESCG worker, task ACQ-905, 13 Dec 2026, for `pay-plan-data.js` on branch `claude/pay-plan`.
Specification: `ops/proposals/pay-plan-brief-2026-12-12.md` (version 2) on `ops/operator-state`.

How this was read. Official pages were read on 13 Dec 2026 by the worker and by three research sub-agents that
fetched each page and returned the words quoted below. The worker re-read the pages marked (W) itself that day.
Where a sentence in the module rests on a live guide, the guide is named: its own sources and checks
(`check-guides.js`, the quotation checker, an independent reader) already cover it, and the figures it carries are
listed in the resource's `guide_figures` so the stage-2 figures test can find them on that guide. Every other figure is
an F key from `build-guides.py`.

## Doors

| Door | Phone in the module | Page and words |
|---|---|---|
| Senior HelpLine | {F:ccp_line} = 1-800-252-8966 | ilaging.illinois.gov home and /programs/ccp.html: "Senior HelpLine: 1-800-252-8966 (711 TRS)". /resources/helpline-main.html: "We can help you locate services in your community, evaluate your needs and answer your questions"; "Monday through Friday, from 8:30 a.m. to 5:00 p.m." Care Coordination Units: /programs/ccp.html "Community Care Program services are coordinated on a community level by local organizations" |
| SHIP | 1-800-252-8966; Evanston 847-866-2919 | ilaging.illinois.gov/ship.html: "a free statewide health insurance counseling service for Medicare beneficiaries and their caregivers", "1-800-252-8966". City of Evanston Senior Social Services page: "To make an appointment with a SHIP volunteer, please call 847-866-2919." Same page: help applying for the Benefit Access Program, "(847) 866-2919" |
| City of Evanston Senior Services | 847-866-2919 | Live guide evanston-who-to-call: "Senior Services division, 847-866-2919, knows the local options for older adults, though it does not provide care itself." |
| Long-Term Care Ombudsman (W) | 1-847-448-8696 | cityofevanston.org .../long_term_care_ombudsman.php: "Ombudsman Hotline", "ombudsman@cityofevanston.org", link "tel:18474488696" (the number is printed only as that link); "If you have questions or concerns regarding a nursing home that is NOT located in Evanston, please call the number listed below and you will be referred to the Ombudsman office in the correct jurisdiction." Stage 2 must show the number as the page links it, and the reader should confirm the format is acceptable. |
| Legal aid (W) | via 1-800-252-8966 | ilaging.illinois.gov/programs/legalassistance.html: "provides funding to local Area Agencies on Aging (AAA) to contract with legal aid representatives"; "Legal aid representatives may help with a wide variety of civil law issues."; "To learn what is available in your area, contact your local AAA using our map tool." The page states no age rule, so after the reader's correction C11 the module nowhere says "60 and older" for legal aid (the brief did). |
| VA accredited representative / IDVA service officer | none (lookup) | va.gov/get-help-from-accredited-representative/: "the services an accredited VSO representative provides on your VA benefit claims are always free. But an accredited attorney or claims agent can charge you fees for their services." Scope: "always free" covers VSO representatives (and State service officers), not attorneys or claims agents; the door and the caution say so. veterans.illinois.gov/serviceoffices.html: "trained and accredited by the US Department of Veterans Affairs", "to provide free assistance to veterans and their dependents and survivors". No phone printed. |
| IRS TCE (W) | 800-906-9887 | irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers: "To locate the nearest VITA or TCE site near you, use the VITA Locator Tool or call 800-906-9887." Sub-agent: "particularly for those who are 60 years of age and older" (module: "Mainly people 60 and older"). |
| Discharge planner | none | Live guide rehab-hospital-or-nursing-home-rehab-medicare. |

## Resources

| Resource | Rests on |
|---|---|
| ltc_policy | Live guide long-term-care-insurance-assisted-living-illinois (benefit triggers, elimination period "20, 30, 60, 90 or 100 days"). |
| life_benefit | Live guide life-insurance-pay-for-assisted-living-illinois (IDOI: "You should check with your insurance agent or company to find out if this option is available"; Medicaid warning; 50% to 80% of face value). Selling, surrender and loans are not in the module. |
| medicare_snf | F partA_deductible(_2027), snf_coins(_2027); live guide rehab-hospital-or-nursing-home-rehab-medicare ("Part A limits SNF coverage to 100 days in each benefit period"; plan copayments in the first 20 days). |
| medicare_home_health | Live guide medicare-home-health-care ("You pay nothing for covered home health services"; skilled need and homebound). |
| ma_extras | medicare.gov compare-original-medicare-medicare-advantage: "Plans may also offer extra benefits that Original Medicare doesn't cover – like some vision, hearing and dental services." The page says nothing about calling the plan; the "how to start" step is the module's, and the SHIP referral rests on the same site's "Contact your local State Health Insurance Assistance Program (SHIP)". |
| medicaid_caseworker | F pna; HFS SLP resident fact sheet; live guide illinois-medicaid-long-term-care (renewal: "If you do not respond, your coverage will automatically end."). Scope: that HFS page is written for HealthChoice Illinois plan members; the module says so and sends everyone else to the DHS caseworker. |
| va_health_home | va.gov/health-care/about-va-health-benefits/long-term-care/ (Homemaker and Home Health Aide: signed up for VA health care, VA finds the need, available nearby); va.gov/geriatrics Veteran-Directed_Care: "Veterans in this program are given a budget for services that is managed by the Veteran or the Veteran's representative", "find out if it is available in your location"; live guides va-home-based-primary-care-and-aide and va-veteran-directed-care-program. |
| supportive_living | hfs.illinois.gov SLP resident fact sheet: "Medicaid will pay the remainder"; "All SLP residents will have a monthly room and board charge"; "contribute all but $120 (PNA)"; "older persons (65 +) or persons with physical disabilities (ages 22-64)". Notice prn261207a: "$874.00 ... to $909.00", "$625.50 ... to $652.00". F hfs_room_board, hfs_double, _2027, pna. Cook County list and dementia settings: live guide (list read 17 Nov 2026). |
| ccp | ilaging.illinois.gov/programs/ccp.html: "helps older adults who might otherwise need nursing home care"; "60 years old or older"; "have non-exempt assets of $17,500 or less"; services In-Home, Adult Day, Emergency Home Response, Automated Medication Dispenser. F ccp_assets, ccp_line. |
| medicaid_nh_spouse | HFS notice prn260122a, "Prevention of Spousal Impoverishment Standards for 2026": CSRA "$143,172.00", CSMNA "$4,066.50". F csra_2026, csmna_2026. Estate recovery protections: live guide illinois-medicaid-estate-recovery. Note: a sub-agent saw an ilaging PDF snippet giving a different resource figure; it was not opened. The HFS notice is the State's Medicaid agency and matches F. |
| medicaid_nh_single | Live guide illinois-medicaid-pending-nursing-home. |
| va_pension_aa | va.gov/pension/veterans-pension-rates/ and survivors-pension-rates/, read 13 Dec 2026: still "From December 1, 2025, to November 30, 2026"; $29,093 Veteran A&A no dependents; $18,697 surviving spouse A&A no dependents; net worth limit $163,699. All equal F. VA has not posted the next year's rates, so F is unchanged; stage 2 re-reads before the PR. |
| va_caregiver | Live guide va-caregiver-support-program (Caregiver Support Line 1-855-260-3274). |
| il_veterans_home (W) | veterans.illinois.gov chicago-veterans-home.html: "Phone: (773) 794-3763"; "(NOTE: The inability to contribute to the cost of care does not prevent admission into the Home.) The monthly cost is based only on the monthly income of the Veteran and spouse and does not include other assets." homes-faq.html: "maximum monthly contribution is $1,659"; "70%-100% service-connected disability rating ... do not pay a monthly maintenance charge"; spouses "entitled to admission to the Illinois Veterans' Homes at Anna and Quincy, based on availability". $1,659 and 70%-100% also stand on live guide va-nursing-home-and-respite-care. |
| guide_model | cms.gov GUIDE model page: "up to $2,500 annually per eligible patient". Live guide medicare-guide-model-dementia-care: payment paper "The annual respite cap is $2,625" for the year from 1 July 2026; residential-community and memory-care limits. |
| hospice | F hospice_zero, hospice_rx_copay, hospice_respite_coins; medicare.gov/coverage/hospice-care: "You can usually get Medicare-approved hospice care in your home or other facility where you live"; "Medicare doesn't cover room and board if you get hospice care in your home or if you live in a nursing home". |
| adult_day | F adult_day_daily (CareScout 2025); ilaging CCP page (Adult Day Service); live guide adult-day-care-medicare-illinois-va. |
| hire_family | Live guide illinois-hire-family-member-caregiver. |
| caregiver_support | Live guides illinois-family-caregiver-support-program and evanston-respite-care (North Shore Senior Center, 847-864-3721); the number confirmed on 13 Dec 2026 on ilaging.illinois.gov/programs/caregiver/crc2.html (round 2, R7). |
| meals | Live guide illinois-home-delivered-meals. |
| home_or_al | F al_median, inhome_hourly, adult_day_daily; live guide home-care-or-assisted-living-illinois. |
| senior_housing | Live guide independent-living-evanston ("the resident pays 30% of their income toward rent"); thehacc.org. |
| msp | hfs.illinois.gov HFS 3757 brochure (programmes QMB, SLMB, QI-1; "1-800-843-6154"). The brochure's own income table says "2023 levels" and is not used; the 2026 lines ($1,330, $9,950) stand on live guide illinois-medicare-savings-program, from the Department on Aging's 2026 chart. |
| extra_help | medicare.gov/basics/costs/help/drug-costs ("pay Medicare drug coverage (Part D) premiums, deductibles, coinsurance, and other costs"); 2026 limits and 2027 costs on live guide medicare-extra-help-prescription-drug-costs. |
| tax_medical | irs.gov/publications/p502: "You can include in medical expenses the cost of medical care in a nursing home, home for the aged, or similar institution"; qualified long-term care services; live guide assisted-living-tax-deduction-parent (7.5% floor, reimbursed amounts excluded). |
| quote_questions | Live guides assisted-living-quote-checklist-illinois and assisted-living-money-runs-out-illinois. |

## Pairs

| Pair | Rests on |
|---|---|
| msp + extra_help (W) | medicare.gov publication 11445: "You automatically qualify for Extra Help if you qualify for Medicaid, one of the Medicare Savings Programs, or SSI." |
| medicare_snf then Medicaid | Live guide rehab-hospital-or-nursing-home-rehab-medicare; medicare.gov long-term-care: "Medicare doesn't pay for long-term care". |
| va_pension_aa reduced by Medicaid nursing home | F va_nh_medicaid_rate; live guide va-aid-and-attendance-benefit. |
| hospice beside room and board | medicare.gov hospice page, above. |
| ltc_policy and tax_medical | Live guide assisted-living-tax-deduction-parent: "You can't include medical expenses that were paid by insurance companies or other sources." |
| ccp + adult_day; ccp + hire_family | ilaging CCP page; live guide illinois-hire-family-member-caregiver. |
| life_benefit and Medicaid | Live guide life-insurance (IDOI: "you may become ineligible for Medicaid or other governmental benefits"). |

## Also worth asking about (one-line rows)

- Emergency Senior Services (W): omb.illinois.gov CSFA 2556: "Demonstrate an urgent financial need that is significantly affecting the participant's ability to remain in their current HCBS place of residence"; "Funds are meant to provide short-term assistance and are not meant to be utilized on an ongoing basis"; requests are processed by Care Coordination Units. Hence "ask the care coordinator". Income and asset lines exist (200% of the 2025 poverty level; liquid assets $17,500) but are not shown: the row carries no figure.
- VA Medical Foster Homes: va.gov/geriatrics Medical_Foster_Homes: "A Medical Foster Home can serve as an alternative to a nursing home"; "Medical Foster Homes are not provided or paid for by VA." Lovell FHCC lists a programme (https://www.va.gov/lovell-federal-health-care-va/programs-va/va-medical-foster-home-program/: "To be eligible for a MFH, Veterans need to be enrolled in home based primary care, and a home needs to be available."). The national page's charge range is not shown (not in F, no live guide).
- DIC with Aid and Attendance: va.gov survivor-rates page: added amount when "You have a disability and need help with regular daily activities (like eating, bathing, or dressing)". The amount is not shown (not in F, no live guide).
- PACE: live guide illinois-pace-program; HFS designated-organizations page read 13 Dec lists no Evanston zip code.

## Found but not built, and why

- Illinois Department of Insurance as a door: no consumer-facing page was read on 13 Dec (only a provider-complaint page). Refused claims go to the legal aid door instead. Next session: read idoi.illinois.gov's consumer complaint page and add the door.
- Child and Dependent Care Credit (IRS Publication 503) for a parent at adult day: the qualifying-person rule was read (W: "Physically or mentally not able to care for oneself", a person who lived with you more than half the year), but the work-related and dependency tests were not read in full, and no live guide covers it. Needs its own guide before it can be a resource.
- Illinois Home Services Program (under 60): its pages are on dhs.state.il.us (not in PRIMARY_HOSTS) and returned 503/404 on 13 Dec. Needs the owner: a new source host.
- HUD Section 202: hud.gov confirmed "62 years of age or older"; "very low income" was not found on the page read; the Evanston HACC row already covers subsidised senior housing locally.
- VA Community Residential Care: va.gov says Veterans "pay for their rent from VA compensation, VA pension, Social Security or other retirement or income sources"; no local programme page was read. Candidate for the next session.
- Illinois income-tax credit for family caregivers: brief, 12 Dec: no enacted credit (bills in House Rules). Not listed.
- NOT IN THE TOOL by the owner's rule: reverse mortgages, selling or renting a home, life settlements and viatical settlements, annuities, spending down.

## No fifth question

An age question was weighed. The ages that matter (60, 62, 65 or 22-64 with a physical disability) sit inside each
resource's "who qualifies" line; almost every family using the tool is past them.

## Reader round 1 (13 Dec 2026)

An independent reader (agent in cse_014eaiSbLZMYG1dJtje7PdiL) reviewed commit 3054602: packet ops/reviews/pay-plan.md
on ops/operator-state. 72 quotations found; 10 scope defects; 22 corrections required, all applied in the next
commit with the source sentences the packet gives. New sources used by the corrections: medicare.gov SNF Costs ("If
you're in a Medicare Advantage Plan, you may be charged copayments during the first 20 days"); medicare.gov home
health ("You pay nothing for covered services (other costs may apply)"); va.gov long-term care ("You may still need to
pay a copay for some covered services"; "The service (or space in the care setting) is available near you"); va.gov
A&A ("You're a patient in a nursing home due to the loss of mental or physical abilities related to a disability");
IDVA homes FAQ (spouse and widow admission at Anna and Quincy, "based on availability"); IRS Pub 502 (dependants and
"would have been your dependent except that"); live guides illinois-medicaid-pending-nursing-home (backdating, "from 3
months to 2 months" from 1 January 2027), illinois-benefit-access-program, illinois-money-management-program,
home-care-or-assisted-living-illinois ("Original Medicare doesn't pay for 24-hour-a-day care at home") and
adult-day-care-medicare-illinois-va ("cannot be home alone during the day due to a physical, social and/or mental
impairment").

C20 (tags): the tag now reads "Has income or savings limits". Stage 2 must show each programme's own line where a live
guide or F carries it (CCP {F:ccp_assets}; MSP and Extra Help 2026 lines; VA net worth; Medicaid's $17,500 resource
disregard on illinois-medicaid-long-term-care) and say "the agency gives the current line" where none is published.
Removed as unsourced: the fit rules for adult day and help at home (nights alone, wandering, two-person help) and "a
shared room costs less". The brief wanted them from levels-of-senior-care-explained; the next round may add them only
with that guide's own sentences.
Recommended additions R1 to R16 in the packet are not applied in this round; they go to stage 2's task.

## Reader round 2 (13 Dec 2026)

The verify reader (agent in cse_014eaiSbLZMYG1dJtje7PdiL) checked 24731d8: 33 changed sentences, all but six held;
reopened on six points, all fixed together in the next commit: the Illinois Veterans' Homes FAQ sentence now follows
the FAQ ("A widow, widower, or spouse of an honorably discharged veteran who was a resident of the State of Illinois
for a continuous period of one (1) year immediately before applying who has no adequate means of support and unable to
earn a living is entitled to admission to the Illinois Veterans' Homes at Anna and Quincy, based on availability.");
the set-aside line names widowers; the tax row names a husband or wife who pays (IRS Pub 502, section Spouse); the
money-management row drops "free" (no source states the cost) and says "substantiated"; the Benefit Access row gives the
State's disability rule ("at least 16 and totally and permanently disabled", live guide illinois-benefit-access-program).

## Stage 2 additions (13 Dec 2026, ESCG worker ACQ-906, cse_014eaiSf7ZNZU6f38xHVDBQr)

Applied from the packet's recommended additions and family findings, each resting on the live guide the resource links
to (read in this branch's _dist on 13 Dec 2026, built from main's text) or on the packet's own source sentence:
- supportive_living.qualifies, SSI floor (R4): guide illinois-supportive-living-program, HFS: "The minimum income that a
  SLP participant can have should be equal to the SSI amount. This is to ensure they can pay for the room and board
  amount and receive their PNA."
- supportive_living.qualifies, private pay first not allowed (R4): same guide, HFS provider notice of 8 May 2026: "any
  admission criteria requiring potential residents to pay privately for a set period prior to applying for Medicaid is
  not allowed". No community is named (brief: independence), so the packet's dementia-site name is left out.
- supportive_living.start, HFS numbers (family finding 1): same guide: "HFS's resident fact sheet points families to its
  Bureau of Long-Term Care: 217-782-0545, or 844-528-8444 toll free."
- medicaid_nh_spouse.worth (R14): guide illinois-medicaid-long-term-care: "One exception, in HFS's words: \"The CSRA
  determination only occurs once.\""; the same guide says figures copied once a year has passed should be checked.
- medicaid_nh_spouse.qualifies, the savings line (C20): same guide: HFS's resource disregard rule (89 Ill. Adm. Code
  120.382) leaves uncounted, in the medical program for people who are aged, blind or disabled (AABD MANG), "$17,500 for
  a single person or married couple, along with any dependents." guide_figures: $17,500.
- medicaid_nh_single.qualifies (C20): the linked guide (illinois-medicaid-pending-nursing-home) prints no savings figure,
  so the row says the DHS caseworker or the Senior HelpLine gives the current lines.
- hire_family.qualifies (R6): guide illinois-hire-family-member-caregiver, the Department: providers "may choose to hire
  any family member (including a spouse), a Power of Attorney, representative payee, legal guardian, friend or neighbor"
  as a Home Care Aide; the relative must meet the Department's conditions.
- msp.qualifies (R7): guide illinois-medicare-savings-program, the IDoA chart: "Add $25 to incomes because Illinois
  automatically disregards $25". guide_figures: $25.
- ltc_policy.qualifies and start (R8): guide long-term-care-insurance-assisted-living-illinois: "Companies don't pay for
  care provided by family members during or after the elimination period."; "Its Consumer Assistance line is (866)
  445-5364, but complaints must be made in writing".
- life_benefit.worth (R9): guide life-insurance-pay-for-assisted-living-illinois, IDOI: "Illinois law also lets life
  insurance companies pay up to 75% of the policy's face value for some specific medical conditions, such as heart
  attack, Alzheimer's Disease, or major organ transplant." guide_figures: 75%.
- guide_model.qualifies (R10): guide medicare-guide-model-dementia-care: "must have Medicare Parts A and B and not be in a
  Medicare Advantage plan, PACE or hospice".
- home_or_al.worth (R13): guide home-care-or-assisted-living-illinois: "its monthly figure of $6,864 is based on 44 hours
  of care a week". guide_figures: $6,864.
- medicare_snf.qualifies (R1): guide rehab-hospital-or-nursing-home-rehab-medicare: the deductible "is not charged again
  if your parent already paid it for a hospital stay in the same benefit period"; "Time spent under observation or in
  the emergency room before admission does not count".
- medicare_snf.start (R2, as corrected in reader round 3): Medicare.gov Fast appeals, "In other settings:" (the SNF
  noon deadline): "If you miss the deadline for requesting a fast appeal from the BFCC-QIO, you can request a fast
  reconsideration from your plan, but services will only be covered if there's a decision issued in your favor." The
  late BFCC-QIO review sentence stands under "In a hospital:" only, so it is not used for a skilled nursing facility;
  for Original Medicare after a missed SNF deadline the page says nothing, and the row follows the guide
  medicare-fast-appeal-hospital-rehab-discharge: "ask the BFCC-QIO named on the notice, or 1-800-MEDICARE, straight away" (reader round 4). Medicare.gov SNF: "Medicare Advantage Plans may also waive the 3-day minimum inpatient hospital stay."
- also.ess (family finding 6): the first step for a family not yet in the Community Care Program is the Senior HelpLine
  and its Care Coordination Unit (the door already sourced for the CCP assessment); the CSFA page names the Care
  Coordination Units as the route.
- US spelling: "programme", "counsellor", "centre", "itemised", "licence" changed to the site's US forms (check-guides.js
  rule); no quotation contained one.

Not applied, and why: R3 ($90 for survivors) and R16 (DIC Aid and Attendance amount) and R15 (Medical Foster Home charge)
rest only on va.gov pages not carried by a live guide or F; R11 (HACC income limit) likewise; each needs an F key or a
guide first. R12 (Tax-Aide at the Evanston Public Library, simple returns only) rests on a City page no live guide
carries. The legal door: no official page read prints a direct legal-aid number for suburban Cook; the Department's
page routes through the Area Agency on Aging, as the door already says. Adult day and help-at-home fit rules: not added
(no sentence of levels-of-senior-care-explained was applied in this round).

## Reader round 3 fixes (13 Dec 2026)

All findings of round 3 fixed together: the SNF late-appeal sentence limited to what Medicare.gov says for other
settings; the $17,500 disregard no longer said to sit "beside" the spouse protections (the guide's source does not say
how they combine: ask the DHS caseworker); medicaid_nh_single names only the DHS caseworker for the current limits and
gives the $17,500 disregard from illinois-medicaid-long-term-care; pay-plan-figures.js now carries the keys named in
pay-plan.js too (nh_semi was missing and a nursing-home plan failed to build), and the screen test builds every plan from
that file; the tag text is printed as TAGS has it (C20); the unsourced benefits-check line under the calls is removed
(C19); the rehab cost line says days 21 to 100 and from day 101 all costs; hospice is shown again for assisted living and
help at home (the row says it can be given there); the Medicare Advantage 3-day waiver is added (R1).

## Supervising review, round 1 (13 Dec 2026): sources read for the changes

Read on 13 Dec 2026 by the worker (session cse_014eaiSd9vT54Rsbjvu1yjzW), with a research agent for the first pass and the
quoted sentences re-read by the worker on the page itself.

- M5, Supportive Living (hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html): "All countable income minus allowable
  deductions (medical expenses, health insurance premiums, personal needs allowance (PNA), and SLP room and board) will be used
  to calculate the patient liability/group care credit." "The only time a SLP resident will not have a GCC is when their
  income is equal to the SSI amount." "Additionally, all excess resources will be counted towards the cost of care." The page
  prints no savings figure: the $17,500 is Medicaid's rule for people who are aged, blind or disabled as the live guide
  illinois-medicaid-long-term-care carries it (and F's ccp_assets has the same value). Bureau of Long-Term Care: "217-782-0545
  or 844-528-8444 (toll free)".
- M9, Chicago Veterans' Home (veterans.illinois.gov/services-benefits/homes/chicago-veterans-home.html): "Those residents who
  qualify for the Aid & Attendance allowance from the US DVA will pay an additional Aid & Attendance charge, in addition to the
  monthly maintenance charge." "The Aid & Attendance charge is equal to the amount of the allowance provided by the US DVA."
  "Phone: (773) 794-3763".
- M8, Home Services Program: dhs.state.il.us/page.aspx?item=29738 says "We serve people with severe disabilities under age 60
  ... (For those 60 and over, please contact the Illinois Department on Aging.)" dhs.state.il.us is not in PRIMARY_HOSTS, so
  no row; the comment is corrected and the Community Care Program's limits say someone under 60 is outside it.
- S1, IRS Publication 503 (irs.gov/publications/p503): "You (and your spouse if filing jointly) must have earned income during
  the year." "You must pay child and dependent care expenses so you (or your spouse if filing jointly) can work or look for
  work." A qualifying person includes "A person who wasn't physically or mentally able to care for themselves, lived with you
  for more than half the year, and either: Was your dependent, or Would have been your dependent except that..." "You can
  count the cost of care provided outside your home if the care is for your dependent under age 13 or any other qualifying
  person who regularly spends at least 8 hours each day in your home."
- S2: neither the resident fact sheet nor a live guide states that Illinois Medicaid does not pay in a licensed assisted
  living community outside the Supportive Living Program; the line is not added (answered in the pull request).
- S6, City of Evanston (cityofevanston.org/.../senior_services/benefit_access_program.php): "City's Senior Services office
  (847) 866-2919"; "Please call Senior Services at (847) 866-2919 if you need help accessing this information." The Senior
  Services index page did not print the number on 13 Dec, so the call links the Benefit Access page.

### S9: every telephone number in the tool and the page that prints it (13 Dec 2026)

| Number | Where the tool uses it | Page that prints it, read 13 Dec 2026 |
|---|---|---|
| 1-800-252-8966 | Senior HelpLine, SHIP, legal aid route, meals | ilaging.illinois.gov: "Senior HelpLine: 1-800-252-8966 (711 TRS)"; ilaging.illinois.gov/ship.html: "711(TRS) 1-800-252-8966" |
| 847-866-2919 | City of Evanston Senior Services; SHIP appointments | cityofevanston.org Benefit Access Program page: "(847) 866-2919" (City Senior Social Services page, as in section Doors) |
| 1-847-448-8696 | Ombudsman (dispute row) | City ombudsman page: the Ombudsman Hotline link is tel:18474488696; the page shows the link text, not the digits |
| 800-906-9887 | IRS Tax Counseling for the Elderly | irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers: "call 800-906-9887" |
| (866) 445-5364 | Long-term-care policy refusals | idoi.illinois.gov/consumers.html: "Consumer Assistance Hotline 866-445-5364" |
| 1-800-843-6154 | DHS Helpline (Medicare Savings Program application) | dhs.state.il.us page item=29738 footer: "IDHS Help Line 1-800-843-6154" (not an approved host; the number is also on the live guide illinois-medicare-savings-program) |
| 217-782-0545, 844-528-8444 | Supportive Living questions | HFS resident fact sheet (above) |
| 1-855-260-3274 | VA Caregiver Support Line | va.gov/family-and-caregiver-benefits: "Caregiver support line: 855-260-3274" |
| (773) 794-3763 | Illinois Veterans' Home at Chicago | Chicago Veterans' Home page (above) |
| 847-864-3721 | North Shore Senior Center's Caregiver Resource Center | Department on Aging, Caregiver Resource Centers, Regions 7-13 (ilaging.illinois.gov/programs/caregiver/crc2.html), read 13 Dec 2026 (round 2, R7): "Evanston & Niles Townships North Shore Senior Center - Niles 7900 N. Milwaukee Avenue, Suite 2-20B Niles, Illinois 60714 847-864-3721". Also the live guide evanston-respite-care. The row's official link is now that page. |

## Round 2 (supervising review of 13 Dec 2026, ops/reviews/pay-plan-supervisor-2.md)

Read on 13 Dec 2026 by the worker (session cse_014eaiSb52UMJaQZ9XzVPA78).

- R6, the dependent-care also row: IRS, Free tax return preparation for qualifying taxpayers
  (irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers): "Many sites offer free tax help to people who
  need assistance in preparing their own tax returns, including: People who generally make about $70,244 or less". The row
  carries the figure with this page and these words in its `figures` list, and tools/test_pay_plan.js now requires every
  dollar figure in an also row to be an F value, a figure of the resource the row stands for, or listed this way.
- R7, 847-864-3721: see the telephone table above (Department on Aging, Regions 7-13).
- R4, Supportive Living (hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html, as quoted under M5 above): "Additionally,
  all excess resources will be counted towards the cost of care." The row now quotes these words and says before them, in
  plain words, that savings above the amount Medicaid leaves uncounted go toward paying for the care.
