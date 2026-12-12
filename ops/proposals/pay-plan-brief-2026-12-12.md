# The payment tool, rebuilt around affording care (brief, VERSION 2, 12 Dec 2026)

Written by the supervising session for the worker. VERSION 2 replaces version 1 of the same day: the owner clarified
the vision at 15:32 Chicago, before any work began. Where a task, a note or a memory of version 1 disagrees with this
file, this file is right. It is a product rebuild, not a re-ordering, and it ends in ONE review pull request that the
supervising session reviews and tests independently before it is proposed to the owner. Nothing goes live without his
merge.

## The goal, in his words

"My ultimate goal is for someone who enters our website thinking, 'I can't afford senior care,' to leave thinking, 'I
didn't know I had all these options, and now I know what to do.'"

"The primary objective is to genuinely help people discover how to afford senior care, especially those who have limited
resources and believe they cannot afford the care they need." "I want someone to complete the assessment and discover
meaningful financial assistance, benefits, programs, and opportunities they never knew existed. I want the experience to
be exceptionally helpful, not simply another explanation of the five common payment methods."

What he put first, in his order: "Government assistance programs at the federal, state, and local levels. Lesser-known
benefits, subsidies, grants, and financial assistance directly related to senior care. Existing insurance coverage and
veterans' benefits. Affordable alternative care arrangements that appropriately meet the person's needs. Practical
opportunities to reduce the actual cost of care. Ways to combine compatible benefits and funding sources. Clear
instructions on how to access these resources, whom to contact, and what to do next. Free professional assistance for
situations requiring more detailed financial or eligibility guidance."

"Keep the experience simple and private." "I am concerned that visitors may feel uncomfortable sharing their income,
savings, assets, or other personal financial information on an unfamiliar website, even if the information stays in
their browser. Do not make sensitive financial questions necessary to receive meaningful recommendations. Prefer simple,
nonintrusive questions that help identify relevant resources."

"I do not want the tool to become a personal financial planning service. It should not recommend selling someone's home
or car, cutting their household expenses, sacrificing their lifestyle, or exhausting their savings. Those are personal
decisions that may require professional guidance."

"Every recommended resource should explain: What it is. Why it may be relevant to the person's situation. How it could
help them afford care. Potential financial benefits or savings, where reliably verifiable. Important eligibility
requirements or limitations. Exactly how to get started."

"Avoid overwhelming visitors with irrelevant resources or presenting private payment as the default solution simply
because it is common." "Never guarantee eligibility, coverage, availability, or savings. Maintain our independence and
prioritize the visitor's best interests over generating tour inquiries." "You have the freedom to independently
research, innovate, and improve the experience beyond my suggestions, provided it remains aligned with this objective."

From his first message (15:02): "It currently feels like it explains payment methods rather than genuinely helping
families afford senior care." "Do not simply reorder the existing results." "Preserve privacy, independence,
disclosures, and existing safeguards."

## What changed from version 1 (read this if you saw version 1)

- NO QUESTION ABOUT MONEY. Version 1 asked income and savings in ranges and whether the family owns a home. All of that
  is gone, not made optional: the tool has no question, choice, tick box or field about income, savings, assets, a
  home, a car, debts or any amount, and no typed input at all.
- NO ARITHMETIC ON THE FAMILY'S NUMBERS. Version 1 led with a personal gap. The tool now shows what the care typically
  costs (from F) and what each resource may take off that; the family's own sums are done on paper (the printed plan
  carries a blank worksheet) or with the free counsellor.
- NO FINANCIAL PLANNING. No resource and no sentence recommends selling or borrowing against a home or a car, cashing
  in, selling or surrendering a policy, cutting household spending, or spending down or giving away savings.
- SIX PARTS for every resource (his list above), not five.
- ORGANISED BY THE CALL THAT OPENS IT, so that many programmes become two or three phone calls.
- WHAT CAN BE USED TOGETHER is its own part of the plan.
- FREE PROFESSIONAL HELP is named for every kind of question the tool does not answer.
- NO PROMPT TOWARD A TOUR anywhere in the tool or the printed plan.
- THE PRIVACY SENTENCES DO NOT CHANGE: "no financial details are asked for" on the home page stays, and stays true.

## What is wrong today (paying-nav.js on main, read 12 Dec)

Three questions (care type, Veteran, policy) re-order the same five payer cards. A widow living on Social Security who
picks assisted living is shown "Private payment and a written quote" first and "Illinois Medicaid" third. She is never
told that in a certified Supportive Living community Medicaid pays for the care and she pays room and board out of her
income; nor about the Medicare Savings Program, Extra Help, the Community Care Program or adult day; nor whom to call
this week. The site already holds almost all of that, verified, in some ninety guides and the F block. The tool does not
use it.

## The new experience: "what help is there, and what do I do first"

Same place (the home page band #paying-nav, the menu links and the assessment's entry button with its care type stay
where they are; the sentences beside them are rewritten as the rules below say), same widget container, new tool. SIMPLE-FIRST.md rules hold: one question per screen, plain words, big
buttons, details one tap away.

### The questions: four, none about money

Each has one line saying why it is asked, and "Not sure" or "Rather not say" is always a complete answer.
1. The help being considered: at home; adult day; assisted living; memory care; a nursing home; short rehabilitation
   after a hospital stay; not sure. (The assessment's entry button still carries its care type in.)
2. Is the person married: yes, and the husband or wife will stay at home; yes, and both need care; no (single, divorced
   or widowed); rather not say.
3. Military service: the person served; their husband or wife served (living or not); no; not sure.
4. What the person already has (tick what applies, at most six boxes): Medicare; a Medicare Advantage plan; Medicaid (a
   medical card from the State); a long-term-care insurance policy; life insurance; VA health care; none or not sure.
A fifth question (for example age under 60, 60 to 64, 65 or older) is allowed only if the content model shows it changes
which resources are shown for a real share of families; otherwise the age rule is one line inside the resource. Local
help is shown labelled "if the person lives in Evanston" rather than asked for. A question earns its place only by
changing the list.

How the tool stays useful without asking about money: programmes that look at income or savings SHOW THEIR OWN LINE, in
the State's or the agency's dated figures, and the family compares itself in private. Every resource carries one of two
plain tags: "Does not look at income or savings" or "Has income or savings limits: the lines are shown". The family
never tells the site which side of a line it is on.

### The plan

1. THE HEADLINE: how many options the answers point to and how many calls open them ("7 options to check. 3 calls."),
   then one line of context: what this care typically costs, from F, named with its survey and year. No promise and no
   count of "things you did not know".
2. START WITH A FREE CALL: the one free person who can check the most of this list for that situation (see "The doors").
   What to say, in the family's words, and what to have at hand.
3. YOUR OPTIONS, grouped under the call that opens them. Order inside the plan: first what the person ALREADY HAS
   according to the answers (a policy, service, Medicare for this kind of care, Medicaid); then programmes that pay for
   the care itself; then lower-cost ways to get the same help; then what lowers other bills and so leaves more for care;
   then questions that can lower a quote. At most eight resources on the main list, the first three or four open, the
   others one tap away with the same six parts; anything further is a one-line row under "also worth asking about".
   "Private payment" is never a recommendation: the price appears as context only.
4. WHAT CAN BE USED TOGETHER: only pairs that an official page or a live guide states (see "Combining").
5. BEFORE YOU SIGN OR PAY ANYONE: a short caution, not advice (never pay anyone to file a VA claim; what a
   responsible-party signature means; before moving money or property, speak to the free help first, because some moves
   can cost eligibility and this tool does not advise on them).
6. WHAT WILL NOT PAY, in one or two lines, so the family stops chasing it (Medicare and assisted living room and board,
   and the like).
7. SET ASIDE FOR NOW: what the answers rule out, each with the reason and what would change it. Collapsed, never
   hidden.
8. PRINT, for a family meeting or a counsellor. Page one is the action plan: the calls with their numbers, what to
   say, what to have at hand, and a blank worksheet "your own numbers, on paper" (the price you were quoted, what comes
   in each month, the difference). The listed resources follow with all six parts. Then Start again, the default
   disclosure line, and "Nothing here decides eligibility: the agency, the insurer or the community does."

### The six parts of every resource (his list; the labels may be plainer, the parts may not be merged or dropped)

- WHAT IT IS: one or two plain sentences.
- WHY IT MAY FIT YOU: the family's own answers, named ("You chose assisted living and ticked Medicare").
- HOW IT HELPS PAY FOR CARE: what it pays for, or which bill it removes or lowers.
- WHAT IT COULD BE WORTH: only a dated figure from F or one that stands on the live guide it links to, named as a
  ceiling or an example where it is one. Otherwise, in these words or plainer: "No reliable figure: it depends on ...".
- WHO QUALIFIES AND THE LIMITS: the two or three main tests, the programme's own income or savings line where it has
  one, and what a family should know before counting on it (a waiting list, not every community takes part, the State
  may claim against an estate, a benefit that falls when another starts). Hedged; the agency decides.
- HOW TO START: one action. The office, the phone number or form exactly as the official page prints it, what to say,
  what to have at hand. Then our guide and the official page.

### The doors (free people who do the checking)

His eighth priority. Every plan names the free help that fits, and every question the tool does not answer is sent to
one of them, never to a paid adviser by name. Verify each on its official page that day:
- the Illinois Senior HelpLine (F ccp_line) and the local Care Coordination Unit: the Community Care Program
  assessment, adult day, meals, caregiver support, a full benefits check;
- the Senior Health Insurance Program: free, unbiased Medicare counselling (Medicare Savings Program, Extra Help, what
  a plan covers); the City of Evanston's pages say it is offered at the Levy Senior Center;
- a VA-accredited representative or an Illinois Department of Veterans' Affairs service officer: free, for every VA
  claim;
- the City of Evanston's Senior Services office and its Long-Term Care Ombudsman (cityofevanston.org), for Evanston
  residents: local options, and a resident's rights when money runs out or a move is forced;
- free legal help for people 60 and older through the Department on Aging's network, for a denial, an appeal, or the
  questions about a home, savings or a husband's or wife's income that this tool does not touch;
- the IRS Tax Counseling for the Elderly programme (irs.gov): free tax help for people 60 or older, which pairs with
  the medical-expense deduction;
- the hospital's discharge planner or social worker, for rehabilitation and what follows it;
- the Illinois Department of Insurance, for a claim an insurer has refused.
One sentence in the plan says plainly that deciding what to do with a home, savings or a policy is outside this tool and
is a matter for the family and, if they wish, a lawyer or adviser of their own choosing.

## The catalogue

Start from what the site has verified, by guide and by F key; then look further. Nothing is added that is not read on
an official page that day.

FROM THE LIVE GUIDES (each resource links to its guide):
- Programmes that pay for the care: illinois-supportive-living-program (hfs_room_board, hfs_double, pna, the 2027
  amounts); illinois-medicaid-long-term-care with the protections for a husband or wife at home (csra_2026, csmna_2026),
  illinois-medicaid-pending-nursing-home, illinois-fide-snp-explained; illinois-community-care-program (ccp_assets,
  ccp_line: in-home help, adult day, emergency response, a medication dispenser); illinois-pace-program (only where the
  guide says it serves); medicare-guide-model-dementia-care; medicare-home-health-care; medicare-hospice-benefit-explained
  and hospice-in-assisted-living-illinois; rehab-hospital-or-nursing-home-rehab-medicare and
  medicare-fast-appeal-hospital-rehab-discharge (partA_deductible, snf_coins, snf_total_80).
- For Veterans and survivors: va-aid-and-attendance-benefit (the va_ keys as ceilings reduced by income; the net worth
  limit as VA's line; va_nh_medicaid_rate as the limit when Medicaid pays a nursing home); va-veteran-directed-care-program;
  va-home-based-primary-care-and-aide; va-nursing-home-and-respite-care; va-caregiver-support-program;
  adult-day-care-medicare-illinois-va.
- What the person may already have: long-term-care-insurance-assisted-living-illinois (how a claim starts);
  life-insurance-pay-for-assisted-living-illinois, used ONLY for the question "does the policy have a long-term-care,
  chronic-illness or accelerated benefit, and how is it claimed": never selling, surrendering or borrowing.
- Lower-cost ways to get the help: home-care-or-assisted-living-illinois; adult day (adult_day_daily); a shared room;
  Supportive Living communities; evanston-respite-care; illinois-hire-family-member-caregiver;
  illinois-family-caregiver-support-program; illinois-home-delivered-meals; independent-living-evanston (subsidised
  housing with services brought in). Each says when it fits and when it does not (nights alone, wandering, two-person
  help), from levels-of-senior-care-explained, and points to the site's six care questions for anyone unsure.
- What lowers other bills: illinois-medicare-savings-program; medicare-extra-help-prescription-drug-costs;
  assisted-living-tax-deduction-parent; medicare-durable-medical-equipment-coverage;
  incontinence-supplies-medicare-medicaid-illinois; home-modifications-stair-lift-ramp-illinois.
- Questions that can lower a quote: assisted-living-quote-checklist-illinois, illinois-assisted-living-rate-increase,
  assisted-living-money-runs-out-illinois (the community fee, the care level and how it is reassessed, a second-person
  fee, what a rise is tied to, whether the community is Supportive Living certified or keeps residents who later turn
  to Medicaid, whether it has a fund for residents whose money runs out). Questions only: no discount is promised.
- Whom to call: evanston-who-to-call, illinois-who-to-call, illinois-senior-health-insurance-program,
  illinois-money-management-program, illinois-home-care-ombudsman-program.

CANDIDATES TO RESEARCH (the supervising session found these on 12 Dec; each still needs its page read and quoted):
- Emergency Senior Services: the Department on Aging's gap-filling funds for an older adult in a crisis, reached
  through the Care Coordination Unit (omb.illinois.gov catalogue page; a Department programme overview on
  illinois.gov). If the only door is the care coordinator, the resource says "ask the care coordinator about it".
- City of Evanston (cityofevanston.org): the Senior Services office, the Long-Term Care Ombudsman, help applying for
  Benefit Access, the Access Evanston Program. Use what bears on care or on staying at home; label it for Evanston
  residents.
- Illinois Veterans' Homes (veterans.illinois.gov): five homes, one in Chicago; the home's page says residents with
  income pay a monthly maintenance charge and that being unable to contribute does not prevent admission.
- VA Medical Foster Homes and Community Residential Care (va.gov/geriatrics): the Veteran pays room and board, VA
  brings the care. List only if the local VA medical centre's own page shows the programme.
- A surviving husband or wife who receives VA Dependency and Indemnity Compensation and needs daily help (va.gov).
- Extra benefits a Medicare Advantage plan may carry (medicare.gov): the step is "call the number on the card and ask".
- Medicare's rule that people in a Medicare Savings Program also get Extra Help (medicare.gov): a pair for "together".
- The credit for dependent care when a parent lives with a working son or daughter and goes to adult day (irs.gov).
- Free legal help for people 60 and older (the Department on Aging's pages); HUD's supportive housing for older people
  (hud.gov) and the Housing Authority of Cook County's buildings (thehacc.org); the Home Services Program for a person
  under 60 (illinois.gov); the Department of Insurance's help with a refused claim (illinois.gov).
- Then look further yourself, at federal, State and local level, for help a family in this situation has rarely heard
  of. That is the heart of the owner's request.

NOT IN THE TOOL, and why:
- Reverse mortgages, selling or renting a home, selling a car, life settlements, annuities, any way of rearranging
  savings, "spending down": his line on financial planning. The guides reverse-mortgage-parent-assisted-living-nursing-home
  and selling-parents-house-illinois-medicaid are not linked from the tool. The look-back and estate-recovery guides may
  be linked only inside a resource's limits or the caution, never as something to do.
- Property-tax relief, transit and utility discounts, food help: not about paying for care. One line under the free
  call says a full benefits check can find them.
- An Illinois income-tax credit for family caregivers: no enacted credit was found on 12 Dec. The bills read (House
  Bills 1369 and 1900, 104th General Assembly) had not left the House Rules Committee. Unless a Public Act is found on
  ilga.gov, it is not listed: a bill is not a benefit.
- Anything whose only official page is on a host outside check-guides.js PRIMARY_HOSTS: not built. List it in the pull
  request under "needs the owner: a new source host", with what it would add.
- The VA page still prints its rates "From December 1, 2025, to November 30, 2026" (read 12 Dec 2026) and F matches it.
  Read it again at build time; if VA has posted the next year's, F changes in its own commit and the PR says so.

## Combining

A short part of the plan, built from a table of pairs in the data module. A pair is listed only when an official page
or a live guide states it, in three kinds: "can be used together", "one pays first, then the other", "one reduces or
ends the other". Examples to verify, not to copy: Medicare for the medical part beside any way of paying for the care;
a Medicare Savings Program and Extra Help; a long-term-care policy and the medical-expense deduction (only what is not
reimbursed); the Community Care Program and Medicare home health; VA pension with Aid and Attendance in assisted living,
and what happens to it when Medicaid pays a nursing home (va_nh_medicaid_rate); PACE in place of other programmes;
hospice beside room and board. A pair that cannot be verified is left out, not hedged.

## Rules that do not bend

- PRIVACY: nothing is typed. Every answer stays in the browser. No request carries an answer: the only requests are the
  two existing beacons (started, completed), unchanged, with no parameters. No storage of any kind, no cookie, nothing
  in the address. No name, contact field, diagnosis, birth date or amount is asked. A unit test and a browser check
  prove it.
- NO FINANCIAL QUESTION: a unit test fails if any question, choice, hint or field mentions income, savings, assets,
  debts, what the family can afford, owning a home or a car, or a dollar amount, or if the tool renders any text or
  number input. ("At home" and "a nursing home" as places of care are not that.)
- NO FINANCIAL PLANNING: a unit test greps every rendered plan for recommendations to sell, borrow against, cash in,
  surrender, spend down, give away or cut back. The one caution in part 5 is the only place such words may stand, and
  only as "speak to the free help first".
- NO PROMISE: "may", "could", "worth checking". Never "you qualify", "you are eligible", "you will save", "is covered",
  "will pay", "guaranteed", "available to you". Eligibility, coverage, availability and savings are each the agency's,
  the insurer's or the community's to decide, and the plan says so. A unit test greps every scenario's plan.
- EVERY FIGURE equals an F value or stands word for word on the live guide it links to; a unit test reads F and _dist
  and fails on any other dollar amount or percentage. Each figure shows its year. Every phone number is as the official
  page prints it and is listed in the evidence file with the page.
- NOT OVERWHELMING: a unit test holds the caps (eight resources on the main list, three calls) for every combination of
  answers, and fails if a resource that an answer rules out appears on the main list.
- INDEPENDENCE: no community is named or ranked; no lead is collected; no link or button to the tour-request form
  anywhere in the tool or the printed plan (a unit test; the site's menu is unchanged); where the lower-cost answer is care at home or a
  Supportive Living community rather than a private-pay community, the plan says so plainly. The default disclosure
  line stands. Westminster Place is not mentioned. External links: https, hosts in PRIMARY_HOSTS only.
- The home page's sentence "Nothing is decided and no financial details are asked for." stays word for word. The
  privacy page is not touched, and the PR says so with the diff to show it.
- EVERY SENTENCE THAT DESCRIBES THE TOOL must be true of the new one. Four places describe the old one (read 12 Dec):
  index.html, the band's first sentence ("Three short questions put the five main ways families pay in the order worth
  checking first.") and its no-JavaScript line; app.js, the paragraph above the assessment result's entry button;
  build-guides.py, pay_nav_line on the eight guides in PAY_NAV_GUIDES. Rewrite each to say what the new tool does,
  promise nothing, and keep "nothing decided, nothing collected" where it stands. The band's heading may change; the
  menu labels, the button, the address /?pay=guide#paying-nav and the counted steps do not. The list of guides that
  carry the line grows only with a reason given in the PR. Search the tree for any other description before the PR.
- The assessment (assessment.js) is not read or written. The beacons, the tour form, its consent text and the stored
  consent statement are not touched. The owner's regression checks stay as they are; the navigator's own checks in
  tools/test_paying_nav.js and tools/simple_first_check.mjs are rewritten for the new tool and every changed or removed
  check is listed in the PR.
- Accessibility for older readers: 19px text, 56px buttons, focus moved to each new screen's heading, usable by
  keyboard alone, readable at 320px, a print style.

## Three stages, three tasks

1. THE CONTENT MODEL. In a new branch off main (claude/pay-plan), a data module holding: the questions; every resource
   with its six parts, the answers that put it on a list or set it aside (as data, not code), its tag, its figures by F
   key, its guide and its official page; the doors; the pairs; the cautions; what will not pay. With it
   research/pay-plan-evidence.md: for every factual sentence, figure, phone number and pair, the page read that day and
   the words it rests on; and the resources found but not built, each with its reason. An independent reader checks the
   module against the sources, as for a guide, and reads it once more as a family that believes it cannot afford care:
   what here would be news to them, and what could they not act on. Done when the findings are fixed and re-checked.
2. THE TOOL. The questions, the plan, print; the four descriptions of the tool rewritten; unit tests rewritten (the plan for every
   family below; no financial question; no financial planning; no promise; the six parts present for every resource; the
   figures test; the caps; the privacy test; no tour link; links exist; hosts allowed).
3. THE PROOF. The browser gate's navigator checks rewritten; every suite and the gate green on the final tree; the
   families walked in a real browser at phone and desktop width with a saved screenshot of each plan and of one printed
   page under ops/proposals/pay-plan-shots/ on the state branch; an independent reader walks each one AS THAT FAMILY and
   records what they learned that they did not know, what they would do first, what was unclear, wrong, missing or
   frightening, and anything that felt like being asked about money; fixes; then the review pull request, with the
   scenario table, the changed checks, the rewritten descriptions of the tool, the statement that no privacy text and no
   counted step changed, the resources not built, and anything that needs the owner.

## The families (acceptance: the supervising session runs these itself before proposing)

The tool never learns what a family has. Each family below knows its own means; the test is whether the plan lets THAT
family find its best options near the top, check itself against the lines in private, and know its first call.
A. A widow living on Social Security with little saved, assisted living, no service, Medicare. Finds Supportive Living
   with what a resident pays there and the State's line; the Medicare Savings Program and Extra Help; care at home with
   the Community Care Program and adult day as the lower-cost way; her first call. "Private payment" is nowhere
   recommended.
B. The same with moderate savings. Sees the same doors, reads the line and understands she is above it today; is told
   what to ask a community about residents who later turn to Supportive Living or Medicaid; is sent to the free help for
   the question of timing. Nothing tells her what to do with her savings.
C. Married, the husband to a nursing home, the wife stays at home. The protections for the wife with their figures,
   what Medicare pays for a short stay and when it stops, Medicaid's limits including estate recovery, the ombudsman,
   free legal help.
D. The widow of a wartime Veteran, assisted living. The survivor's pension with Aid and Attendance as a ceiling reduced
   by income, VA's own net worth line, never pay to file, an accredited representative; Supportive Living.
E. A Veteran in VA health care, at home, needing daily help. Veteran-Directed Care, a home aide, adult day, respite,
   the caregiver programme, an Illinois Veterans' Home; the Community Care Program.
F. At home on a small income. The Community Care Program with what it brings, PACE only if its guide's area fits, the
   Medicare Savings Program, Extra Help, meals, caregiver support, Evanston's local help.
G. A comfortable couple with a long-term-care policy, assisted living. Leads with claiming the policy; the tax rule;
   what Medicare still pays; quote questions. Programmes with limits are present and plainly marked, so they are passed
   over in seconds. Nothing suggests doing anything with a home or savings.
H. A daughter asking for her mother, memory care, the mother has life insurance. The GUIDE respite, Supportive Living's
   dementia settings where the guide names them, the one question to put to the life insurer, adult day, the tax rule
   for a family member who pays, hospice when the guide says it applies.
I. "Not sure" or "rather not say" to everything. A neutral plan: the free call first, the main doors with what to find
   out, nothing marked as fitting.
J. Short rehabilitation after a hospital stay. What Medicare pays and for how long with its figures, the fast appeal,
   what happens when the covered days end, home health.
K. Already on Medicaid, at home, the family wondering about assisted living. Supportive Living as a step to raise with
   the caseworker, the Community Care Program, nothing about applying for what she has.
L. A parent living with a working son or daughter who pays for adult day. The dependent-care credit and the
   medical-expense deduction if verified, caregiver support and respite, free tax help.
Also: every question skipped, keyboard only, 320px, print, the assessment's entry button carrying each care type.

For every family the reader must be able to answer three things from the plan alone: two options I had not heard of;
the first call I would make and what I would say; nothing here asked me about my money.

## What the supervising session checks before it proposes

Every figure and phone number against F and the official page; every family above in a browser, read as that family;
the wording tests by eye as well as by grep; that nothing is typed and nothing leaves the browser (the network log);
that no privacy text changed; every suite and the gate on the final tree; the changed checks one by one. Then it is
proposed to the owner with the screenshots. He merges or says no.
