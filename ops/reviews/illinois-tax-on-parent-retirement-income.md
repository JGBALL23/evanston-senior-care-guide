# Reader review: illinois-tax-on-parent-retirement-income

Branch drafts, commit 93e56dd. Read 2026-12-25 in /tmp/reader-illinois-tax-on-parent-retirement-income (no file changed).
Checker: `quotecheck.py` gave 8 quotations, 8 FOUND, 0 NEAR MATCH, 0 NOT FOUND. It read all 4 cited pages, so none was unreadable. I also fetched all four pages myself (HTTP 200 today) and read them in full for scope.

Sources:
- IDOR, "Social Security benefits and certain retirement plans" (tax.illinois.gov/individuals/pension.html)
- IDOR Publication 120, Retirement Income, "(Pub-120 - December 2025)" (tax.illinois.gov/research/publications/pubs/retirement-income.html)
- IRS Topic no. 423 (irs.gov/taxtopics/tc423)
- IRS Publication 915 (2026) (irs.gov/publications/p915)

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "You may subtract the amount of federally taxed Social Security and retirement income included in your adjusted gross income on Form IL-1040, Line 1, that you received from" | Illinois IL-1040 filer (the parent), current return | IDOR pension page, "Social Security benefits and certain retirement plans": IL-1040 filer, current-year federal line references | same |
| Q2 | "(not the gross amount)", meaning only the federally taxed portion | IL-1040 filer | Pub 120, "What retirement income may I subtract on Form IL-1040, Line 5…" | same |
| Q3 | "You may include early distributions from qualified plans and IRAs." | IL-1040 filer, any age | Pub 120, same heading: no age limit | same |
| Q4 | "If you do not know whether your employee benefit plan is qualified, check with your employer." | parent with an employer plan | Pub 120, same heading, note on qualified plans (IRC 402–408) | same |
| Q5 | Body: you may not subtract "income that is not from a qualified employee benefit plan", which includes third-party sick pay and non-government deferred compensation and disability plans | IL-1040 filer | Pub 120, "What federally taxed income may I not subtract?" (the same examples follow) | same. The body keeps the source's examples. |
| Q6 | "Special 10-Year Averaging Method" on U.S. Form 4972 | IL-1040 filer who made that election | Pub 120, same heading | same |
| Q7 | "Your benefits won't be taxable unless the sum of your modified adjusted gross income (MAGI) plus one half of your benefits received in the tax year is more than the base amount for your filing status." | federal, the Social Security recipient | IRS TC 423, "Nontaxable benefits": federal, any filer | same |
| Q8 | "Generally, up to 50% of your benefits will be taxable." | federal, 2026 | P915 (2026), "How Much Is Taxable?" / "Maximum taxable part" | same |
| R1 | Answer box: "Income that is not from a qualified employee benefit plan cannot be subtracted." | Given as a blanket rule, right after a list that includes IRAs, Social Security and government plans (none of which is an employee benefit plan) | Pub 120, "What federally taxed income may I not subtract?": the rule is defined by its examples (third-party sick pay; deferred compensation and disability plans that are not government plans) | **SCOPE DEFECT**. See correction 1. |
| R2 | List of subtractable sources (qualified plan/401(k), railroad retirement, IRA incl. Roth rollover/SEP, Social Security, government retirement and disability incl. military, 457 plans) | IL-1040 filer | Pub 120 first heading, line for line; pension page agrees | same |
| R3 | Subtraction is on IL-1040 Line 5, and the starting point is AGI on Line 1 | current IL-1040 | Pub 120 heading and pension page; Pub 120: "For prior year returns, see the IL-1040 Instructions for that year" | same. The guide says these are "the ones these pages give for the current return". |
| R4 | "None of the Department's pages read for this guide sets an age for the subtraction." | IDOR pages cited | Neither IDOR page mentions an age. Pub 120 allows early distributions. | holds today |
| R5 | Attach pages 1 and 2 of the federal return to support the Line 5 subtraction for qualified plans, 401(k), railroad retirement, "among others" | parent filing IL-1040 | Pub 120, "What must I attach…": same list plus IRA, Roth conversion, SEP, Social Security, government plans | same (see Recommended additions for the 1099-R/SSA-1099 note) |
| R6 | IRS: if Social Security was the parent's only income, the benefits may not be taxable | federal | TC 423 intro: "If the only income you received during the tax year was your Social Security … benefits may not be taxable" | same |
| R7 | Base amount $25,000 single, $32,000 married filing jointly | federal, 2026 | P915 (2026), "Base amount": $25,000 single/HOH/QSS (and MFS living apart all of 2026), $32,000 MFJ, $0 MFS living with spouse during 2026 | same for the two filing statuses named. The $0 case is under Recommended additions. |
| R8 | Up to 85% taxable when one-half of benefits plus all other income is more than $34,000 ($44,000 MFJ) | federal, 2026 | P915 (2026), "Maximum taxable part": that case, plus MFS living with spouse during 2026 | same for the case stated |
| R9 | "Whatever share is federally taxed is the share Illinois then lets your parent subtract." | Social Security, IL-1040 filer | Pub 120: Social Security benefits on Line 6b, federally taxed portion | same |
| R10 | Publication 120 dated December 2025; Publication 915 is the 2026 edition | | Pub 120 page: "(Pub-120 - December 2025)". P915 page: "Publication 915 (2026)" | holds today |
| R11 | Not tax advice; IDOR and IRS answer for the parent's own return | | | appropriate |
| L | Links: /, /#assessment, /#paying-nav, /guides/, /guides/assisted-living-tax-deduction-parent/, /guides/assisted-living-cost-illinois/, /guides/does-medicare-pay-for-senior-care/, /guides/illinois-supportive-living-program/, /privacy.html; 4 external source URLs | | All internal targets exist on origin/main (_dist), including the #assessment and #paying-nav anchors in _dist/index.html. All 4 external URLs return 200. | ok |

## Required corrections

1. **Answer box (R1), SCOPE DEFECT.** Replace "Income that is not from a qualified employee benefit plan cannot be subtracted." with:
   "Publication 120 says income that is not from a qualified employee benefit plan cannot be subtracted, such as third-party sick pay and payments from deferred compensation and disability plans that are not government plans."
   Source (Pub 120, under "What federally taxed income may I not subtract?"): "You may not subtract income that is not from a qualified employee benefit plan. This includes income received as third-party sick pay, or from deferred compensation and disability plans that are not government plans."
   Why: as written, the answer box makes the rule sound general, right after it names IRAs, Social Security and government plans as subtractable, even though none of those is an employee benefit plan. The source limits the rule by its examples, and the body already keeps them.

## Recommended additions (not defects; apply as Improve, to be verified by a later session)

1. **Spouse's income counts on a joint return.** The guide addresses a married parent ("$32,000 for a married couple filing jointly"), but its "only income" sentence does not say that a spouse's income counts. TC 423, "Determining who is taxed" (federal, married filing jointly): "On a joint return, you must add your spouse's income to yours when figuring if any of your benefits are taxable, even if your spouse didn't receive any benefits."
2. **Married filing separately while living together: base amount is $0.** This matters for a parent whose spouse files separately. P915 (2026), "Base amount" (federal, 2026): "$0 if you are married filing separately and lived with your spouse at any time during 2026". Under "Maximum taxable part", up to 85% can be taxable if "You are married filing separately and lived with your spouse at any time during 2026."
3. **What to attach when the federal lines are unclear.** Pub 120, "What must I attach…" (IL-1040 filer): "If your U.S. 1040 or 1040-SR Lines 4b, 5b, and 6b do not clearly identify the Social Security benefits and retirement income you are reporting on Line 5, you must attach a copy of Form 1099-R or Form SSA-1099, Social Security Benefit Statement, as applicable."
4. **Inherited retirement payments through an estate or trust.** IDOR pension page, NOTE (IL-1040 filer who is a beneficiary): "Your beneficiary share of payments from certain retirement plans and retirement payments to retired partners reported on Schedule K-1-T should not be included on Line 5. For more information, see the Schedule M instructions."

Quotations checked: 8. Claims scope-checked: 19. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections. One scope defect is open: the answer-box sentence on income that is not from a qualified employee benefit plan needs the source's examples. All 8 quotations are word-exact, every figure and date holds today, and every link resolves.
Reader: agent in cse_014eaiSdindUWXQ3LzjxsLSA
Corrections applied: drafts c11e189, 2026-12-25, cse_014eaiSdindUWXQ3LzjxsLSA (correction 1; additions 1-4)

## Reader check 2026-12-25

Commit c11e189 on drafts, read in /tmp/reader-illinois-tax-on-parent-retirement-income-v (no file changed). quotecheck.py: 8 quotations, 8 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 4 cited pages, 0 unreadable. I fetched all 4 pages myself (HTTP 200 today); Pub 120 still reads "(Pub-120 - December 2025)", P915 still "Publication 915 (2026)". The commit changes no link; build-guides.py and the built index.html carry the same text.

1. Answer box: "Publication 120 says income that is not from a qualified employee benefit plan cannot be subtracted, such as third-party sick pay and payments from deferred compensation and disability plans that are not government plans." Source, Pub 120, "What federally taxed income may I not subtract?": "You may not subtract income that is not from a qualified employee benefit plan. This includes income received as third-party sick pay, or from deferred compensation and disability plans that are not government plans." Same scope (IL-1040 filer, rule bounded by the source's examples and attributed to Pub 120). Correction 1 resolved.
2. "If federal Lines 4b, 5b and 6b do not clearly identify the Social Security benefits and retirement income reported on Line 5, it says a copy of Form 1099-R or Form SSA-1099 must be attached as well." Source, Pub 120, "What must I attach to my Form IL-1040 when I subtract retirement income on Line 5?": "If your U.S. 1040 or 1040-SR Lines 4b, 5b, and 6b do not clearly identify the Social Security benefits and retirement income you are reporting on Line 5, you must attach a copy of Form 1099-R or Form SSA-1099, Social Security Benefit Statement, as applicable." Same scope (IL-1040 filer, the condition kept in the sentence).
3. "A parent who receives a beneficiary share of payments from certain retirement plans through an estate or trust, reported on Schedule K-1-T, does not include it on Line 5; the Department's page points to the Schedule M instructions for that case." Source, IDOR pension page, NOTE under "Social Security benefits and certain retirement plans": "Your beneficiary share of payments from certain retirement plans and retirement payments to retired partners reported on Schedule K-1-T should not be included on Line 5. For more information, see the Schedule M instructions." Same scope (IL-1040 filer who is a K-1-T beneficiary). "Through an estate or trust" agrees with Pub 120, which ties Schedule K-1-T to a share of income from a "trust, or estate"; the omitted retired-partner case is not one the guide addresses.
4. "The IRS says that if Social Security was a parent's only income, the benefits may not be taxable, and that on a joint return a spouse's income is added even if the spouse received no benefits." Source, IRS TC 423, "Determining who is taxed": "On a joint return, you must add your spouse's income to yours when figuring if any of your benefits are taxable, even if your spouse didn't receive any benefits." (P915 (2026) says the same.) Same scope (federal, joint return named in the sentence).
5. "Publication 915 (2026) gives the base amount as $25,000 for a single filer and $32,000 for a married couple filing jointly ($0 for a parent who is married filing separately and lived with the spouse at any time during 2026)". Source, P915 (2026), "Base amount": "$32,000 if you are married filing jointly; or $0 if you are married filing separately and lived with your spouse at any time during 2026." Same scope (federal, 2026, filing status in the sentence).
6. "It says up to 85% can be taxable when one-half of the benefits plus all other income is more than $34,000 ($44,000 for a married couple filing jointly), or when the parent is married filing separately and lived with the spouse at any time during 2026." Source, P915 (2026), "Maximum taxable part": "The total of one-half of your benefits and all your other income is more than $34,000 ($44,000 if you are married filing jointly). You are married filing separately and lived with your spouse at any time during 2026." Same scope (federal, 2026).

Corrections verified
Reader: agent in cse_014eaiSdindUWXQ3LzjxsLSA
