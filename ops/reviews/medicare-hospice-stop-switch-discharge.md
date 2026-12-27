# Reader review: medicare-hospice-stop-switch-discharge

Reviewed 2026-12-27 at commit da5ba8a (branch drafts), clone in /tmp/reader-medicare-hospice-stop-switch-discharge. Page: `_dist/guides/medicare-hospice-stop-switch-discharge/index.html`. No repository file changed.

quotecheck.py: 5 quotations, 5 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 cited pages, 0 unreadable. I also fetched both cited sources myself and read them in full:
- Medicare Hospice Benefits, CMS Product No. 02154, March 2026 (https://www.medicare.gov/publications/02154-medicare-hospice-benefits.pdf). Its footer says "CMS Product No. 02154 • March 2026".
- Medicare.gov, Hospice care (https://www.medicare.gov/coverage/hospice-care), including its expandable drawers.

The checker reports no heading for the PDF quotations, so I took the headings below from the booklet itself.

## Claims table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "You always have the right to stop hospice care at any time." | Parent getting Medicare hospice | Anyone getting Medicare hospice, no payer limit (booklet p.9, "Stopping hospice care"; Medicare.gov "Can I stop hospice care?") | same |
| Q2 | "You have the right to change your hospice provider once during each benefit period." | Parent getting Medicare hospice | Anyone getting Medicare hospice (booklet p.9, "Note:" after "How long you can get hospice care"; Medicare.gov "Provider requirements") | same |
| Q3 | "You can get hospice care for two 90-day benefit periods followed by an unlimited number of 60-day benefit periods." | Medicare hospice | Medicare hospice (booklet p.8, "How long you can get hospice care") | same |
| Q4 | "No one should ask you to sign any forms about stopping your hospice care if you didn't ask for them." | Parent who is stopping | Patient (booklet p.9, "Stopping hospice care") | same |
| Q5 | "The right to ask for a review of your case." | Medicare rights. The next sentence limits it to a parent whose condition the hospice says has improved enough to end eligibility | "As a person with Medicare" (booklet p.11, "Your Medicare rights"). The bullet limits the review to the case where the provider or doctor believes you're no longer eligible "because your condition has improved" | same |
| C1 | Short answer: "Your parent can stop at any time, switch once each benefit period, and challenge a discharge." | Any discharge, for any reason | The review right covers only a finding of no longer eligible "because your condition has improved" (booklet p.11, "Your Medicare rights"). The sources say nothing about review of discharges for other reasons | SCOPE DEFECT. Corrected sentence: "Your parent can stop at any time, switch once each benefit period, and ask for a fast review if the hospice says they no longer qualify because their condition has improved." |
| C2 | Provider should give a notice explaining the right to an expedited (fast) BFCC-QIO review; if you don't get it, ask; the notice lists the BFCC-QIO's contact information | Improved-condition eligibility disagreement | Same case (booklet p.11, "Your Medicare rights") | same |
| C3 | After stopping, a parent in Original Medicare continues in Original Medicare and, if eligible, can go back to hospice care at any time | Original Medicare only (stated in the sentence) | "If you were in Original Medicare when you decided to stop hospice care" (booklet p.9, "Stopping hospice care") | same |
| C4 | A parent in a Medicare Advantage Plan when hospice started can stay in it while paying premiums, and can continue to get plan coverage after stopping | MA plan member when hospice started | "If you were in a Medicare Advantage Plan when you started hospice ... If you've been paying your plan's premiums, you can continue to get Medicare coverage from your plan after you stop hospice care." (booklet p.9) | same (the premium condition carries in the same sentence) |
| C5 | Hospice asks for a form with the end date; only the patient can choose to stop; don't sign or date until the actual stop date | Patient | Patient (booklet p.9, "Stopping hospice care") | same |
| C6 | At the start of each period after the first, the hospice medical director or another hospice doctor must recertify | Medicare hospice | Booklet p.8 "Important:" under "How long you can get hospice care" | same |
| C7 | Medicare only covers hospice if the provider is Medicare approved; check before switching | Medicare hospice | "Medicare only covers your hospice care if the hospice provider is Medicare approved." (booklet p.4, "Finding a hospice provider") | same |
| C8 | BFCC-QIO is Livanta or Acentra depending on the state; check the notice | Federal, by state | "administered for Medicare by Livanta or Acentra depending on what state you live in" (booklet p.11) | same |
| C9 | 1-800-MEDICARE (1-800-633-4227); TTY 1-877-486-2048 | Federal | Booklet p.7 and p.11 | same; numbers match |
| C10 | Booklet dated March 2026 | n/a | Footer "CMS Product No. 02154 • March 2026" | same; current as of today |
| C11 | "Every figure on this page was read from the source listed above on 27 December 2026." | n/a | All figures (90/60-day periods, once per period, phone numbers) match the sources today | holds |
| C12 | Links: /guides/medicare-hospice-benefit-explained/, /guides/levels-of-senior-care-explained/, /guides/assisted-living-cost-illinois/, /guides/does-medicare-pay-for-senior-care/, /guides/illinois-supportive-living-program/, /#assessment, plus both external sources | n/a | All five guides exist on origin/main under _dist/guides/; id="assessment" exists in main's _dist/index.html; both external URLs fetched successfully today | holds |

The page has no "could not find" sentences.

## Required corrections

1. Short answer, first sentence. Replace "Your parent can stop at any time, switch once each benefit period, and challenge a discharge." with "Your parent can stop at any time, switch once each benefit period, and ask for a fast review if the hospice says they no longer qualify because their condition has improved."
   Source sentence (booklet p.11, "Your Medicare rights"): "If your hospice provider or doctor believes you're no longer eligible for hospice care because your condition has improved, but you don't agree, you have the right to ask for a review of your case. Your hospice provider should give you a notice that explains your right to an expedited (fast) review by a BFCC-QIO."
   Neither source describes a review for discharges on other grounds, so the guide must not promise one.

## Recommended additions (not defects; apply like a correction, verify in a later session)

1. Medicare Advantage timing, for a parent in an MA plan who leaves hospice. Medicare.gov, Hospice care, drawer "What if I'm in a Medicare Advantage Plan or other Medicare health plan?": "If you decide to leave hospice care, your plan will start again the first day of the following month." Scope: Medicare Advantage or other Medicare health plan members. Suggested sentence for the "In a Medicare Advantage Plan" line: "Medicare.gov says that if a plan member leaves hospice care, the plan starts again the first day of the following month."
2. A parent discharged because their prognosis improved can come back. Medicare.gov, Hospice care, drawer "Can I stop hospice care?": "If your doctor determines your life expectancy is no longer 6 months or less, the hospice may discharge you until your doctor certifies again that you're terminally ill (with a life expectancy of 6 months or less)." Scope: anyone in Medicare hospice. Add it under "When the hospice says your parent no longer qualifies".

Quotations checked: 5. Claims scope-checked: 17. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections. One scope defect: the short answer's "challenge a discharge" is broader than the source's review right, which covers only a finding that the condition has improved.
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections applied: drafts 30096b5, 2026-12-27, cse_014eaiScboASAMpJ8PTKB1Qe (the correction; additions 1 and 2).

## Reader check 2026-12-27

Checked drafts 30096b5 in a fresh clone (/tmp/reader-medicare-hospice-stop-switch-discharge-2). quotecheck.py: 7 quotations, 7 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 cited pages, 0 unreadable. The commit adds and changes no links.

- Short answer, first sentence: "Your parent can stop at any time, switch once each benefit period, and ask for a fast review if the hospice says they no longer qualify because their condition has improved." Source: booklet p.11, "Your Medicare rights": "If your hospice provider or doctor believes you're no longer eligible for hospice care because your condition has improved, but you don't agree, you have the right to ask for a review of your case. Your hospice provider should give you a notice that explains your right to an expedited (fast) review by a BFCC-QIO." Same scope.
- "In a Medicare Advantage Plan" bullet, added sentence: "Medicare.gov adds: “If you decide to leave hospice care, your plan will start again the first day of the following month.”" Source: Medicare.gov, Hospice care, drawer "What if I'm in a Medicare Advantage Plan or other Medicare health plan?", same words (FOUND). Same scope: the sentence sits in the bullet for Medicare Advantage Plan members.
- "When the hospice says your parent no longer qualifies", added sentence: "The Medicare.gov’s hospice page also says: “If your doctor determines your life expectancy is no longer 6 months or less, the hospice may discharge you until your doctor certifies again that you’re terminally ill (with a life expectancy of 6 months or less).”" Source: Medicare.gov, Hospice care, drawer "Can I stop hospice care?", same words (FOUND). Same scope: anyone in Medicare hospice. Still wrong: the words outside the quotation marks have a grammar error. "The Medicare.gov’s hospice page" should read "Medicare.gov’s hospice page" (drop "The"), in both build-guides.py and the built page.

Reopened: the added discharge sentence says "The Medicare.gov’s hospice page also says:". Change it to "Medicare.gov’s hospice page also says:". Quotations and scope are correct.
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections applied: drafts 270eca9, 2026-12-27, cse_014eaiScboASAMpJ8PTKB1Qe (the reopened article).

## Reader check 2026-12-27

Checked drafts 270eca9 in a fresh clone (/tmp/reader-medicare-hospice-stop-switch-discharge-3). quotecheck.py: 7 quotations, 7 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 cited pages, 0 unreadable. The commit changes one sentence, identically in build-guides.py and the built page, and adds or changes no links, figures or dates; "The Medicare.gov" no longer appears in either file.

- "When the hospice says your parent no longer qualifies", changed sentence: "Medicare.gov’s hospice page also says: “If your doctor determines your life expectancy is no longer 6 months or less, the hospice may discharge you until your doctor certifies again that you’re terminally ill (with a life expectancy of 6 months or less).”" Source: Medicare.gov, Hospice care (https://www.medicare.gov/coverage/hospice-care), drawer "Can I stop hospice care?": "If your doctor determines your life expectancy is no longer 6 months or less, the hospice may discharge you until your doctor certifies again that you're terminally ill (with a life expectancy of 6 months or less)." (FOUND, same words). Same scope: anyone in Medicare hospice, and the guide presents it that way; the stray article is gone.

Corrections verified
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections verified: 2026-12-27, agent in cse_014eaiScboASAMpJ8PTKB1Qe (30096b5 correction and additions; 270eca9 the reopened article)
