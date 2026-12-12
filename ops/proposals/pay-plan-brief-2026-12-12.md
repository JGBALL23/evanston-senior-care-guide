# The payment tool, rebuilt around affording care (brief, 12 Dec 2026)

Written by the supervising session for the worker. The owner asked for this on 12 Dec 2026 (15:02 Chicago). It is a
product rebuild, not a re-ordering, and it ends in ONE review pull request that the supervising session reviews and
tests independently before it is proposed to the owner. Nothing in it goes live without his merge.

## His words

"It currently feels like it explains payment methods rather than genuinely helping families afford senior care."
"When someone uses this tool, there's a strong possibility they're struggling with affordability. Recommending private
payment first because it is the most common payment method doesn't necessarily solve their problem."
"The primary objective should be helping families discover how to reduce their out-of-pocket expenses, maximize
available benefits, identify financial assistance, understand funding gaps, and find affordable care options appropriate
to their needs."
"Consider personalized funding-gap calculations, actionable recommendations, eligibility guidance, estimated savings
where verifiable, and clear next steps." "Do not simply reorder the existing results."
"Never promise savings or eligibility that cannot be substantiated. Preserve privacy, independence, disclosures, and
existing safeguards."

## What is wrong today (paying-nav.js on main, read 12 Dec)

Three questions (care type, Veteran, policy) re-order the same five payer cards. A widow with $1,500 a month who picks
assisted living is shown "Private payment and a written quote" first and "Illinois Medicaid" third. She is never told
that in a certified Supportive Living community Medicaid pays for the care and she pays room and board out of her
income; nor about the Medicare Savings Program, Extra Help or Benefit Access; nor what the gap is, how long her savings
last, whom to call this week, or what not to do with her money first. The site already holds almost all of that,
verified, in some forty guides and the F block. The tool does not use it.

## The new experience: from "ways people pay" to "your plan to lower the cost"

Same place (the home page band #paying-nav, the menu links and the assessment's entry button with its care type stay as
they are), same widget container, new tool. SIMPLE-FIRST.md rules hold: one question per screen, plain words, big
buttons, details one tap away.

1. FIVE QUESTIONS, each with one line saying why it is asked, each with "Not sure" (always a complete answer):
   (1) the help being considered: at home, adult day, assisted living, memory care, nursing home, short rehabilitation
   after a hospital stay, not sure; (2) married or not, and if married whether the spouse stays at home; (3) monthly
   income, in ranges; (4) savings and investments, not counting the home and one car, in ranges; (5) tick what applies:
   served in the military or is the widow or widower of someone who did; has a long-term-care policy; has life insurance;
   owns a home; none of these. The range boundaries are real, dated program limits read from the official page that day
   (for example the Community Care Program's asset limit in F, the Medicare Savings Program income limits, the VA net
   worth limit), so each range maps to guidance. A limit that cannot be verified is not used as a boundary.
2. THE GAP, first on the result: the monthly price (pre-filled with the Illinois median for the care chosen, from F,
   named with its survey and year; the family can type the quote they were given), minus the monthly income (typed, or
   the range), equals what is missing each month; and, when savings are given, about how many months they cover and
   about when they would reach the asset limit of the program that fits (so the family knows when to apply, not only
   whether). It is arithmetic on their numbers and says so. No gap is a result too.
3. WHAT MAY LOWER IT: a short list built for their answers, the likely largest relief first, at most three full cards
   and the rest as compact rows, each tagged as one of: a benefit to check, money they may already have, a lower-cost
   way to get this care, a question that can lower a quote, a tax rule. Every card has the same five parts: one plain
   line; WHY IT IS ON YOUR LIST (their own answers); WHAT IT COULD MEAN IN DOLLARS (only a dated figure from F or from a
   live guide, named as a ceiling or an example where it is one; otherwise "no figure can be stated: it depends on ...");
   WHO DECIDES AND WHAT THEY LOOK AT (the two or three main tests, hedged); YOUR NEXT STEP (one action: the office, the
   phone number or form as the official page prints it, what to have at hand); then our guide and the official page.
4. THIS WEEK: three steps drawn from the top cards. The first is always the free person who can check everything at
   once for that situation (the Senior HelpLine in F, the Senior Health Insurance Program, a VA-accredited
   representative, the City of Evanston's Senior Services line already verified on the Benefit Access guide).
5. BEFORE YOU MOVE MONEY OR SIGN: the warnings that fit their answers, from the live guides (the look-back period
   before giving anything away; never pay anyone to file a VA claim; what a responsible-party signature means; a
   reverse mortgage and a move; cancelling a policy).
6. WHAT WILL NOT PAY, so they stop chasing it (Medicare and assisted living, and the like), in one or two lines.
7. PROBABLY NOT FOR THIS SITUATION: programs their answers rule out, each with the reason and what would change it.
   Shown collapsed, never hidden: a family must be able to see what was set aside and why.
8. A print button (a clean one-page plan to take to a family meeting or a counsellor), Start over, the default
   disclosure line, and "Nothing here decides eligibility: the agency, the insurer or the community does."

## The levers (the catalogue)

Use what the site has verified, by guide and by F key; add nothing that is not read on an official page that day.
- Benefits: Supportive Living Program (what Medicaid pays, what the resident pays: hfs_room_board, hfs_double, pna and
  the 2027 amounts); Medicaid long-term care in a nursing home, with the protections for a spouse at home (csra_2026,
  csmna_2026); Community Care Program (ccp_assets, ccp_line); PACE (only where its guide says it serves); Medicare
  Savings Program; Extra Help; Benefit Access; the Family Caregiver Support Program; home-delivered meals; the GUIDE
  dementia model's respite; hospice and home health where the answers point there; for Veterans and survivors: Aid and
  Attendance (the va_ keys, as ceilings reduced by income; the net worth limit), Veteran-Directed Care, home aide and
  adult day through VA health care, VA nursing home and respite, the caregiver programme.
- Money they may already have: a long-term-care policy (how a claim starts); life insurance; the home (selling it and
  Medicaid; the reverse-mortgage guide's cautions); the medical-expense deduction (the tax guide).
- Lower-cost ways to get the care: hours of home care against assisted living (arithmetic on inhome_hourly, al_median);
  adult day (adult_day_daily) with family in the evening; a shared room; Supportive Living communities; respite stays;
  paying a family member where the guide says a programme allows it.
- Questions that can lower a quote: from the quote checklist and the rate-increase guide (the community fee, the care
  level and how it is reassessed, a second-person fee, what a rate rise is tied to, whether the community is Supportive
  Living certified or takes residents who later turn to Medicaid). Questions only: no discount is promised.
- Worth researching for this build, on hosts the checks already allow (illinois.gov, irs.gov, va.gov, medicare.gov,
  cms.gov): property-tax relief for older homeowners (the state's deferral and the assessment freeze, on
  tax.illinois.gov); the Illinois Veterans' Homes; the dependent-care credit when a parent lives with a working son or
  daughter (irs.gov). Add one only with its page read that day and its figures quoted. A lever that needs a new source
  host is not built: write it under "needs the owner" in the pull request.
- The VA page still prints its rates "From December 1, 2025, to November 30, 2026" (read 12 Dec 2026) and F matches it.
  Read it again at build time; if VA has posted the next year's, F changes in its own commit and the PR says so.

## Rules that do not bend

- PRIVACY: every answer and every amount stays in the browser. No request carries them: the only requests are the two
  existing beacons (started, completed), unchanged, with no parameters. No storage of any kind, no cookie, nothing in
  the address. No name, contact field, diagnosis or birth date is asked. A unit test and a browser check prove it.
- The home page intro now says no financial details are asked for. That sentence and the privacy page's paragraph on
  what runs in the browser must become true again: propose the exact new sentences in the PR under "privacy wording
  (the owner's)". They are his to approve; change nothing else on the privacy page.
- NO PROMISE: "may", "could", "worth checking". Never "you qualify", "you are eligible", "you will save", "guaranteed".
  A unit test greps the rendered plan of every scenario for those words.
- EVERY FIGURE in the tool equals an F value or stands word for word on the live guide it links to; a unit test reads F
  and _dist and fails on any other dollar amount or percentage. Each figure shows its year.
- INDEPENDENCE: no community is named or ranked; no lead is collected; the tour path is not pushed from this tool; the
  default disclosure line stands; Westminster Place is not mentioned. External links: https, government hosts only.
- The assessment (assessment.js) is not read or written. The beacons, the tour form, its consent text and the stored
  consent statement are not touched. The owner's regression checks stay as they are; the navigator's own checks in
  tools/test_paying_nav.js and tools/simple_first_check.mjs are rewritten for the new tool and every changed or removed
  check is listed in the PR.
- Accessibility for older readers: 19px text, 56px buttons, focus moved to each new screen's heading, usable by
  keyboard alone, readable at 320px, a print style.

## Three stages, three tasks

1. THE CONTENT MODEL (this task). In a new branch off main (claude/pay-plan), a data module holding every lever: its
   texts for the five card parts, the answers that put it on a list or set it aside (as data, not code), its figures by
   F key, its guide and its official page, its warnings. With it research/pay-plan-evidence.md: for every factual
   sentence and figure, the page read that day and the words it rests on. An independent reader checks the module
   against the sources, as for a guide. Done when the reader's findings are fixed and re-checked.
2. THE TOOL. The questions, the gap, the plan, print; the home band's new intro; unit tests rewritten (the ranking for
   every scenario below, the figures test, the no-promise test, the privacy test, links exist, hosts allowed).
3. THE PROOF. The browser gate's navigator checks rewritten; every suite and the gate green on the final tree; the
   scenarios walked in a real browser at phone and desktop width with a saved screenshot of each plan under
   ops/proposals/pay-plan-shots/ on the state branch; an independent reader walks each scenario AS THAT FAMILY and
   records what was unclear, wrong, missing or frightening; fixes; then the review pull request, with the scenario table,
   the changed checks, the privacy wording and anything that needs the owner.

## The families (acceptance: the supervising session runs these itself before proposing)

A. Widow, alone, assisted living, about $1,500 a month, $9,000 saved, no home, no service. Leads with Supportive
   Living and what she would pay there; shows the Medicare Savings Program, Extra Help and Benefit Access; step one is a
   free call. "Private payment" is not a recommendation anywhere.
B. The same with $60,000 saved. The gap in dollars, the months her savings cover, when to apply, what to ask a
   community about turning to Supportive Living later, the look-back warning, the tax rule.
C. Married, husband to a nursing home, wife stays in their house, $180,000 saved. The spouse's protections with their
   figures, Medicaid's look-back and estate recovery, what Medicare pays for a short stay and when it stops, policies.
D. Widow of a wartime Veteran, assisted living, $2,100 a month, $45,000. Aid and Attendance as a ceiling reduced by
   income, the net worth limit, never pay to file, an accredited representative; Supportive Living later.
E. Veteran in VA health care, at home, needs daily help. Veteran-Directed Care, a home aide, adult day, respite; the
   Community Care Program if the savings answer allows; the caregiver programmes.
F. At home, $1,300 a month, $5,000 saved. Community Care Program, PACE only if its guide's area fits, the Medicare
   Savings Program, Extra Help, Benefit Access, meals, adult day.
G. $7,500 a month, $600,000, a house, a long-term-care policy. Leads with claiming the policy; the tax rule; quote
   questions; home care against assisted living in dollars. Public programmes appear under "probably not" with reasons.
H. Memory care, $2,800 a month, $120,000, life insurance, a house. The policy's options and cautions, the house and
   Medicaid, Supportive Living dementia settings, the GUIDE respite, the tax rule.
I. "Not sure" to everything. A neutral plan: the free counsellor first, the main levers with what to find out, nothing
   marked as fitting.
J. Short rehabilitation after a hospital stay. What Medicare pays and for how long with its figures, the fast appeal,
   what happens when the covered days end.
Also: no income typed, zero income, a quote below income (no gap), absurd numbers, keyboard only, 320px, print.

## What the supervising session checks before it proposes

Every figure against F and the official page; every scenario above in a browser, read as that family; the wording test
by eye as well as by grep; that nothing leaves the browser (the network log); every suite and the gate on the final
tree; the changed checks one by one. Then it is proposed to the owner with the screenshots. He merges or says no.
