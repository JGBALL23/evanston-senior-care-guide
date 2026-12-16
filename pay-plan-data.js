/* PAY PLAN: the content model of the rebuilt payment tool (stage 1 of 3).
   Brief: ops/proposals/pay-plan-brief-2026-12-12.md (version 2) on the
   ops/operator-state branch. Evidence for every sentence, figure, phone
   number and pair: research/pay-plan-evidence.md in this branch.

   DATA ONLY. Stage 2 builds the tool that reads it. Nothing here asks about
   money: the four questions name a kind of care, a marriage, military
   service and what the person already has. Programs that look at income
   or savings show their own line; the family compares itself in private.

   Figures: "{F:key}" is a value from the F block of build-guides.py, filled
   in at build time so the two can never disagree. Any other figure in this
   file stands word for word on the live guide the resource links to, and is
   listed in guide_figures so the stage-2 figures test can find it there.

   Matching, as data: a resource is on the main list when EVERY key of
   `show` that the family answered contains one of its answers ("unsure" and
   "rather_not" never rule a resource out). `set_aside` rows move it to
   "Set aside for now" with their reason and what would change it.
   `fit` names, in the order given, the answers that the "why it may fit
   you" line quotes back to the family. Order on the plan: group order
   below, then `rank` (lower first). */
(function (root) {
  "use strict";

  const QUESTIONS = [
    {
      id: "care",
      ask: "What kind of help is being considered?",
      why_asked: "Each kind of care is paid for by different programs.",
      multi: false,
      choices: [
        { id: "home", label: "Help at home" },
        { id: "adult_day", label: "Adult day (a day program)" },
        { id: "assisted", label: "Assisted living" },
        { id: "memory", label: "Memory care" },
        { id: "nursing", label: "A nursing home" },
        { id: "rehab", label: "Short rehabilitation after a hospital stay" },
        { id: "unsure", label: "Not sure" }
      ]
    },
    {
      id: "married",
      ask: "Is the person married?",
      why_asked: "Some programs protect a husband or wife who stays at home.",
      multi: false,
      choices: [
        { id: "spouse_home", label: "Yes, and the husband or wife will stay at home" },
        { id: "both_need", label: "Yes, and both need care" },
        { id: "single", label: "No (single, divorced or widowed)" },
        { id: "rather_not", label: "Rather not say" }
      ]
    },
    {
      id: "service",
      ask: "Did the person or their husband or wife serve in the military?",
      why_asked: "Veterans and their surviving husbands and wives have programs of their own.",
      multi: false,
      choices: [
        { id: "self", label: "The person served" },
        { id: "spouse", label: "Their husband or wife served (living or not)" },
        { id: "no", label: "No" },
        { id: "unsure", label: "Not sure" }
      ]
    },
    {
      id: "has",
      ask: "What does the person already have? Tick what applies.",
      why_asked: "What someone already has is often the first thing that can pay.",
      multi: true,
      max_ticks: 6,
      choices: [
        { id: "medicare", label: "Medicare" },
        { id: "ma_plan", label: "A Medicare Advantage plan" },
        { id: "medicaid", label: "Medicaid (a medical card from the State)" },
        { id: "ltci", label: "A long-term-care insurance policy" },
        { id: "life", label: "Life insurance" },
        { id: "va_health", label: "VA health care" },
        { id: "unsure", label: "None, or not sure" }
      ]
    }
  ];
  /* No fifth question. An age question was weighed (brief: allowed only if
     it changes the list for a real share of families). The age rules that
     matter here (60 for the Community Care Program, 65 or 22 with a
     disability for Supportive Living, 62 for HUD and HACC housing) sit
     inside each resource's "who qualifies" line instead: nearly every
     family using a senior-care guide is past them. There is no row for
     the State's Home Services Program for people under 60: its pages are on
     dhs.state.il.us, not an approved source host (evidence file), so the
     Community Care Program's limits say plainly that someone under 60 is
     outside it (supervising review, 13 Dec 2026, M8). */

  const TAGS = {
    open: "Does not look at income or savings",
    lines: "Has income or savings limits"
  };

  const GROUPS = [
    { id: "already", title: "What the person may already have" },
    { id: "pays", title: "Programs that can pay for the care itself" },
    { id: "lower", title: "Lower-cost ways to get the same help" },
    { id: "bills", title: "Help with other bills, which leaves more for care" },
    { id: "quote", title: "Questions that can lower a quote" }
  ];

  /* THE DOORS: free people who do the checking. Phone numbers exactly as the
     official page prints them (evidence file, section Doors). */
  const DOORS = [
    {
      id: "helpline",
      name: "Illinois Senior HelpLine (Illinois Department on Aging)",
      phone: "{F:ccp_line}",
      phone_note: "711 TRS for deaf and speech-impaired callers. Monday to Friday, 8:30 a.m. to 5 p.m.",
      who: "Anyone in Illinois asking for an older adult.",
      does: "Connects you to the local Care Coordination Unit, which does the Community Care Program assessment (help at home, adult day, emergency response), and to meals, caregiver support and a check of other benefits.",
      say: "My mother (or father) needs more help and we are worried about the cost. Can you connect us to the Care Coordination Unit for an assessment, and tell us what else we should check?",
      /* M4: what to say fits the care chosen; "Not sure" keeps the general script. */
      say_by_care: [
        { care: ["assisted", "memory", "nursing"], say: "My mother (or father) may need assisted living, memory care or a nursing home, and we are worried about the cost. Can you explain Supportive Living, the Medicaid application and any assessment we need?" },
        { care: ["home", "adult_day"], say: "My mother (or father) needs more help at home (or a day program), and we are worried about the cost. Can you connect us to the Care Coordination Unit for a Community Care Program assessment?" }
      ],
      ask_for: "The HelpLine's own staff, or the Care Coordination Unit",
      have: ["The person's address and date of birth", "Their Medicare and any Medicaid card", "A short list of what they need help with each day"],
      guide: "/guides/illinois-community-care-program/",
      official: "https://ilaging.illinois.gov/"
    },
    {
      id: "ship",
      name: "Senior Health Insurance Program (SHIP)",
      ask_for: "A SHIP counselor",
      phone: "{F:ccp_line}",
      phone_note: "The same Senior HelpLine; in Evanston, SHIP volunteers see people by appointment at the Levy Senior Center: 847-866-2919.",
      who: "People with Medicare and their families.",
      does: "Free, unbiased Medicare counseling: the Medicare Savings Program, Extra Help, what a plan covers and how to compare plans.",
      say: "We want help checking whether my parent could get the Medicare Savings Program or Extra Help, and what their plan covers for care.",
      have: ["The Medicare card and any plan card", "A list of medicines"],
      guide: "/guides/illinois-senior-health-insurance-program/",
      official: "https://ilaging.illinois.gov/ship.html"
    },
    {
      id: "evanston",
      name: "City of Evanston Senior Services",
      phone: "847-866-2919",
      local: "If the person lives in Evanston",
      who: "Evanston residents and their families.",
      does: "Knows the local options for older adults in Evanston, including help through the Levy Senior Center; it does not provide care itself.",
      say: "My parent lives in Evanston and needs more help. What local programs should we know about?",
      have: ["The person's Evanston address"],
      guide: "/guides/evanston-who-to-call/",
      /* S6: the page the number was read on (13 Dec 2026). */
      official: "https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_services/benefit_access_program.php"
    },
    {
      id: "ombudsman",
      name: "Long-Term Care Ombudsman",
      phone: "1-847-448-8696",
      phone_note: "The City of Evanston's Ombudsman Hotline (the number its page links; also ombudsman@cityofevanston.org). For a nursing home outside Evanston, the same line refers you to the right office. For assisted living or Supportive Living, reach the State's Long-Term Care Ombudsman Program through the Senior HelpLine, {F:ccp_line}.",
      local: "For a care home in Evanston",
      who: "Residents 60 or older of long-term care facilities in Evanston (the City's page names nursing homes), people considering a move to one, and their families.",
      does: "Speaks up for a nursing home resident, free, when money runs out, a move-out is threatened or a bill or a right is in dispute.",
      say: "My parent lives in a care community and we have a question about their rights over a bill or a move.",
      have: ["The contract or the notice you were given"],
      guide: "/guides/assisted-living-money-runs-out-illinois/",
      official: "https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_services/long_term_care_ombudsman.php"
    },
    {
      id: "legal",
      name: "Free legal help for older adults (Department on Aging's legal aid network)",
      ask_for: "The legal aid service for your area",
      phone: "{F:ccp_line}",
      phone_note: "Ask the Senior HelpLine, or the local Area Agency on Aging, for the legal aid service in your area.",
      who: "Older adults in Illinois; the local legal aid service sets its own rules.",
      does: "Legal aid paid for through the Department on Aging: a denial, an appeal, and questions about a home, savings or a husband's or wife's income that this tool does not touch.",
      say: "My parent is older and we have a legal question about paying for care. Who is the legal aid service for our area?",
      have: ["Any letter of denial and its date"],
      guide: null,
      official: "https://ilaging.illinois.gov/programs/legalassistance.html"
    },
    {
      id: "va_rep",
      name: "A VA-accredited representative or an Illinois Department of Veterans' Affairs service officer",
      phone: null,
      phone_note: "Find a State service officer by county on the Illinois Department of Veterans' Affairs page, or an accredited representative on VA's page.",
      who: "Veterans and their husbands, wives and surviving husbands and wives.",
      does: "A Veterans Service Organization's accredited representative or a State service officer prepares and files a VA claim with you, free; an accredited attorney or claims agent can charge fees.",
      say: "We want to apply for VA pension with Aid and Attendance (or another VA benefit). Can you help us file?",
      have: ["The discharge papers (DD214)", "The marriage certificate for a husband or wife", "A note from a doctor about the help needed each day"],
      guide: "/guides/va-aid-and-attendance-benefit/",
      official: "https://www.va.gov/get-help-from-accredited-representative/",
      official_2: "https://veterans.illinois.gov/serviceoffices.html"
    },
    {
      id: "tce",
      name: "IRS Tax Counseling for the Elderly",
      phone: "800-906-9887",
      phone_note: "To find the nearest VITA or TCE site, as the IRS page prints it.",
      who: "Mainly people 60 and older.",
      does: "Free help preparing a tax return, which matters when care costs may count as a medical expense.",
      say: "We pay for a parent's care and want to know what can be counted on the tax return.",
      have: ["Receipts or statements for what was paid for care"],
      guide: "/guides/assisted-living-tax-deduction-parent/",
      official: "https://www.irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers"
    },
    {
      id: "discharge",
      name: "The hospital's discharge planner or social worker",
      phone: null,
      who: "Anyone in hospital or about to leave it.",
      does: "Arranges rehabilitation and home health, and explains what Medicare covers after the stay.",
      say: "What may Medicare pay for after discharge, for how long, and what happens when it stops?",
      have: ["Whether the stay is as an inpatient or under observation", "The Medicare or plan card"],
      guide: "/guides/rehab-hospital-or-nursing-home-rehab-medicare/",
      official: "https://www.medicare.gov/coverage/skilled-nursing-facility-snf-care"
    },
  ];

  const OUTSIDE_TOOL = "Deciding what to do with a home, savings or an insurance policy is outside this tool. It is a matter for the family and, if they wish, a lawyer or adviser of their own choosing; free legal help, reached through the Senior HelpLine, is one place to start.";

  /* THE RESOURCES. parts = the owner's six: what, fit (the why line is
     composed from `fit` by the tool), helps, worth, qualifies, start. */
  const RESOURCES = [
    /* ---------- already ---------- */
    {
      id: "ltc_policy",
      name: "Your long-term-care policy",
      gist: "Pays toward care once the person meets the policy's own tests.",
      own_first: true,
      group: "already", rank: 1, tag: "open", door: "legal",
      show: { has: ["ltci"] },
      fit: ["has:ltci", "care"],
      parts: {
        what: "A long-term-care insurance policy pays toward care once the person meets the policy's own tests.",
        helps: "It can pay toward assisted living, memory care, a nursing home or care at home, depending on what the policy covers.",
        worth: "No reliable figure: it depends on the policy's daily or monthly benefit and how long it pays.",
        qualifies: "The policy must cover this kind of care, the person must meet its benefit triggers (usually help with two daily activities, or a cognitive impairment), and the elimination period must have run; the policy's guide says it can be 20, 30, 60, 90 or 100 days, paid by the family first. The guide's source adds that companies don't pay for care provided by family members.",
        start: "Call the insurer's claims number on the policy and ask for a claim packet for this kind of care. Have the policy number and the name of the person's doctor at hand. If a claim is refused, the Illinois Department of Insurance takes complaints in writing (its Consumer Assistance line is (866) 445-5364), and the free legal help can advise."
      },
      guide_figures: [],
      guide: "/guides/long-term-care-insurance-assisted-living-illinois/",
      official: null
    },
    {
      id: "life_benefit",
      name: "A living benefit in a life insurance policy",
      gist: "Some policies pay part of the face value while the person is alive.",
      own_first: true,
      group: "already", rank: 2, tag: "open", door: "legal",
      show: { has: ["life"] },
      fit: ["has:life"],
      parts: {
        what: "Some life insurance policies include a living benefit (an accelerated death benefit, or a long-term-care or chronic-illness rider) that pays part of the policy while the person is alive.",
        helps: "Where the policy has such a benefit and the person meets its conditions, part of the face value can be paid toward care.",
        worth: "No reliable figure: it depends on the policy. The guide reports the Illinois Department of Insurance's table: accelerated death benefits usually pay 50% to 80% of the face value, and Illinois law also lets insurers pay up to 75% for some specific conditions, such as Alzheimer's Disease.",
        qualifies: "Some older policies have no such benefit, and an accelerated benefit is usually for a terminal illness. The Department of Insurance warns that taking one may affect Medicaid or other benefits and may be taxable, so ask the free help before claiming.",
        start: "Call the insurer and ask one question: does this policy have an accelerated death benefit or a long-term-care or chronic-illness rider, and how is it claimed? Have the policy number at hand."
      },
      guide_figures: ["50%", "80%", "75%"],
      guide: "/guides/life-insurance-pay-for-assisted-living-illinois/",
      official: null
    },
    {
      id: "medicare_snf",
      name: "Medicare for a rehabilitation stay",
      gist: "Part A covers a short skilled nursing stay after a qualifying hospital stay, not long-term care.",
      group: "already", rank: 3, tag: "open", door: "discharge",
      show: { care: ["rehab", "nursing"], has: ["medicare", "ma_plan", "unsure"] },
      fit: ["care", "has:medicare"],
      parts: {
        what: "Medicare Part A covers a short stay in a skilled nursing facility for rehabilitation after a qualifying hospital stay. It does not cover long-term custodial care.",
        helps: "Under Original Medicare it pays for the rehabilitation stay: $0 a day for the first 20 days after the Part A deductible, and in part after that; a Medicare Advantage plan may charge copayments in the first 20 days.",
        worth: "Under Original Medicare in 2026: {F:partA_deductible} deductible ({F:partA_deductible_2027} in 2027), then $0 a day for days 1 to 20 and {F:snf_coins} a day ({F:snf_coins_2027} in 2027) for days 21 to 100; from day 101, all costs.",
        qualifies: "The person must need daily skilled care, and Part A limits coverage to 100 days in each benefit period. Under Original Medicare the deductible is not charged again if it was already paid for a hospital stay in the same benefit period, and time under observation or in the emergency room before admission does not count toward the 3-day hospital stay. Medicare.gov adds that Medicare Advantage Plans may also waive the 3-day minimum inpatient hospital stay: ask the plan. A Medicare Advantage plan may charge copayments in the first 20 days: ask the plan. When coverage is ending, there is a fast appeal with a noon deadline.",
        start: "Ask the hospital's discharge planner what Medicare may pay for after discharge and for how long. If you are told coverage is ending and you disagree, follow the fast-appeal steps on the notice straight away. If the noon deadline is missed: in a Medicare Advantage or other Medicare health plan, Medicare.gov says you can ask the plan for a fast reconsideration, but services are covered only if the decision is in your favor; for Original Medicare it does not say what applies in a skilled nursing facility, so call the BFCC-QIO named on the notice, or 1-800-MEDICARE, straight away."
      },
      guide_figures: ["$0"],
      guide: "/guides/rehab-hospital-or-nursing-home-rehab-medicare/",
      official: "https://www.medicare.gov/coverage/skilled-nursing-facility-snf-care"
    },
    {
      id: "medicare_home_health",
      name: "Medicare home health",
      gist: "A nurse or therapist visits the home, part-time, for a skilled need.",
      own_first: true,
      group: "already", rank: 4, tag: "open", door: "ship",
      show: { care: ["home", "rehab", "unsure"], has: ["medicare", "ma_plan", "unsure"] },
      fit: ["care", "has:medicare"],
      parts: {
        what: "Medicare's home health benefit sends a nurse or therapist to the home for a skilled need.",
        helps: "With Original Medicare, covered part-time skilled nursing and therapy visits cost nothing (Medicare.gov adds that other costs may apply); in a Medicare Advantage plan, ask the plan.",
        worth: "With Original Medicare, $0 for a covered home health visit from a Medicare-certified agency; in a Medicare Advantage plan, check with the plan.",
        qualifies: "A doctor must certify a skilled need and that the person is homebound; it is part-time or intermittent, not ongoing daily help or someone to stay with the person.",
        start: "Ask the person's doctor, or the hospital's discharge planner, whether they would order home health, and ask which Medicare-certified agencies serve the address."
      },
      guide_figures: ["$0"],
      guide: "/guides/medicare-home-health-care/",
      official: "https://www.medicare.gov/coverage/home-health-services"
    },
    {
      id: "ma_extras",
      name: "Your Medicare Advantage plan's extras",
      gist: "A plan may offer extras that Original Medicare does not; ask what it offers this year.",
      own_first: true,
      group: "already", rank: 5, tag: "open", door: "ship",
      show: { has: ["ma_plan"] },
      fit: ["has:ma_plan"],
      parts: {
        what: "A Medicare Advantage plan may offer extra benefits that Original Medicare does not cover, such as some vision, hearing and dental services.",
        helps: "Depending on the plan, extras such as some vision, hearing and dental services can lower other bills; whether a plan offers any help at home is a question for the plan.",
        worth: "No reliable figure: it depends on the plan and the year.",
        qualifies: "Each plan sets its own extras; ask the plan what it offers this year.",
        start: "Call the member services number on the plan card and ask: what extra benefits does this plan have this year for help at home, meals, transport or adult day? A SHIP counselor can help you compare."
      },
      guide_figures: [],
      guide: "/guides/illinois-senior-health-insurance-program/",
      official: "https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/your-coverage-options/compare-original-medicare-medicare-advantage"
    },
    {
      id: "medicaid_caseworker",
      name: "Your Illinois Medicaid, used for care",
      gist: "It may pay for help at home or for care in a Supportive Living community.",
      group: "already", rank: 6, tag: "lines", door: "helpline",
      show: { has: ["medicaid"] },
      fit: ["has:medicaid", "care"],
      parts: {
        what: "Someone who already has Illinois Medicaid may be able to use it for care beyond doctor visits: help at home through the Community Care Program, or a Supportive Living community instead of a nursing home.",
        helps: "Medicaid can pay for the care itself in those settings, while the person keeps a personal needs allowance.",
        worth: "In Supportive Living the resident keeps {F:pna} a month as a personal needs allowance.",
        qualifies: "Each setting has its own assessment and rules, and not every community takes part. Answer every Medicaid renewal letter. HFS's renewal page, which is written for people in a HealthChoice Illinois health plan, says: \"If you do not respond, your coverage will automatically end.\" For anyone else, ask the DHS caseworker how renewal works.",
        start: "Call the Senior HelpLine and ask for a Community Care Program assessment, and ask the Medicaid caseworker or the health plan's care coordinator about Supportive Living."
      },
      guide_figures: [],
      guide: "/guides/illinois-supportive-living-program/",
      official: "https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html"
    },
    {
      id: "va_health_home",
      name: "VA help at home",
      gist: "VA health care can bring care home, or give the Veteran a budget to hire helpers.",
      own_first: true,
      group: "already", rank: 7, tag: "open", door: "va_rep",
      show: { service: ["self", "unsure"], has: ["va_health", "unsure"], care: ["home", "adult_day", "memory", "unsure"] },
      fit: ["service", "has:va_health", "care"],
      parts: {
        what: "VA health care can bring care home: Home Based Primary Care (a VA team that visits) and Homemaker and Home Health Aide care, and through Veteran Directed Care a budget the Veteran uses to hire their own helpers.",
        helps: "VA can provide or pay for the help itself, though a copay may apply to some services.",
        worth: "No reliable figure: VA sets the amount of help after its own assessment.",
        qualifies: "The Veteran must be enrolled in VA health care and VA must find a need; a service is offered only where it is available near the Veteran.",
        start: "Ask the Veteran's VA primary care team for a referral for help at home and for Veteran Directed Care. Not yet enrolled? Apply for VA health care first."
      },
      guide_figures: [],
      guide: "/guides/va-home-based-primary-care-and-aide/",
      official: "https://www.va.gov/health-care/about-va-health-benefits/long-term-care/"
    },

    /* ---------- pays ---------- */
    {
      id: "supportive_living",
      name: "Supportive Living Program",
      gist: "Apartments with assisted-living-style help, where Medicaid can pay for the care.",
      broad: true,
      group: "pays", rank: 1, tag: "lines", door: "helpline",
      show: { care: ["assisted", "memory", "nursing", "unsure"] },
      fit: ["care", "has:medicaid"],
      parts: {
        what: "An Illinois program of apartments with assisted-living-style help, where Medicaid can pay for the care and the resident pays a room and board charge set by the State.",
        helps: "Medicaid can pay for the care. HFS says all countable income, minus medical expenses, health insurance premiums, the personal needs allowance and room and board, goes toward the cost of care. A resident whose income equals the SSI amount pays room and board and nothing toward the care.",
        worth: "Room and board in 2026: {F:hfs_room_board} a month single, {F:hfs_double} double; from 1 January 2027, {F:hfs_room_board_2027} and {F:hfs_double_2027}. The resident keeps {F:pna} a month.",
        qualifies: "For people 65 or older, or 22 or older with a physical disability, who qualify for Medicaid and need the help. For savings, Medicaid's rule for people who are aged, blind or disabled leaves $17,500 uncounted for one person. Savings above the amount Medicaid leaves uncounted go toward paying for the care: in HFS's words, \"all excess resources will be counted towards the cost of care.\" HFS also says income should be at least the SSI amount. What to know: the State's Cook County list, read on 17 November 2026, showed no site in Evanston or in seven nearby towns, from Skokie to Park Ridge. Some sites are certified for dementia. Ask about a waiting list. On 8 May 2026 HFS told providers that requiring a set period of private pay before applying for Medicaid is not allowed.",
        start: "Look at the State's Supportive Living list for Cook County and call the sites that fit. Ask: are you taking Medicaid residents now, is there a waiting list, and is this a dementia care setting? HFS's Bureau of Long-Term Care answers questions on 217-782-0545, or 844-528-8444 toll free."
      },
      guide_figures: [],
      guide: "/guides/illinois-supportive-living-program/",
      official: "https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html"
    },
    {
      id: "ccp",
      name: "Community Care Program",
      gist: "The State's help at home and adult day for people 60 or older who might otherwise need a nursing home.",
      broad: true,
      group: "pays", rank: 2, tag: "lines", door: "helpline",
      show: { care: ["home", "adult_day", "memory", "unsure"] },
      fit: ["care"],
      parts: {
        what: "The Illinois Department on Aging's Community Care Program helps older adults who might otherwise need nursing home care to stay at home.",
        helps: "It can provide help at home, adult day, an emergency home response button and an automated medication dispenser, so the family does not pay for them privately.",
        worth: "No reliable figure: it depends on the assessed need.",
        qualifies: "60 or older, an Illinois resident, a U.S. citizen or eligible non-citizen, non-exempt assets of {F:ccp_assets} or less (the home, car and personal furnishings are not counted), an assessed need for long-term care, and an application for Medicaid and, if eligible, enrollment. Someone younger than 60 is outside this program, and this plan does not cover the programs for younger people.",
        start: "Call the Senior HelpLine on {F:ccp_line} and ask for a Community Care Program assessment from the local Care Coordination Unit."
      },
      guide_figures: [],
      guide: "/guides/illinois-community-care-program/",
      official: "https://ilaging.illinois.gov/programs/ccp.html"
    },
    {
      id: "medicaid_nh_spouse",
      name: "Medicaid, protecting a husband or wife at home",
      gist: "Medicaid can pay the nursing home and protects part of the savings and income for the one at home.",
      broad: true,
      group: "pays", rank: 3, tag: "lines", door: "legal",
      show: { care: ["nursing", "memory", "unsure"], married: ["spouse_home", "both_need", "rather_not"] },
      fit: ["care", "married"],
      parts: {
        what: "Illinois Medicaid pays for long-term nursing home care for people who qualify, and protects part of the couple's savings and income for a husband or wife who stays at home.",
        helps: "Medicaid can pay the nursing home; the husband or wife at home may keep resources and an income allowance up to the State's standards.",
        worth: "2026 standards: the Community Spouse Resource Allowance is {F:csra_2026}, and the Community Spouse Maintenance Needs Allowance is {F:csmna_2026} a month; from 1 January 2027 they are {F:csra_2027} and {F:csmna_2027} a month (a husband or wife with income of their own receives the difference, not the full amount). The standards change each year, but in HFS's words \"The CSRA determination only occurs once.\"",
        qualifies: "Medicaid has income and savings limits: for savings, HFS's rule for people who are aged, blind or disabled leaves $17,500 uncounted for a single person or married couple; the guide's source does not say how this works together with the protections above for a husband or wife at home, so ask the DHS caseworker. There is also a look-back at transfers. After death the State may claim against an estate for what it paid, with automatic protections (for example while a husband or wife is alive). Speak to the free legal help before moving any money or property.",
        start: "Ask the Senior HelpLine for the legal aid service in your area, and ask how the protections for a husband or wife at home work before applying."
      },
      guide_figures: ["$17,500"],
      guide: "/guides/illinois-medicaid-long-term-care/",
      official: "https://hfs.illinois.gov/medicalproviders/notices/notice.prn260122a.html"
    },
    {
      id: "medicaid_nh_single",
      name: "Medicaid for a nursing home",
      gist: "Medicaid can pay for long-term nursing home care for people who qualify.",
      broad: true,
      group: "pays", rank: 4, tag: "lines", door: "helpline",
      show: { care: ["nursing", "unsure"], married: ["single", "rather_not"] },
      fit: ["care"],
      parts: {
        what: "Illinois Medicaid pays for long-term nursing home care for people who qualify. Eligibility usually begins with the month of application and can reach back up to three months before it (two months from 1 January 2027).",
        helps: "Medicaid can pay the nursing home; the resident contributes their income minus a personal needs allowance.",
        worth: "No reliable figure: what the resident contributes depends on their income.",
        qualifies: "Medicaid has income and savings limits, which the DHS caseworker can give for the current year (for savings, HFS's rule for people who are aged, blind or disabled leaves $17,500 uncounted for a single person), and a look-back at transfers; the State may claim against an estate after death. Ask the nursing home whether it accepts Medicaid and how it handles a resident whose application is pending.",
        start: "Ask the nursing home's business office whether it is certified for Medicaid and how residents apply; the Senior HelpLine can explain the application."
      },
      guide_figures: [],
      guide: "/guides/illinois-medicaid-pending-nursing-home/",
      official: null
    },
    {
      id: "va_pension_aa",
      name: "VA pension with Aid and Attendance",
      gist: "A monthly payment for a wartime Veteran, or a surviving husband or wife, who needs daily help.",
      broad: true,
      group: "pays", rank: 5, tag: "lines", door: "va_rep",
      show: { service: ["self", "spouse", "unsure"] },
      fit: ["service", "care"],
      parts: {
        what: "VA pension with Aid and Attendance: a monthly payment for a wartime Veteran, or a surviving husband or wife, who needs help with daily activities or is a patient in a nursing home because of a disability.",
        helps: "A monthly payment that can go toward assisted living, help at home or a nursing home.",
        worth: "A ceiling, reduced by income (care costs can lower the income VA counts): up to {F:va_mapr_aa_single} a year for a Veteran with no dependents, and up to {F:va_survivor_aa_single} a year for a surviving husband or wife with no dependents (VA's rates for 1 December 2025 to 30 November 2026; VA had not posted the next year's rates when this was read on 13 December 2026).",
        qualifies: "Wartime service and other VA rules, a need for daily help, and VA's net worth limit of {F:va_networth_limit} for the same period (which counts a husband's or wife's net worth). A Veteran with no dependents in a Medicaid-covered nursing home has the pension reduced to {F:va_nh_medicaid_rate} a month.",
        start: "Ask an accredited Veterans Service Organization representative or an Illinois Department of Veterans' Affairs service officer to file with you, free; ask before paying anyone."
      },
      guide_figures: [],
      guide: "/guides/va-aid-and-attendance-benefit/",
      official: "https://www.va.gov/pension/aid-attendance-housebound/"
    },
    {
      id: "va_caregiver",
      name: "VA Caregiver Support Program",
      gist: "Support, training and respite for the family caregiver of a Veteran, and for some a monthly stipend.",
      group: "pays", rank: 6, tag: "open", door: "va_rep",
      show: { service: ["self", "unsure"], care: ["home", "adult_day", "memory", "unsure"] },
      fit: ["service", "care"],
      parts: {
        what: "VA's Caregiver Support Program supports the family member caring for a Veteran; its comprehensive program can include a monthly stipend for an eligible caregiver.",
        helps: "Support, training and respite for the family caregiver, and for those accepted into the comprehensive program a monthly stipend.",
        worth: "No reliable figure: VA sets the stipend from its own rules.",
        qualifies: "The comprehensive program has strict tests about the Veteran's service-connected disability and need for in-person care; general support is open to caregivers of enrolled Veterans.",
        start: "Call the Caregiver Support Line on 1-855-260-3274 or the local VA caregiver support coordinator; the guide gives Lovell's number."
      },
      guide_figures: [],
      guide: "/guides/va-caregiver-support-program/",
      official: null
    },
    {
      id: "il_veterans_home",
      name: "Illinois Veterans' Home at Chicago",
      gist: "State skilled nursing care for Veterans; the monthly charge is based on income only.",
      group: "pays", rank: 7, tag: "lines", door: "va_rep",
      show: { service: ["self", "unsure"], care: ["nursing", "memory", "unsure"] },
      fit: ["service", "care"],
      parts: {
        what: "The State's Illinois Veterans' Homes give skilled nursing care to honorably discharged Veterans; one of the five homes is in Chicago.",
        helps: "The monthly charge is based only on the monthly income of the Veteran and their husband or wife, not on other assets, and being unable to contribute does not prevent admission.",
        worth: "The live guide reports the State's maximum monthly contribution of $1,659; Veterans with a 70%-100% service-connected disability rating pay no monthly charge.",
        qualifies: "Honorably discharged with qualifying service, who entered the service as an Illinois resident or lived in Illinois for the year before applying, and who because of disability is unable to earn a living; admission depends on a bed. The State's FAQ says a widow, widower or spouse of an honorably discharged Veteran who lived in Illinois for the year before applying, has no adequate means of support and is unable to earn a living is entitled to admission at the Anna and Quincy homes, based on availability. The Chicago home's page adds that a resident who qualifies for VA's Aid and Attendance allowance pays an additional charge equal to that allowance, on top of the monthly charge.",
        start: "Call the Illinois Veterans' Home at Chicago on (773) 794-3763 and ask about admission and the waiting time; a service officer can help with the application."
      },
      guide_figures: ["$1,659", "70%", "100%"],
      guide: "/guides/va-nursing-home-and-respite-care/",
      official: "https://veterans.illinois.gov/services-benefits/homes/chicago-veterans-home.html"
    },
    {
      id: "guide_model",
      name: "Medicare's GUIDE Model for dementia",
      gist: "Care navigation, a support line day and night, caregiver training and, for some, respite.",
      group: "pays", rank: 8, tag: "open", door: "helpline",
      /* Family walk, 13 Dec: on the main list only when the family chose memory care; otherwise one line under "also". */
      main_requires: { care: ["memory"] },
      also_text: "Medicare's GUIDE Model for people living with dementia who are in Original Medicare (not a Medicare Advantage plan, PACE or hospice) and join a participating program: care navigation, a support line day and night, caregiver training and, for some, respite.",
      show: { care: ["memory", "home", "adult_day", "unsure"], has: ["medicare", "unsure"] },
      fit: ["care", "has:medicare"],
      parts: {
        what: "Medicare's GUIDE Model for people living with dementia: care navigation, a support line day and night, caregiver training and, for some, respite.",
        helps: "For people in the tiers that include it, GUIDE pays for respite (at home, at an adult day center or in a facility) up to a yearly cap, and the program may not charge for its services.",
        worth: "Respite up to a yearly cap: CMS's payment paper puts it at $2,625 for the year that began on 1 July 2026.",
        qualifies: "For people with dementia in Original Medicare (not in a Medicare Advantage plan, PACE or hospice) who join a participating GUIDE program. Respite is only for some tiers, is not available to someone living in an assisted living community, and since July 2026 someone living in a memory care unit cannot join.",
        start: "Ask the person's doctor whether a GUIDE program serves your area and how to be referred, before a move to memory care."
      },
      guide_figures: ["$2,625"],
      guide: "/guides/medicare-guide-model-dementia-care/",
      official: "https://www.cms.gov/priorities/innovation/innovation-models/guide"
    },
    {
      id: "hospice",
      name: "Medicare hospice",
      gist: "For a terminal illness: the hospice team, comfort medicines and equipment where the person lives.",
      group: "pays", rank: 9, tag: "open", door: "helpline",
      /* Family walk, 13 Dec: no answer says the illness is terminal, so hospice is one line under "also", never a main option. */
      also_only: true,
      /* Supervising review, 13 Dec (S3): only for memory care and a nursing home. */
      also_requires: { care: ["memory", "nursing"] },
      show: { care: ["memory", "nursing"], has: ["medicare", "ma_plan", "unsure"] },
      fit: ["care", "has:medicare"],
      parts: {
        what: "Medicare's hospice benefit, for someone whose doctor certifies a terminal illness, can be given where the person lives, including assisted living and a nursing home.",
        helps: "It pays for the hospice team, medicines for comfort and equipment, and some respite for the family.",
        worth: "{F:hospice_zero} for hospice care itself; up to {F:hospice_rx_copay} per prescription for symptom control, and {F:hospice_respite_coins} of the Medicare-approved amount for inpatient respite.",
        qualifies: "A hospice doctor and the person's doctor must certify a life expectancy of six months or less if the illness runs its usual course, and the person chooses comfort care. Hospice does not pay room and board.",
        start: "Ask the person's doctor whether hospice is appropriate now, and ask the hospice what it covers where the person lives."
      },
      guide_figures: [],
      guide: "/guides/hospice-in-assisted-living-illinois/",
      official: "https://www.medicare.gov/coverage/hospice-care"
    },

    /* ---------- lower ---------- */
    {
      id: "adult_day",
      name: "Adult day",
      gist: "A day program with care and meals, for less than full-time care.",
      group: "lower", rank: 1, tag: "open", door: "helpline",
      show: { care: ["home", "adult_day", "memory", "unsure"] },
      fit: ["care"],
      parts: {
        what: "Adult day: a day program with care, meals and activities for someone who cannot be home alone during the day.",
        helps: "Care during the day costs less than full-time care, and it gives the family caregiver time to work or rest. It can be paid through the Community Care Program or, for Veterans, VA's Adult Day Health Care.",
        worth: "In Illinois, the 2025 median was {F:adult_day_daily} a day (CareScout Cost of Care Survey), before any program pays.",
        qualifies: "For older adults who cannot be home alone during the day because of a physical, social or mental impairment, as the Department on Aging describes it; program rules decide who pays.",
        start: "Ask the Senior HelpLine for adult day providers near the address and whether the Community Care Program could pay."
      },
      guide_figures: [],
      guide: "/guides/adult-day-care-medicare-illinois-va/",
      official: "https://ilaging.illinois.gov/programs/ccp.html"
    },
    {
      id: "hire_family",
      name: "A family member as the paid helper",
      gist: "Through the Community Care Program, some providers hire a relative.",
      group: "lower", rank: 2, tag: "lines", door: "helpline",
      show: { care: ["home", "unsure"] },
      fit: ["care"],
      parts: {
        what: "Through the Community Care Program, some in-home service providers hire a relative to be the paid helper.",
        helps: "A family member already giving the help may be paid for those hours by the provider.",
        worth: "No reliable figure: hours are set by the assessment and pay by the provider.",
        qualifies: "Only when the person is enrolled in the Community Care Program and their provider is one that hires relatives. The Department says such providers may hire any family member, including a husband or wife, who meets its conditions.",
        start: "Call the Senior HelpLine and ask the Care Coordination Unit which providers hire family members."
      },
      guide_figures: [],
      guide: "/guides/illinois-hire-family-member-caregiver/",
      official: null
    },
    {
      id: "caregiver_support",
      name: "Family Caregiver Support Program",
      gist: "Counseling, support groups, training and respite for the family member giving care.",
      group: "lower", rank: 3, tag: "open", door: "helpline",
      show: { care: ["home", "adult_day", "memory", "unsure"] },
      fit: ["care"],
      parts: {
        what: "Illinois's Family Caregiver Support Program and its Caregiver Resource Centers help the family member giving care.",
        helps: "Counseling, support groups, training and respite, so the family can keep giving care at home for longer.",
        worth: "No reliable figure: what is offered depends on the local center.",
        qualifies: "For family caregivers of an older person; services vary by center.",
        start: "In Evanston, North Shore Senior Center's own Caregiver Support line, 847-784-6041 (caregiversupport@nssc.org). The state lists the center's Niles office, 847-864-3721, for Evanston and Niles Townships, but the center told this guide on 15 December 2026 that the guide's line about it was not accurate; the state lists its Northfield office, 847-784-6000, for Maine, New Trier and Northfield Townships, and AgeOptions, 708-383-0258, for all of suburban Cook County; elsewhere, the Senior HelpLine."
      },
      guide_figures: [],
      guide: "/guides/illinois-family-caregiver-support-program/",
      /* Round 2, R7: 847-864-3721 read on 13 Dec 2026 on the Department on
         Aging's Caregiver Resource Centers page (Regions 7-13): "Evanston &
         Niles Townships North Shore Senior Center - Niles". 15 Dec 2026
         (ESCG worker ACQ-1126): the center wrote that this listing is not
         accurate (which part, not yet said); the same page, re-read 15 Dec
         2026, gives "Maine, New Trier & Northfield Townships North Shore
         Senior Center 161 Northfield Road ... 847-784-6000" and "All of
         Suburban Cook County AgeOptions ... 708-383-0258". 15 Dec 2026 (ESCG
         worker ACQ-1131, owner's yes to nssc.org that day): the center's own
         caregiver support page (https://www.nssc.org/programs/caregiver-support/,
         read 15 Dec 2026) gives "our Caregiver Support line at 847.784.6041"
         and "caregiversupport@nssc.org". */
      official: "https://ilaging.illinois.gov/programs/caregiver/crc2.html"
    },
    {
      id: "meals",
      name: "Home-delivered meals",
      gist: "Meals brought to the home for people 60 and older.",
      group: "lower", rank: 4, tag: "open", door: "helpline",
      show: { care: ["home", "adult_day", "unsure"] },
      fit: ["care"],
      parts: {
        what: "Home-delivered meals for older adults through the Department on Aging's nutrition program.",
        helps: "Meals delivered to the home, so one daily task does not need paid help.",
        worth: "No reliable figure: it depends on the local provider.",
        qualifies: "For people 60 and older, the Department's page says; it states no income test, and the local provider decides.",
        start: "Call the Senior HelpLine on {F:ccp_line} or the local Area Agency on Aging."
      },
      guide_figures: [],
      guide: "/guides/illinois-home-delivered-meals/",
      official: null
    },
    {
      id: "home_or_al",
      name: "Help at home instead",
      gist: "Help at home and adult day can sometimes meet the same need as assisted living, for less.",
      group: "lower", rank: 5, tag: "open", door: "helpline",
      show: { care: ["assisted", "memory", "unsure"] },
      fit: ["care"],
      parts: {
        what: "Help at home, with adult day and the Community Care Program, can sometimes meet the same need as assisted living for less.",
        helps: "It can lower the monthly cost of the same help.",
        worth: "For comparison, Illinois medians in 2025 (CareScout): assisted living {F:al_median} a month; help at home {F:inhome_hourly} an hour (the survey's monthly figure, $6,864, is based on 44 hours of care a week); adult day {F:adult_day_daily} a day.",
        qualifies: "Whether help at home is enough depends on the person's needs. Original Medicare does not pay for 24-hour care at home, so overnight help at home is paid for some other way. The Community Care Program has a savings limit (non-exempt assets of {F:ccp_assets} or less; the home, car and personal furnishings are not counted) and asks the person to apply for Medicaid and, if eligible, enroll; help at home or adult day paid for privately has no such limit.",
        start: "Answer the site's six care questions to see which level fits, then ask the Senior HelpLine what help at home would be available."
      },
      guide_figures: ["$6,864"],
      guide: "/guides/home-care-or-assisted-living-illinois/",
      official: null
    },
    {
      id: "senior_housing",
      name: "Income-restricted senior apartments",
      gist: "Lower rent leaves more of the income for help brought in from outside.",
      group: "lower", rank: 6, tag: "lines", door: "evanston",
      show: { care: ["home", "assisted", "unsure"] },
      fit: ["care"],
      local: "If the person lives in Evanston",
      parts: {
        what: "Income-restricted senior apartments, where rent is subsidized and help at home can be brought in.",
        helps: "Lower rent leaves more of the income for care brought in from outside.",
        worth: "In the Evanston units the Housing Authority of Cook County subsidizes, the resident pays 30% of their income toward rent.",
        qualifies: "62 or older on a very low income; waiting lists open rarely and briefly.",
        start: "Check the Housing Authority of Cook County's waiting lists, and ask City of Evanston Senior Services about others."
      },
      guide_figures: ["30%"],
      guide: "/guides/independent-living-evanston/",
      official: "https://thehacc.org/property/ann-rainey-apartments/"
    },

    /* ---------- bills ---------- */
    {
      id: "msp",
      name: "Medicare Savings Program",
      gist: "Illinois pays the Part B premium, and at the lowest level deductibles and coinsurance.",
      broad: true,
      group: "bills", rank: 1, tag: "lines", door: "ship",
      show: { has: ["medicare", "ma_plan", "unsure"] },
      fit: ["has:medicare"],
      parts: {
        what: "The Medicare Savings Program: Illinois pays the Medicare Part B premium, and at the lowest income level also deductibles and coinsurance.",
        helps: "It removes a monthly premium and some medical bills, which leaves more of the income for care.",
        worth: "The State's 2026 lines are shown on the guide: for example the lowest level (QMB) is $1,330 a month for one person, with an asset limit of $9,950.",
        qualifies: "Income and asset limits that change each April (Illinois does not count the first $25 a month of income against them); the State will not claim against an estate for the Medicare costs it paid.",
        start: "Ask a SHIP counselor, or call the DHS Helpline on 1-800-843-6154 to request an application."
      },
      guide_figures: ["$1,330", "$9,950", "$25"],
      guide: "/guides/illinois-medicare-savings-program/",
      official: "https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs3757.html"
    },
    {
      id: "extra_help",
      name: "Extra Help with drug costs",
      gist: "A Medicare program that lowers prescription drug costs.",
      group: "bills", rank: 2, tag: "lines", door: "ship",
      show: { has: ["medicare", "ma_plan", "unsure"] },
      fit: ["has:medicare"],
      parts: {
        what: "Extra Help: a Medicare program that lowers prescription drug costs.",
        helps: "It can bring a drug plan's premium and deductible to $0 and cap what each prescription costs.",
        worth: "For 2027, Medicare.gov lists a $0 plan premium and deductible and up to $5.80 for each generic and $14.40 for each brand-name drug.",
        qualifies: "Some people qualify automatically (full Medicaid, a Medicare Savings Program or SSI); others apply and are compared with an income and resource limit, for 2026 $23,940 and $18,090 for one person.",
        start: "Apply through Social Security, or ask a SHIP counselor to help."
      },
      guide_figures: ["$0", "$5.80", "$14.40", "$23,940", "$18,090"],
      guide: "/guides/medicare-extra-help-prescription-drug-costs/",
      official: "https://www.medicare.gov/basics/costs/help/drug-costs"
    },
    {
      id: "tax_medical",
      name: "Care as a medical expense on the tax return",
      gist: "Part of the cost of care can count as an itemized medical deduction.",
      group: "bills", rank: 3, tag: "open", door: "tce",
      show: { care: ["assisted", "memory", "nursing", "home", "adult_day", "unsure"] },
      fit: ["care"],
      parts: {
        what: "Part or all of the cost of care can count as a medical expense on a federal tax return: on the person's own return, on a husband's or wife's return, or on the return of another family member who pays, if the person was that family member's dependent (or would have been except for their income).",
        helps: "An itemized deduction lowers income tax, which leaves more for care.",
        worth: "No reliable figure: only the part of medical expenses above 7.5% of adjusted gross income counts, on an itemized return.",
        qualifies: "Only on an itemized return, only above the floor, and only what insurance or another source did not pay. In assisted living, the part that counts depends on whether the person is there mainly for medical care or is chronically ill under a plan of care.",
        start: "Keep the statements of what was paid, and ask free tax help (IRS Tax Counseling for the Elderly) what counts."
      },
      guide_figures: ["7.5%"],
      guide: "/guides/assisted-living-tax-deduction-parent/",
      official: "https://www.irs.gov/publications/p502"
    },

    /* ---------- quote ---------- */
    {
      id: "quote_questions",
      name: "Questions to ask before signing",
      gist: "What to ask a community, so that every charge is in writing before you sign.",
      /* Round 2, R2: not something a call can check (like what the person
         already has): never listed under a call's "Ask for". */
      group: "quote", rank: 1, tag: "open", door: "helpline", no_call: true,
      show: { care: ["assisted", "memory", "unsure"] },
      fit: ["care"],
      parts: {
        what: "Questions to put to a community before signing: what the quote includes, how the care level is set and reassessed, what a rise is tied to, and what happens if money runs out.",
        helps: "A complete written quote shows every charge, so nothing is a surprise later; asking whether the community is Supportive Living certified, or keeps residents who later turn to Medicaid, tells you whether a move would be forced.",
        worth: "No reliable figure: no discount is promised; the questions show what the price really is.",
        qualifies: "Open to anyone comparing communities.",
        start: "Use the quote checklist and ask each community for its answers in writing."
      },
      guide_figures: [],
      guide: "/guides/assisted-living-quote-checklist-illinois/",
      official: null
    }
  ];

  /* ALSO WORTH ASKING ABOUT: one-line rows under the main list. */
  const ALSO = [
    { id: "dme", text: "Medicare's durable medical equipment benefit: a walker, wheelchair or hospital bed ordered by a doctor.", guide: "/guides/medicare-durable-medical-equipment-coverage/", show: { has: ["medicare", "ma_plan", "unsure"] } },
    { id: "incontinence", text: "Incontinence supplies: what Medicare does not pay and what Illinois Medicaid may.", guide: "/guides/incontinence-supplies-medicare-medicaid-illinois/", show: { has: ["medicaid", "medicare", "unsure"] } },
    { id: "home_mods", text: "Help with a ramp, grab bars or a stair lift.", guide: "/guides/home-modifications-stair-lift-ramp-illinois/", show: { care: ["home", "adult_day", "unsure"] } },
    { id: "respite_evanston", text: "Respite in Evanston: a short stay or a day program so the family caregiver can rest.", guide: "/guides/evanston-respite-care/", show: { care: ["home", "memory", "adult_day", "unsure"] } },
    { id: "dependent_care_credit", text: "The federal credit for child and dependent care expenses: a son or daughter who pays for care so that they can work or look for work, for a parent who is not able to care for themselves and lived with them for more than half the year, may be able to claim it (IRS Publication 503 for 2025 returns sets the dependent and earned income tests). Care outside the home, such as adult day, counts only if the parent regularly spends at least 8 hours each day in the home, and an adult day center that cares for more than six people counts only if it complies with the state and local rules for such centers. Ask a tax preparer; the IRS's free VITA sites generally serve people who make about $70,244 or less (to find one, use the VITA Locator Tool or call 800-906-9887).", guide: null, official: "https://www.irs.gov/publications/p503", show: { care: ["home", "adult_day"] },
      /* Round 2, R6: every dollar figure in an also row names its page and words. */
      figures: [{ figure: "$70,244", page: "https://www.irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers", words: "People who generally make about $70,244 or less" }] },
    { id: "money_management", text: "The Volunteer Money Management Program: volunteer help with a budget and bills for low-income older adults already in the Community Care Program or with a substantiated Adult Protective Services case, where a local site covers the area. The State's list did not show one reaching Evanston Township, so ask the Senior HelpLine.", guide: "/guides/illinois-money-management-program/", show: { care: ["home", "adult_day", "unsure"] } },
    { id: "pace", text: "PACE (one program for all medical and personal care): Illinois runs it in five regions, and the guide found none of Evanston's zip codes on the State's list; worth re-checking.", guide: "/guides/illinois-pace-program/", show: { care: ["home", "adult_day", "nursing", "unsure"] } },
    { id: "ess", text: "Emergency Senior Services: short-term State funds for an older adult in an urgent money crisis that threatens their staying at home; call the Senior HelpLine and ask the Care Coordination Unit about it (a family already in the Community Care Program can ask its care coordinator).", guide: null, official: "https://omb.illinois.gov/public/gata/csfa/Program.aspx?csfa=2556", show: { care: ["home", "adult_day", "unsure"] } },
    { id: "va_mfh", text: "VA Medical Foster Homes: a private home where a trained caregiver looks after a few Veterans, as an alternative to a nursing home; VA does not pay for the home, and Lovell lists the program. Ask the VA social worker.", guide: null, official: "https://www.va.gov/geriatrics/pages/Medical_Foster_Homes.asp", show: { service: ["self"], care: ["nursing", "assisted", "memory", "unsure"] } },
    { id: "dic_aa", text: "A surviving husband or wife who receives VA Dependency and Indemnity Compensation and needs help with daily activities may get an added amount for Aid and Attendance; ask a service officer.", guide: null, official: "https://www.va.gov/family-and-caregiver-benefits/survivor-compensation/dependency-indemnity-compensation/survivor-rates/", show: { service: ["spouse"] } },
    { id: "benefits_check", text: "The Benefit Access Program (a license plate discount and free rides on public transit, for people 65 or older, or 16 or older and totally and permanently disabled, under an income limit); apply online, with help on {F:ccp_line}. It does not pay for care but leaves more for it.", guide: "/guides/illinois-benefit-access-program/", show: { care: ["home", "adult_day"] } }
  ];

  /* WHAT CAN BE USED TOGETHER. kind: together | first_then | reduces. Only
     pairs an official page or a live guide states (evidence file). */
  const PAIRS = [
    { a: "msp", b: "extra_help", kind: "together", text: "Someone who qualifies for a Medicare Savings Program qualifies for Extra Help automatically.", source: "https://www.medicare.gov/publications/11445-4-Programs-Help-Pay-Medical-Expenses.pdf" },
    { a: "medicare_snf", b: "medicaid_nh_single", kind: "first_then", text: "Medicare pays first for a short rehabilitation stay; long-term care in a nursing home after that is paid privately or by Medicaid for those who qualify.", source: "/guides/rehab-hospital-or-nursing-home-rehab-medicare/" },
    { a: "va_pension_aa", b: "medicaid_nh_single", kind: "reduces", text: "A Veteran with no dependents in a Medicaid-covered nursing home has the VA pension reduced to {F:va_nh_medicaid_rate} a month.", source: "/guides/va-aid-and-attendance-benefit/" },
    { a: "hospice", b: "supportive_living", kind: "together", text: "Hospice can be given where the person lives, but it does not pay room and board: that stays with the person or the program that pays for the residence.", source: "/guides/hospice-in-assisted-living-illinois/" },
    { a: "va_pension_aa", b: "il_veterans_home", kind: "reduces", text: "At the Chicago Veterans' Home, a resident who qualifies for VA's Aid and Attendance allowance pays an additional charge equal to that allowance, on top of the monthly charge.", source: "https://veterans.illinois.gov/services-benefits/homes/chicago-veterans-home.html" },
    { a: "ltc_policy", b: "tax_medical", kind: "reduces", text: "Only what insurance did not pay can be counted as a medical expense.", source: "/guides/assisted-living-tax-deduction-parent/" },
    { a: "ccp", b: "adult_day", kind: "together", text: "Adult day is one of the services the Community Care Program can provide.", source: "/guides/adult-day-care-medicare-illinois-va/" },
    { a: "ccp", b: "hire_family", kind: "together", text: "Through the Community Care Program, a family member can be the paid helper when the enrolled person's provider is one that hires relatives.", source: "/guides/illinois-hire-family-member-caregiver/" },
    { a: "life_benefit", b: "medicaid_caseworker", kind: "reduces", text: "Taking an accelerated death benefit may affect Medicaid or other government benefits.", source: "/guides/life-insurance-pay-for-assisted-living-illinois/" }
  ];

  /* BEFORE YOU SIGN OR PAY ANYONE: cautions, not advice. */
  const CAUTIONS = [
    /* Round 2, R1: only where service was not answered "No". */
    { id: "va_fee", text: "Accredited Veterans Service Organization representatives and Illinois service officers file VA claims free; ask before paying anyone.", guide: "/guides/va-aid-and-attendance-benefit/", show: { service: ["self", "spouse", "unsure"] } },
    { id: "responsible_party", text: "Read what a \"responsible party\" signature means before signing a nursing home or community contract for someone else.", guide: "/guides/illinois-nursing-home-responsible-party/" },
    { id: "moving_money", text: "Before moving money or property, speak to the free help first: some moves can cost eligibility, and this tool does not advise on them.", guide: "/guides/illinois-medicaid-look-back-period/" }
  ];

  /* WHAT WILL NOT PAY, so the family stops chasing it. */
  const WILL_NOT_PAY = [
    { id: "medicare_custodial", text: "Medicare does not pay for long-term care, in a nursing home or in the community: help with bathing, dressing and eating, or the cost of living in assisted living.", show: { care: ["assisted", "memory", "nursing", "home", "unsure"] }, guide: "/guides/does-medicare-pay-for-senior-care/", official: "https://www.medicare.gov/coverage/long-term-care" },
    { id: "va_room_board", text: "VA does not pay room and board in assisted living.", show: { service: ["self", "spouse", "unsure"], care: ["assisted", "memory", "unsure"] }, guide: "/guides/va-nursing-home-and-respite-care/", official: null },
    { id: "hospice_room_board", text: "Medicare's hospice benefit does not pay room and board at home or in a nursing home, except a short inpatient or respite stay the hospice team arranges; Medicare's page does not say what Medicaid pays, so a family with Medicaid should ask the nursing home and the hospice.", show: { care: ["memory", "nursing"] }, only_with: "hospice", guide: "/guides/hospice-in-assisted-living-illinois/", official: "https://www.medicare.gov/coverage/hospice-care" }
  ];

  /* SET ASIDE FOR NOW: rules that move a resource off the main list, with
     the reason and what would change it. Shown collapsed, never hidden. */
  const SET_ASIDE = [
    { resource: "medicaid_nh_spouse", when: { married: ["single"] }, why: "These are the protections for a husband or wife who stays at home, so they do not apply to a single person.", changes: "If the person is married and the husband or wife will stay at home." },
    { resource: "va_pension_aa", when: { service: ["no"] }, why: "It is for wartime Veterans and their surviving husbands and wives.", changes: "If the person or their husband or wife served." },
    { resource: "va_caregiver", when: { service: ["no", "spouse"] }, why: "It supports the caregiver of a Veteran.", changes: "If the person cared for is a Veteran." },
    { resource: "va_health_home", when: { service: ["no", "spouse"] }, why: "It is VA health care for the Veteran.", changes: "If the person cared for is a Veteran enrolled in VA health care." },
    { resource: "il_veterans_home", when: { service: ["no", "spouse"] }, why: "The Chicago home is for the Veteran; a widow, widower or spouse may be entitled to admission at the Anna and Quincy homes, far from Evanston.", changes: "If the person cared for is the Veteran." },
    { resource: "guide_model", when: { has: ["ma_plan"] }, why: "GUIDE is for people in Original Medicare.", changes: "If the person is in Original Medicare." },
    { resource: "medicare_snf", when: { care: ["assisted", "home", "adult_day", "memory"] }, why: "Medicare pays for a short rehabilitation stay, not for this kind of care.", changes: "After a hospital stay, when a doctor orders rehabilitation." }
  ];

  const PRINT = {
    /* Reader check of e71b74f, P1: the printout carries the site's address,
       and every guide link prints its full address (styles.css). */
    site: "evanstonseniorcareguide.com",
    site_line: "Printed from evanstonseniorcareguide.com, where the six care questions are on the home page and every guide named here can be read.",
    worksheet_title: "Your own numbers, on paper",
    worksheet_rows: ["The price you were quoted, each month", "What comes in each month", "The difference"],
    footer: [
      "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.",
      "Nothing here decides eligibility: the agency, the insurer or the community does."
    ]
  };

  /* Supervising review, 13 Dec 2026 (M2, M10): one option open, six "also"
     rows, five options when the kind of help is "Not sure". */
  const CAPS = { main_list: 8, open_first: 1, calls: 3, also: 6, not_sure_main: 5 };

  const NOT_SURE_LINE = "Answer the first question to narrow this list.";

  /* S7: the ombudsman reaches the plans where a bill or a move can be in
     dispute, as one closed row. */
  const DISPUTE = { title: "Free help if a bill or a move is in dispute", door: "ombudsman", show: { care: ["assisted", "memory", "nursing", "rehab"] } };

  /* Family walk, 13 Dec: free tax help is named inside the tax row, never
     as one of the plan's calls; after a hospital stay the discharge planner
     is the first call. */
  const CALLS = { not_a_call: ["tce"], first_by_care: { rehab: "discharge" } };

  const PAY_PLAN = Object.freeze({
    version: "content model, supervising review round 1, 13 Dec 2026",
    questions: QUESTIONS, tags: TAGS, groups: GROUPS, doors: DOORS,
    outside_tool: OUTSIDE_TOOL, resources: RESOURCES, also: ALSO,
    pairs: PAIRS, cautions: CAUTIONS, will_not_pay: WILL_NOT_PAY,
    set_aside: SET_ASIDE, print: PRINT, caps: CAPS, calls: CALLS,
    not_sure_line: NOT_SURE_LINE, dispute: DISPUTE
  });

  if (typeof module === "object" && module.exports) module.exports = PAY_PLAN;
  else root.PAY_PLAN = PAY_PLAN;
})(typeof self !== "undefined" ? self : this);
