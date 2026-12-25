# Review: illinois-medicaid-denied-appeal

Reviewed at commit 243f655 on branch claude/medicaid-denied-appeal-20261225, read on 25 December 2026 in /tmp/reader-illinois-medicaid-denied-appeal.

I ran quotecheck: 14 quotations, 14 FOUND, 0 NEAR MATCH, 0 NOT FOUND. The 2 cited pages could be read. The one short term it lists as not found, "spend-down", is a scare-quoted term in a related-guide blurb and is not a quotation from a source.

I also fetched both cited pages myself on 25 December 2026 and compared every claim that is not a quotation against them:
- IDHS 377 (R-09-22): https://www.dhs.state.il.us/page.aspx?item=32119
- HFS "After Applying for Medicaid": https://hfs.illinois.gov/medicalclients/medicaidguide/afterapplying.html

Links checked against main:
- /guides/illinois-medicaid-pending-nursing-home/, /guides/illinois-medicaid-long-term-care/, /guides/illinois-medicaid-redetermination-renewal/, /sourcing/ and /guides/ all exist on origin/main.
- /#assessment exists on main (id="assessment" is in _dist/index.html).
- Both external sources answered with their full content.
- The guide's audience is an adult child whose parent (usually needing long-term care) was denied Illinois Medicaid. Both sources are Illinois state pages, and nothing on the page is limited by year except the review date.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | Short answer: for "a decision about cash assistance or Medicaid, "you must appeal within 60 days"", from the Date of Notice | Any Medicaid denial of the parent, with no limit on who decided | Decisions made by IDHS on a case that a person receives or has applied for ("What decisions made by IDHS can I appeal?") | SCOPE DEFECT (payer/decider). See correction 1 |
| Q2 | "You have 60 days from the date of the denial letter to send in the missing information." | Denial because information the State asked for was not sent | Same ("If you are denied because you did not send in information the State requested:") | same |
| Q3 | "If you are denied Medicaid, you will get a letter in the mail telling you why." | A Medicaid applicant who was denied | Same ("What if Your Application is Denied?") | same |
| Q4 | "If you are denied because you did not send in information ... re-opened and processed." | Missing-information denial | Same (same heading) | same |
| Q5 | "If you miss this 60-day window, you will have to reapply." | Missing-information denial only (under "Information was missing") | Same: limited to the missing-information case | same |
| Q6 | "If you are appealing a decision, you must do so within 60 days ... where to file an appeal." | Any other denial reason | Medicaid decision on an application ("You have the right to appeal the Medicaid decision", under "What if Your Application is Denied?") | same |
| Q7 | "you must appeal within a certain time from the Date of Notice. The Date of Notice is printed on the top of all IDHS notices." | IDHS decisions on the case. The sentence before it names IDHS | Same ("What decisions made by IDHS can I appeal?") | same |
| Q8 | "If you are appealing a decision about cash assistance or Medicaid, you must appeal within 60 days." | IDHS Medicaid decisions (follows "any decision IDHS makes about your case") | Same | same |
| Q9 | "If you are appealing a delay or failure to make a decision, there is no time limit." | IDHS delay or failure to decide | Same | same |
| Q10 | The brochure says "you or your Approved Representative can" appeal in these ways | The guide speaks to the adult child as "you", so it reads as though the child can appeal | "You" is the person whose case it is, and filing is open only to them or their Approved Representative. At the hearing a representative must be authorized in writing ("How do I ask for an appeal?"; "Who will be at my hearing?") | SCOPE DEFECT (person). See correction 2 |
| Q11 | "You will continue to receive your benefits if you request a hearing on or before ..." | Coverage being cut back or stopped (under its own heading) | People already receiving benefits ("If I appeal a decision that cut back or stopped my benefits, will I continue to receive them?") | same |
| Q12 | "This meeting is not a hearing." | IDHS appeal | Same ("What will happen after I appeal?") | same |
| Q13 | "No matter what is said at this meeting, unless you sign a Request to Withdraw Appeal, ..." | IDHS appeal | Same | same |
| Q14 | Bring "all records or receipts or papers that might help you prove IDHS is wrong" | IDHS hearing | Same ("What should I bring to the hearing?") | same |
| C1 | "The application is then re-opened." | Missing-information denial | Source says "re-opened and processed". Same case | same |
| C2 | You can appeal any IDHS decision about your case, including when an application is turned down | IDHS cases | "If you receive or have applied to receive benefits from IDHS..." | same |
| C3 | Online through ABE after linking an account, or through Manage My Case | Appellant or AR | Same ("How do I ask for an appeal?") | same. Wording matches the source |
| C4 | Email DHS.BAH@Illinois.gov, fax 312-793-3387, mail to Bureau of Hearings, 69 W. Washington, 4th Floor, Chicago 60602 | Same | Same | same. Figures match the source |
| C5 | Call 1-800-435-0774 (voice) or 1-877-734-7429 (TTY), Monday to Friday, 8:30 am to 4:45 pm | Same | Same | same. Figures match the source |
| C6 | Local office staff help fill out the form | Same | "If you need help filling it out, your local office staff will help you." | same |
| C7 | Written notice at least 10 days before benefits are cut back or stopped | Current recipients | Same ("How will I know if my benefits have been stopped or cut back?") | same |
| C8 | The repayment warning names cash and SNAP, not medical assistance | Current recipients | "...cut back or stop your cash and/or SNAP benefits was correct, you will owe IDHS the difference..." | same. Accurate |
| C9 | Local office reviews the appeal and sets up an informal meeting, often by telephone | IDHS appeal | Same | same |
| C10 | Notice of hearing date plus a Statement of Facts | IDHS appeal | Same ("If you still do not agree with IDHS") | same |
| C11 | "you or your representative can examine and get copies of the papers in the IDHS case record" | Reads as the adult child | The person whose case it is, or their representative ("What should I bring to the hearing?") | SCOPE DEFECT (person). See correction 3 |
| C12 | "Two reasons have their own next step." | HFS denial reasons | HFS gives specific next steps for two reasons: missing information and "too much money" (Marketplace). The guide's two bullets are missing information plus a catch-all ("any other reason") | Inaccurate description of the source. See correction 4 |
| C13 | Meta description: "Illinois Medicaid denial: 60 days from the date of the notice to appeal" | Any Medicaid denial | IDHS decisions | Same defect as Q1. Fixed with correction 1 |
| C14 | "Every figure on this page was read from the source listed above on 25 December 2026." | Page | I re-read every figure on 25 December 2026 and all match | same |
| C15 | Related-guide blurbs (on this page, and the new blurb added to the pending-nursing-home page) | Site pages | The linked pages exist on main | same |

## Required corrections

1. **Scope: the Short answer and the meta description (payer and decision-maker).** The 60-day rule is stated for any "decision about cash assistance or Medicaid". In the source it covers decisions IDHS makes on a case. A reader whose parent's Medicaid health plan (HealthChoice Illinois managed care) refused a service will read this as their deadline and their route, and neither cited source covers that case.
   - Source, IDHS 377, under "What decisions made by IDHS can I appeal?": "If you receive or have applied to receive benefits from IDHS, you can appeal any decision IDHS makes about your case that you think is wrong." HFS's appeal sentence sits under "What if Your Application is Denied?".
   - Corrected Short answer, first sentences: Within 60 days, when the decision was made by the Illinois Department of Human Services on your parent's Medicaid application or case. IDHS says that for a decision about cash assistance or Medicaid, "you must appeal within 60 days", counted from the Date of Notice printed on the top of the notice. Neither source used here covers a Medicaid health plan refusing a service, which has its own process and is not covered by this guide.
   - Corrected meta description and Article description: Illinois Medicaid application denied by IDHS: 60 days from the date of the notice to appeal, the ways to ask for a hearing, and what to send if papers were missing.

2. **Scope: "How to ask for a hearing" (person).** The guide's "you" is the adult child, but the brochure's "you" is the person whose case it is. The adult child can file only as that person's Approved Representative.
   - Source, IDHS 377, under "How do I ask for an appeal?": "If you want to appeal, you or your Approved Representative can:". Under "Who will be at my hearing?": "a representative who you have authorized in writing to represent you".
   - Corrected sentence: The brochure says "you or your Approved Representative can" appeal in these ways, where "you" means your parent, whose case it is. A son or daughter files as the parent's representative, and at the hearing the brochure allows "a representative who you have authorized in writing to represent you".

3. **Scope: the case-record sentence in "What happens after you appeal" (person).**
   - Source, IDHS 377, under "What should I bring to the hearing?": "You or your representative will have the opportunity, before and during the hearing, to examine and obtain copies of all records and papers that are part of your IDHS case record, this includes the right to take notes."
   - Corrected sentence: ...and that your parent, or a representative your parent has authorized, can examine and get copies of the papers in the IDHS case record before and during the hearing.

4. **Accuracy: "First, read why it was denied".** "Two reasons have their own next step" does not describe the source or the two bullets under it. HFS gives its own next steps for two reasons: missing information and "too much money". The guide lists missing information and then a catch-all.
   - Source, HFS "After Applying", headings: "If you are denied because you did not send in information the State requested:" and "If you are denied because you make too much money:". After those: "You have the right to appeal the Medicaid decision".
   - Corrected sentence: HFS gives a separate next step when the denial was because information was missing. For any denial you think is wrong, you can appeal.

## Recommended additions (not defects; apply them as an Improve, to be verified by a later session)

1. **What it costs.** IDHS 377, under "How much will the hearing cost?": "Your hearing will not cost you any money." Applies to all IDHS hearings.
2. **A parent who cannot travel, for example someone in a nursing home.** IDHS 377, under "Where will my hearing be held?": "If you have a disability and are physically unable to come to your local office or need another accommodation so that you may participate in the hearing, immediately contact the Bureau of Hearings, 69 W. Washington, 4th Flr., Chicago IL 60602 or at DHS.BAH@illinois.gov, so that an accommodation can be arranged. BAH may arrange for you to participate in the hearing by telephone." Applies to all IDHS hearings.
3. **Missing the hearing.** Two sentences from IDHS 377. Under "If you still do not agree with IDHS": "If you still do not agree with IDHS and you want to continue with your appeal, you must appear for your hearing." Under "What if I need to postpone or reschedule my hearing?": "If you do not come to your hearing and do not ask for a postponement, IDHS will consider the appeal ended. IDHS will send you a written notice of this decision, but may reschedule the appeal if, within 10 days of the notice, you provide us with good cause, in writing, why you couldn't come."
4. **How long the decision takes.** IDHS 377, under "What happens after my hearing?": "In cash and medical assistance appeals, the decision must be made within 90 days." The brochure also says the family receives "a letter notifying you of your right to have a judge review the decision".
5. **Missing the 60-day appeal deadline.** The HFS "you will have to reapply" sentence covers missing-information denials only. Neither source says what happens after the 60 days when the denial was for another reason. The guide should say so plainly, or cite an official source that does.
6. **Whom to call with questions.** HFS "After Applying", under "Checking Your Application Status": "check on the status of your application by calling the Department of Human Services (DHS) helpline at 1-800-843-6154." IDHS 377, under "For more information", gives the same number for the automated helpline, available 24 hours a day.

Quotations checked: 14. Claims scope-checked: 29. Scope defects: 3. Corrections required: 4.
Verdict: publish-ready after corrections
Reader: agent in cse_014eaiSakfuHKZFisxb8Zw6S
Corrections applied: bf6e23a, 2026-12-25, cse_014eaiSakfuHKZFisxb8Zw6S (corrections 1 to 4; description shortened to fit 160 characters; recommended additions not applied)

## Reader check 2026-12-25

Checked commit bf6e23a on branch claude/medicaid-denied-appeal-20261225, cloned fresh into /tmp/reader-illinois-medicaid-denied-appeal. quotecheck: 15 quotations, 15 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 cited pages, 0 unreadable (the one short term not found, "spend-down", is a scare-quoted term in a related-guide blurb, not a quotation). I fetched both pages myself on 25 December 2026 (IDHS 377 R-09-22, https://www.dhs.state.il.us/page.aspx?item=32119; HFS "After Applying for Medicaid", https://hfs.illinois.gov/medicalclients/medicaidguide/afterapplying.html). No changed sentence adds or changes a link. build-guides.py and _dist carry the same text.

- Meta, og and Article description: "Illinois Medicaid application denied by IDHS: 60 days from the date of the notice to appeal, how to ask for a hearing, and what to send if papers were missing." Source: IDHS 377, "What decisions made by IDHS can I appeal?": "If you receive or have applied to receive benefits from IDHS, you can appeal any decision IDHS makes about your case ... If you are appealing a decision about cash assistance or Medicaid, you must appeal within 60 days." HFS, "If you are denied because you did not send in information the State requested:" (an application). Same scope.
- Short answer, lead: "Within 60 days, when the decision was made by the Illinois Department of Human Services on your parent's Medicaid application or case." Source: IDHS 377, "What decisions made by IDHS can I appeal?" (as above). Same scope: decider (IDHS), person (the parent's case), place (Illinois).
- Short answer: "IDHS says that for a decision about cash assistance or Medicaid, "you must appeal within 60 days", counted from the Date of Notice printed on the top of the notice." Source: same heading, "you must appeal within a certain time from the Date of Notice. The Date of Notice is printed on the top of all IDHS notices." Same scope; quotation FOUND.
- Short answer: "Neither source used here covers a Medicaid health plan refusing a service, which has its own process and is not covered by this guide." I read both pages in full: neither mentions managed care, a health plan or HealthChoice Illinois; IDHS 377 covers only "the Illinois Department of Human Services' appeal and hearing process" (opening, "Your Right to Appeal and Receive a Fair Hearing"), and HFS's appeal text sits under "What if Your Application is Denied?". The "could not find" sentence is true today. Same scope.
- "First, read why it was denied": "HFS gives a separate next step when the denial was because information was missing. For any denial you think is wrong, you can appeal." Source: HFS, "If you are denied because you did not send in information the State requested:" and "You have the right to appeal the Medicaid decision"; IDHS 377: "you can appeal any decision IDHS makes about your case that you think is wrong." Same scope. True as written; HFS also gives a step for "If you are denied because you make too much money:" (Marketplace subsidy), which the sentence does not claim to exclude and which rarely fits a parent on Medicare; left as optional, not a defect.
- "How to ask for a hearing": "The brochure says "you or your Approved Representative can" appeal in these ways, where "you" means your parent, whose case it is. A son or daughter files as the parent's representative, and at the hearing the brochure allows "a representative who you have authorized in writing to represent you":" Source: IDHS 377, "How do I ask for an appeal?": "If you want to appeal, you or your Approved Representative can:"; "Who will be at my hearing?": "the only people who will be at the hearing are you and/or a representative who you have authorized in writing to represent you". Same scope: the child acts only in the representative role, and the written-authorization limit is in the same sentence. (Optional precision for a later Improve: "files as the parent's Approved Representative", the brochure's own term.)
- "What happens after you appeal": "...and that your parent, or a representative your parent has authorized, can examine and get copies of the papers in the IDHS case record before and during the hearing." Source: IDHS 377, "What should I bring to the hearing?": "You or your representative will have the opportunity, before and during the hearing, to examine and obtain copies of all records and papers that are part of your IDHS case record". Same scope.

The recommended additions 1 to 6 above were not applied in bf6e23a and remain open for an Improve; they are not defects.

Corrections verified
Reader: agent in cse_014eaiSakfuHKZFisxb8Zw6S
