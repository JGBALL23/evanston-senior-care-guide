# Payment tool: the supervising session's independent review, round 1 (13 Dec 2026)

Pull request 283, claude/pay-plan at 0eb952c. Reviewed against the brief, version 2, and the owner's words: "easy to
understand", "avoid overwhelming visitors", "now I know what to do".

## What I ran and read myself

- Every suite of the publish script on the final tree: 19 of 19 pass; the build reproduces the committed _dist.
  tools/test_pay_plan.js 538,572 and tools/test_paying_nav.js 1,082,121 pass; the gate 381 of 381.
- My own browser walk (Playwright, 390 and 1280 px, thirteen families: A, C to L, a Veteran in a nursing home with a
  Medicare Advantage plan, memory care with a wife at home and nothing ticked): no page error, no input element, storage
  and cookies empty, nothing in the address but #paying-nav, no sideways scroll, 56 px buttons, 19 px text, no link to
  the tour form, every outside link on an approved government host. The tool sent its two beacons and nothing else.
- The whole content model, the builder and the screens, line by line.
- Official pages read again by me on 13 Dec: the Community Care Program page (60, $17,500, what is exempt, the Medicaid
  application, the services, the HelpLine number); the Chicago Veterans' Home page (telephone, the charge from income
  alone, no bar for inability to contribute, 70% to 100% ratings); the City of Evanston ombudsman page (the hotline as
  its tel link, the email, who it serves); the IRS page (800-906-9887, 60 and older, free); Medicare.gov on Extra Help
  ($23,940 and $18,090 for one person; for 2027 $0, $0, $5.80, $14.40); HFS on Supportive Living ($874, $625.50, $120).
  No disagreement with the tool. No promise word and no planning word in any of the thirteen plans.

The content is the strong part: careful, dated, hedged, and it finds things a family has not heard of (the State's
notice of 8 May 2026 on private-pay periods, the Veterans' Homes charge, GUIDE respite, Emergency Senior Services).
What stands between it and the owner is how it reads on a phone.

## Must fix before it is proposed

M1. SHORT NAMES. A resource has no name: the card's title is its whole "what" sentence, and "What it is" repeats the
same words directly under it. Give every resource a `name` (48 characters at most, not a sentence: "Supportive Living
Program", "Community Care Program", "Your long-term-care policy", "VA pension with Aid and Attendance") and a `gist`
(110 characters at most). The card's title is the name, the gist under it, then the tag. Set-aside rows, overflow rows
and the calls use the names.

M2. THE PLAN OPENS SHORT. Family A's plan is about 12,500 CSS pixels tall at 390 px (fifteen screens) and prints on
nine pages. (a) Only the first option opens by default; the others are rows (name, gist, tag) that open to the six
parts. (b) The first call is shown in full; later calls are rows that open, with name and telephone number visible
when closed. (c) "Also worth asking about": six rows at most, in the data's order; what does not fit is left to the
guides. (d) Print: four letter pages at most for every family in the brief (smaller type in print, page one still the
calls and the worksheet). Checks: the browser gate measures the opened plan's height at 390 px for families A, E and I
(6,000 CSS pixels at most, under half of today's); the unit test holds the new caps; the print check counts pages for A, E and I.

M3. THE CALLS SAY WHAT THEY OPEN, IN THE ORDER THAT MATTERS. (a) Doors that share one telephone number are one call
named after the line (Illinois Senior HelpLine), with an "Ask for" list: one line per merged door (whom to ask for, and
about which options on this plan, by name). (b) Every call lists the options on the plan that it opens ("This call can
check: ..."), so the family sees that seven options are two calls. (c) Order: the call behind the first option on the
plan comes first (after a hospital stay the discharge planner stays first), not the door with the most options. Today
family C's first call is headed "Senior Health Insurance Program (SHIP)" with the Medicare Savings Program script,
while the protections for a wife at home sit in "also ask about". (d) When the first option is something the person
already has and its first step is not a door (the insurer's claims number, the plan's member services, the VA primary
care team), one line above the calls says so: "First, use what the person already has: <name>. <first sentence of its
how to start>" (family G should begin with the policy, not the HelpLine).

M4. WHAT TO SAY FITS THE CARE CHOSEN. Three scripts for the HelpLine at most, in the data: assisted living, memory care
and a nursing home (asks about Supportive Living and the Medicaid application as well as an assessment); help at home
and adult day (the Community Care Program assessment); not sure (the general one, as now).

M5. SUPPORTIVE LIVING: ITS LINE, AND WHAT A RESIDENT PAYS, IN PLAIN WORDS. It is the first option for the family the
owner has most in mind, and that family cannot check itself against it. (a) Add Medicaid's savings rule with the figure
the Medicaid guide carries ($17,500 uncounted for one person who is aged, blind or disabled), said as Medicaid's rule.
(b) Say what a resident pays in HFS's own terms (resident fact sheet, read 13 Dec): all countable income, after medical
expenses, health insurance premiums, the personal needs allowance and the room and board charge, goes toward the care;
a resident whose income equals the SSI amount pays room and board only. Two short sentences; no new figure unless it
goes into F or the guide first. (c) Break the long "who qualifies" paragraph into short sentences: who qualifies; then
what to know (few sites near Evanston, waiting lists, the 8 May 2026 notice).

M6. A WRONG "ONLY". "A family member can be the paid helper only through an enrolled person's Community Care Program
provider" contradicts the Veteran Directed Care row. Say what the guide says about the Community Care Program alone.

M7. US SPELLING: "subsidised", "subsidises" (pay-plan-data.js, senior housing). The spelling check missed them: extend
it (-ise, -isation, programme, centre, counsell-, enrol, licence).

M8. THE UNDER-60 ROW DOES NOT EXIST. The data's comment says younger people "are pointed to the Home Services Program
row". Add the pointer (an "also" row for help at home, verified on the Department of Human Services' own page, number
as printed) or correct the comment and add one line to the Community Care Program's limits.

M9. VETERANS' HOME AND AID AND ATTENDANCE. The Chicago home's page says residents who qualify for the Aid and Attendance
allowance pay an additional charge equal to it. Add it to the home's limits and as a pair (kind: reduces) when both
rows are on a plan.

M10. THE NOT-SURE PLAN. Eight heavy programs and twenty-one also-rows are not a neutral short plan. When the kind of
help is "Not sure": the calls; five options at most (the broad doors); one line, "Answer the first question to narrow
this list", with the Change button; "also" capped as in M2.

## Should fix in the same round (skip any that needs a new source host, and say so)

S1. The dependent-care credit (IRS Publication 503) for a parent who lives with a working son or daughter and goes to
adult day or has help at home: verify the tests and add it for help at home and adult day (family L has nothing of its
own today).
S2. "What will not pay": if a live guide or HFS says it, that Illinois Medicaid does not pay in a licensed assisted
living community outside the Supportive Living Program.
S3. Hospice lines reach families who said nothing of a terminal illness (A, D, G): the also-row only for memory care
and a nursing home; "Hospice does not pay room and board" only when the hospice row is on the plan.
S4. "Help at home instead" is tagged as having limits; paying privately has none. Tag it open; the Community Care
Program's line stays in its text.
S5. Benefit Access is an also-row for everyone: keep it for help at home and adult day only.
S6. The Evanston call's official link is the City's home page: link the page the number was read on.
S7. The Long-Term Care Ombudsman is in the data and reaches no plan. One closed row, "Free help if a bill or a move is
in dispute", for assisted living, memory care, a nursing home and rehabilitation.
S8. Draft, in the pull request's body, the replacement text for SIMPLE-FIRST.md section 7 and line 205.
S9. Read every telephone number in the tool once more on the page that prints it and list them with their pages in the
evidence file (North Shore Senior Center's 847-864-3721 is described as the Niles centre: confirm which office it is).

## Not to change

The four questions, the six parts, the content rules and their tests, the two beacons, the privacy page, the sentence
"Nothing is decided and no financial details are asked for.", the assessment, the tour form. No new source host.

## Done when

Every must is fixed and every should is fixed or answered in the pull request; all suites, the gate and the browser
walk pass on the final tree; phone screenshots of the opened plan for families A, C, G and I and the printed plan for
A are on the state branch under ops/proposals/pay-plan-shots/round-2/; the pull request's body says what changed, check
by check; ops/operator/NEXT.md section 5 says "pay plan: round 1 fixed, ready for the supervising session".
