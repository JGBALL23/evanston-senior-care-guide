# Build order 3: rule-question pages (read-only research, 27 Dec 2026)

Method. I read build order 1 (ops/research/build-order-2026-12-24.md, its 40 rows and the merged Q and M rows it takes from ops/research/illinois-search-clusters-2026-12-24.md), demand study 2 (ops/research/demand-study-2-2026-12-25.md) and the Search Console read of 24 Dec (ops/research/gsc-2026-12-24-chrome.md). I cloned main (161 guides in the GUIDES list of build-guides.py) and read every slug, h1 and h2 of the built pages under _dist/guides/, then searched the page text for each candidate's key terms (for example "arbitrat", "observation", "Senior Freeze", "personal needs allowance", "483.10", "Jimmo", "SNF ABN", "every 60 days") before keeping it. I read the drafts branch's DEMAND.md (Open and Done), the 563 claude/* branch names and the 32 open pull requests. None of the rows below is the subject of an open pull request. One row (5) is DEMAND.md's second Open item, which has no page yet. On 27 Dec 2026 I ran 46 searches with the session's web search tool. The tool returns result titles, addresses and a summary. It does not show a "people also ask" box or related searches, so lens A evidence is the searched query, what the results page held, and the follow-up questions its results raised. Every search below was run on 27 Dec 2026. Lens A starts from pages that stood at position 10 or better in the 24 Dec read; that position is given beside the page. Every official source below was opened on 27 Dec 2026. Illinois statutes and rules came from ftp.ilga.gov (curl with the Sectigo intermediate, per ilga-reading-route-2026-12-01.md), federal rules from the eCFR's versioner API (text as of 1 Dec 2026), and the rest through the fetch tool or curl. ssa.gov's public pages refused automated reading (403), so the Social Security rows rest on SSA's own manual (secure.ssa.gov POMS) and usa.gov. No person was contacted and nothing was posted. No row names or ranks a community.

Key: A45 = Nursing Home Care Act, 210 ILCS 45. 42 CFR 483 = the federal nursing home requirements. "Nearest page" is a live slug on main.

## Rows (nearest to a decision first, then by evidence)

1. **"Mom has been in the hospital three nights but they say she's 'under observation'. Will Medicare pay for rehab in a nursing home?"**
   - Lens B. It grows from the section "A different problem: inpatient changed to observation" on medicare-fast-appeal-hospital-rehab-discharge, from the MOON sentence on hospital-discharge-not-safe-to-go-home and from the 3-day condition on does-medicare-pay-for-nursing-home-care. Search "medicare observation status three day rule skilled nursing facility": the results were a CMS billing fact sheet, Medicare.gov, advocacy fact sheets, Nolo and news explainers. No Illinois page was among them.
   - Sources: https://www.medicare.gov/coverage/skilled-nursing-facility-care says the 3 days are counted from the inpatient admission day, not counting the day of discharge, and that "time you spend at the hospital under observation or in the emergency room before you're admitted doesn't count". https://www.medicare.gov/what-medicare-covers/what-part-a-covers/inpatient-or-outpatient-hospital-status says the hospital must give the MOON notice after more than 24 hours of observation.
   - Why the nearest page does not answer it: the fast-appeal section covers the appeal when inpatient status is changed. It does not cover a family counting days while the parent is still in the hospital.
   - What the page would hold that the sections do not: how to count the days, with Medicare.gov's worked examples; the MOON notice; asking whether there is an inpatient order; the plans and ACOs that Medicare.gov says may waive the 3 days; and a link to the existing appeal section.
   - Stage: leaving/discharge.

2. **"The nursing home wants us to sign a 'Skilled Nursing Facility Advance Beneficiary Notice'. What is it, and do we have to pay?"**
   - Lens B. It grows from "Two settings, two notices" on medicare-fast-appeal-hospital-rehab-discharge. That section covers the end-of-coverage notice, not the SNF liability notice. The live hits for "Advance Beneficiary Notice" are the general ABN on the home health, falls, dialysis and transport pages.
   - Source: https://www.cms.gov/medicare/forms-notices/beneficiary-notices-initiative/ffs-snf-abn says the SNF ABN (CMS-10055) is given before the service, to "transfer potential financial liability" for Part A care Medicare may deny as not reasonable and necessary, or for custodial care.
   - Why the nearest page does not answer it: no page explains CMS-10055.
   - Stage: leaving/discharge.

3. **"The hospital says Dad should go to a 'long-term acute care hospital', not a nursing home. What is that, and what does Medicare pay?"**
   - Lens B. It grows from the one sentence on hospital-discharge-not-safe-to-go-home that names long-term care hospitals among the providers on the discharge list. Search "does medicare pay for long-term care hospital LTCH after ICU": the results were federal advisory commission reports, an industry case study and research articles. No family-facing Illinois page.
   - Source: https://www.medicare.gov/coverage/long-term-care-hospitals says "Medicare Part A ... covers care in a long-term hospital". It gives 2026 costs per benefit period ($1,736 deductible; $434 a day for days 61 to 90; $868 a day on lifetime reserve days) and says no second deductible is due when the patient comes straight from an acute hospital in the same benefit period.
   - Why the nearest page does not answer it: rehab-hospital-or-nursing-home-rehab-medicare compares two settings and does not cover this third one.
   - Stage: leaving/discharge.

4. **"Mom is going straight from the hospital to a nursing home for a few weeks of rehab. Does she still need the screening?"**
   - Lens A, sibling of illinois-nursing-home-preadmission-screening (9.9 in the 24 Dec read; 2 clicks that week). Search "illinois nursing home preadmission screening": every result was an HFS provider notice or a rule (89 Ill. Adm. Code 140.642; A45 2-201.5). The summary raised exemptions as the next question and found no plain-language answer.
   - Source: 42 CFR 483.106(b)(2) (eCFR) defines an "exempted hospital discharge": admitted straight from acute inpatient care, for the same condition, with the physician certifying before admission that less than 30 days of nursing facility care is likely. If the stay runs past 30 days, a review is due within 40 calendar days of admission.
   - Why the nearest page does not answer it: the live page covers who screens and the timing, not this exemption. HYPOTHESIS: HFS's notice says the Level I screen applies to "all applicants". The page must set out exactly what the federal exemption removes (the preadmission screen) and what Illinois still asks for. It must not say the screening is skipped.
   - Stage: leaving/discharge.

5. **"The nursing home says Mom has 'plateaued' and Medicare rehab is ending. Is 'not improving' a reason to stop?"**
   - Lens B. It grows from "Coverage can end early — but not just because someone stopped improving" on does-medicare-pay-for-nursing-home-care. Search "medicare skilled nursing rehab stopped not improving Jimmo maintenance therapy": the results were CMS's FAQ, a state agency fact sheet, advocacy groups' templates and a caregiver forum. No Illinois page.
   - Source: https://www.cms.gov/center/special-topic/jimmo-settlement/faqs says coverage "does not turn on the presence or absence of a beneficiary's potential for improvement". It also says the settlement applies to the skilled nursing facility, home health and outpatient therapy benefits, and not in the same way to inpatient rehabilitation facilities.
   - Why the nearest page does not answer it: the section covers the nursing home case only. A page of its own would add home health and outpatient therapy (where the same rule applies), the IRF difference, and the request for the reason in writing before the existing appeal route.
   - Stage: leaving/discharge.

6. **"The nursing home admission papers include an arbitration agreement. Do we have to sign it to get Mom in?"**
   - Lens B. It grows from one sentence on illinois-nursing-home-responsible-party, which quotes Medicare's booklet. Search "nursing home arbitration agreement condition of admission rule 30 days rescind": the results were court cases from other states, the 2019 Federal Register rule, consumer and advocacy pages and law firm posts. No Illinois official page.
   - Sources: 42 CFR 483.70(m) (eCFR) says the facility "must not require" a binding arbitration agreement as a condition of admission or of continued care. It must explain the agreement, provide a neutral arbitrator and a convenient venue, and give the right "to rescind the agreement within 30 calendar days of signing it". 210 ILCS 45/3-606 and 3-607 (ftp.ilga.gov) make "null and void" a resident's waiver of the right to sue under the Act's Sections 3-601 to 3-607, and any waiver of a jury trial made before an action begins.
   - What the page would add to that sentence: the four federal conditions, the 30-day rescission, the two Illinois sections, and a plain line that how far 3-606 and 3-607 reach against federal arbitration law is a question for a lawyer, not this guide.
   - Overlap: the assisted living version of this question is Q3 of illinois-search-clusters-2026-12-24.md (not yet built). This row is the nursing home rule.
   - Stage: moving in.

7. **"How many staff hours does an Illinois nursing home need per resident, and must a nurse be there at night?"**
   - Lens A, sibling of assisted-living-staffing-night-illinois (6.9; 1 click). Search "assisted living staff awake at night illinois requirements": the results were 77 Ill. Adm. Code 295.3000 copies and an industry summary, so the page's own question is answered. Follow-up search "illinois nursing home staffing requirements hours per resident day": the results were 210 ILCS 45/3-202.05, 77 Ill. Adm. Code 300.1230, an HFS report and a news story on the federal rule. No family page.
   - Sources: 210 ILCS 45/3-202.05(d)(5) (ftp.ilga.gov) sets, from 1 January 2014, "3.8 hours of nursing and personal care each day for a resident needing skilled care and 2.5 hours ... for a resident needing intermediate care". 42 CFR 483.35(b) (eCFR) requires a registered nurse "for at least 8 consecutive hours a day, 7 days a week", unless waived.
   - Why the nearest page does not answer it: no live page states either rule.
   - Stage: choosing.

8. **"How often does a doctor actually see Mom in a nursing home?"**
   - Lens A, sibling of assisted-living-doctors-illinois (9.8). Search "do assisted living facilities have doctors illinois": the results were legal aid, rule copies and directories. Follow-up search "how often does a doctor have to see a nursing home resident": the results were other states' rules, the VA's state-home rule and medical manuals. No Illinois page, and the CMS rule was not among them.
   - Source: 42 CFR 483.30(c) (eCFR): "at least once every 30 days for the first 90 days after admission, and at least once every 60 days thereafter". A visit is timely within 10 days of the due date, and some later visits may alternate with a physician assistant or nurse practitioner.
   - Why the nearest page does not answer it: the doctors page covers assisted living only. No page cites 483.30.
   - Stage: choosing.

9. **"What does an Illinois Veterans Home cost, and who can get in?"**
   - Lens B. Study 2 dropped this as covered by the "Illinois runs five State Veterans Homes" section of va-nursing-home-and-respite-care. That section has the homes, the infection notice and the Chicago home's beds, but no cost. Search "illinois veterans home admission requirements cost per month": the results were the department's pages and application, its rules and a directory. The summary gave a June 2025 figure of $1,720 that differs from the department's FAQ.
   - Source: https://veterans.illinois.gov/services-benefits/homes/homes-faq.html says "the maximum monthly contribution is $1,659", based on income. Veterans rated 70% to 100% service-connected pay no maintenance charge. Admission "is not based on ability to pay". Residents must carry Medicare if eligible. Some surviving spouses may be admitted to Anna or Quincy. 95 Ill. Adm. Code 108.90 (ftp.ilga.gov) sets when the charge is due and how partial months are prorated.
   - What the page would hold that the section does not: the charge, the 70% exemption, the separate Aid and Attendance charge the FAQ names, spouses, and the application. The figure must be re-read the day the page is built.
   - Stage: choosing.

10. **"Mom signed a POLST. Will the nursing home follow it, and can they make her sign one to get in?"**
    - Lens B. It grows from "The living will and the POLST answer narrower questions" on illinois-advance-directive-power-of-attorney. Search "illinois POLST form nursing home assisted living honored": the results were IDPH's two guidance pages, the Public Acts and a hospital's handout. The summary found no rule for assisted living.
    - Sources: https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/advance-directives/polst-guidance-individuals.html says licensed hospitals, "certain Illinois licensed long-term care facilities such as nursing homes" and EMS must honor the form. "A POLST form cannot be required as a condition of a person's treatment, care, or admission." Photocopies "are followed", and a witness is "no longer required". 210 ILCS 45/2-104.2(a) (ftp.ilga.gov) says the form, a copy or a prior version "shall be honored by the facility".
    - What the page would add: admission, copies, the end of the witness requirement, and the plain gap that IDPH's page does not name assisted living. CPR in assisted living is Q11 of the clusters file; this page would link to it, not repeat it.
    - Stage: moving in.

11. **"Dad is going into a nursing home on Medicaid. If Mom can't live on what she's allowed, can she ask for more?"**
    - Lens B. Build order 1 dropped M1 because illinois-medicaid-long-term-care carries the 2026 and 2027 standards ("Protecting a spouse who stays at home"). That section gives the ceilings only. Search "illinois medicaid community spouse income allowance appeal fair hearing increase": the results were 89 Ill. Adm. Code 120.379, HFS notices, a state plan amendment and an Aging department sheet whose figure differs from HFS's.
    - Source: 89 Ill. Adm. Code 120.379 (ftp.ilga.gov), subsection (f): "Either the institutionalized spouse or the community spouse may request a hearing". The grounds include the community spouse income allowance and the resource allowance. An amount set at a fair hearing or by a court order for support is used if it is higher.
    - What the page would hold that the section does not: the hearing and its grounds, the "exceptional circumstances resulting in significant financial duress" test, the family allowance for dependents, and the order in which income is counted before resources.
    - Stage: paying.

12. **"Mom keeps $60 a month in the nursing home on Medicaid. What can they still charge her for?"**
    - Lens B. It grows from "The personal needs allowance" on illinois-medicaid-long-term-care, which gives the figure only. Search "SSI nursing home $30 a month medicaid parent illinois": the results were Nolo, older SSA state tables, the rule and a news story. The summary said the allowance was still $30, which the rule contradicts.
    - Sources: 89 Ill. Adm. Code 120.61(f)(2) (ftp.ilga.gov): "$60 per month, for dates of service on or after 1/1/24", and $120 a couple for spouses living together. 42 CFR 483.10(f)(10) (eCFR) lists what a facility "must not charge" during a covered Medicaid or Medicare stay, among them routine hygiene items, incontinence care and supplies, over-the-counter drugs, bathing assistance and "basic personal laundry".
    - Why the nearest page does not answer it: no page has that list.
    - Stage: paying.

13. **"Mom gets SSI. What happens to it when she goes into a nursing home on Medicaid, and can she keep it if she's coming home?"**
    - Lens B, from the same section as row 12. Search: as row 12.
    - Sources: SSA POMS SI 00520.001 (secure.ssa.gov) says residents of medical treatment facilities where Medicaid pays more than half the cost "are limited to a maximum Federal payment of $30 a month". SI 00520.140 allows full benefits for up to the first three full months when a physician certifies the stay is temporary and the person needs to keep a home. The statement must reach SSA, or be postmarked, by the 90th day of confinement.
    - Why the nearest page does not answer it: no live page covers SSI in a facility. A page would pair it with the existing six-month home allowance (120.61(f)(8)).
    - Stage: paying.

14. **"Mom is now on Medicaid. Should we drop her Medigap policy, or can it be paused?"**
    - Lens B. It grows from "A Medigap policy" on moving-parent-to-illinois-from-another-state and the Medigap caution on does-medicare-pay-for-nursing-home-care; neither has the suspension right. Search "medigap suspend when on medicaid nursing home 24 months": the results were a CMS bulletin (archived), an insurance forum, other states' pages and consumer sites.
    - Source: CMS's Illinois Medigap FAQ (https://www.cms.gov/medicare-medicaid-coordination/medicare-and-medicaid-coordination/medicare-medicaid-coordination-office/financialalignmentinitiative/downloads/ilmedigapfaq.pdf) says dual-eligible people "have an option under federal law to suspend their Medigap policy for up to 24 months, with the policy being reinstated if the beneficiary loses Medicaid eligibility".
    - Caution: the notice deadlines (the 90 days in secondary sources) were not confirmed in an official text today. The page must read the statute or the CMS guidance first.
    - Stage: paying.

15. **"Mom moved into assisted living and the house is empty. Does it keep the senior exemption and the senior freeze, and what do we file?"**
    - Lens B. It grows from the property-tax paragraph in "If the house will pay for the move" on independent-living-evanston (from PR #291). DEMAND.md's second Open item asks the same question (search autocomplete, 25 Dec). Search "cook county senior freeze exemption parent moved to nursing home": the results were the Assessor's two pages, a 2018 affidavit form, a ward office page and the statutes. No page answered the question for a parent who has moved.
    - Sources: 35 ILCS 200/15-170(c) and 15-172 (ftp.ilga.gov) say that once a person becomes a resident of a facility licensed under the Assisted Living and Shared Housing Act or the Nursing Home Care Act, the exemption continues while the home is occupied by the spouse (for 15-170, a spouse aged 65 or older) or stays unoccupied and still owned by the person. https://www.cookcountyassessoril.gov/senior-freeze-exemption says owners must be over 65 with household income of "$65,000 or less in the 2024 calendar year" and must apply every year.
    - What the page would hold that the paragraph does not: the facility rule in the statute's words, the yearly freeze filing, and what ends it (a sale, or someone else moving in).
    - Stage: moving in.

16. **"Could Mom put off her property taxes until the house is sold?"**
    - Lens B. It grows from the deferral sentences in the same independent-living-evanston section. Search "illinois senior citizens real estate tax deferral program": the results were the Department of Revenue's publication and Q&A, county treasurer pages and press releases on the 2025 expansion. County pages give older income caps.
    - Source: https://tax.illinois.gov/research/publications/pio-64.html gives these terms:
      - Age 65 by 1 June of the filing year.
      - Household income under $77,000 for 2026 and $79,000 for 2027 and later.
      - 3% simple interest and a lien, up to $7,500 a year and 80% of equity.
      - Repayment due on sale or transfer, within one year of death, or within 90 days of ceasing to qualify.
      - Filing from 1 January to 1 March.
    - What the page would add: those terms, and what a move into a facility does to "principal residence".
    - Stage: paying.

17. **"Mom went on Medicaid and the nursing home wants to move her to another floor. Can she say no?"**
    - Lens A, sibling of illinois-medicaid-pending-nursing-home (5.1). Search "illinois medicaid pending nursing home": the results were HFS's provisional eligibility FAQ, Comptroller and Auditor General reports and news on the backlog, which the live page covers. Follow-up search "nursing home move resident to another room when medicaid starts right to refuse": the results were other states' ombudsman sheets and rules and an older federal text. No Illinois page.
    - Source: 42 CFR 483.10(e)(7)-(8) (eCFR) gives "the right to refuse to transfer to another room in the facility" if the purpose is to move a resident between a SNF distinct part and a non-SNF part (or NF and SNF parts), or "solely for the convenience of staff". Refusing "does not affect the resident's eligibility or entitlement to Medicare or Medicaid benefits".
    - Caution: the rule is about distinct parts, not about a payment source as such. The page must say exactly that and nothing more.
    - Stage: paying.

18. **"The nursing home is raising what it charges for extras (beauty shop, phone, cable). How much notice must it give?"**
    - Lens B. It grows from "Money, contracts and what the facility cannot do with either" on illinois-nursing-home-resident-rights (the brochure's line that charges must be stated). Not searched today.
    - Source: 42 CFR 483.10(g)(17)-(18) (eCFR): the facility tells Medicaid residents which items Medicaid covers and which it charges for. For changes to charges for other items and services it "must inform the resident in writing at least 60 days prior to implementation of the change".
    - Caution: no Illinois rule on notice of a private daily-rate increase was opened today. The page must not stretch the federal rule to the daily rate.
    - Stage: paying.

19. **"Mom fell in the nursing home. Did they have to call us?"**
    - Lens B. It grows from the assisted living fall section on illinois-care-facility-complaint (77 Ill. Adm. Code 295.2050, from PR #520), which has no nursing home twin. Search "nursing home must notify family change in condition fall federal rule": the results were law firm posts, other states' rules and an HHS appeals decision. The summary noted conflicting citations.
    - Sources: 42 CFR 483.10(g)(14) (eCFR): the facility "must immediately inform the resident; consult with the resident's physician; and notify ... the resident representative(s)" after "an accident involving the resident which results in injury and has the potential for requiring physician intervention", a significant change, a need to alter treatment significantly, or a decision to transfer. 77 Ill. Adm. Code 300.690 (ftp.ilga.gov) requires notice to IDPH of serious incidents, with the Regional Office told within 24 hours.
    - Stage: living there.

20. **"Can I get a copy of Mom's nursing home chart?"**
    - Lens A, sibling of assisted-living-come-and-go-illinois (7.6), whose section "Your parent's file: who can see it, and how long it is kept" covers assisted living only. Search "assisted living resident rights come and go visitors illinois": the results were Part 295, the Act's rights section and legal aid, so the page's own question is answered. Follow-up search "how to get copy of parent's nursing home medical records family illinois": the results were law firms, a legal Q&A site and the statutes. No Illinois page explains the nursing home rule.
    - Source: 42 CFR 483.10(g)(2) (eCFR): access "within 24 hours (excluding weekends and holidays)" on an oral or written request, in the format asked for if readily producible, and copies on request.
    - Why the nearest page does not answer it: no live page has the nursing home rule.
    - Stage: living there.

21. **"Can we be at Mom's care plan meeting at the nursing home and ask for changes?"**
    - Lens B. It grows from the brochure sentence on illinois-nursing-home-resident-rights that the facility "must develop a written care plan". Not searched today.
    - Source: 42 CFR 483.10(c)(2) (eCFR) gives the right to participate in the person-centered plan of care, "including the right to identify individuals or roles to be included in the planning process, the right to request meetings and the right to request revisions".
    - Stage: living there.

22. **"We complained to the nursing home and nothing happened. Must they answer in writing?"**
    - Lens B. It grows from one sentence on illinois-nursing-home-resident-rights ("present grievances and get a prompt response"). illinois-care-facility-complaint covers the Ombudsman and IDPH, not the facility's own process. Not searched today.
    - Source: 42 CFR 483.10(j) (eCFR): a grievance policy naming a grievance official, "a reasonable expected time frame", "the right to obtain a written decision", and the outside agencies a family can go to.
    - Stage: a problem.

23. **"Can the nursing home tell us when we may visit Mom?"**
    - Lens A, sibling of assisted-living-come-and-go-illinois (7.6). Search "nursing home visiting hours rules family 24 hours illinois": the results were 77 Ill. Adm. Code 300.3250, the Essential Support Person Act and a JCAR notice. The summary was unsure which text is current.
    - Sources: 77 Ill. Adm. Code 300.3250(d) (ftp.ilga.gov; amended 2021): "The facility shall allow daily visiting between 10:00 A.M. and 8:00 P.M." with the hours posted. 42 CFR 483.10(f)(4)(ii) (eCFR): "immediate access to a resident by immediate family and other relatives", subject to the resident's consent.
    - Why the nearest page does not answer it: illinois-nursing-home-resident-rights says only that visits are private. The essential support person section on assisted-living-come-and-go-illinois covers restricted visits.
    - Stage: living there.

24. **"Mom and Dad are both in the same nursing home. Can they share a room?"**
    - Lens B. It grows from one sentence on illinois-nursing-home-resident-rights and from "If one parent needs a nursing home" on couple-different-care-needs-assisted-living-illinois. Search "can husband and wife share a room in a nursing home illinois": the results were Illinois rule copies, HFS's brochure, legal aid and law firm posts.
    - Sources: 77 Ill. Adm. Code 300.3210(h) (ftp.ilga.gov): married residents "be allowed to reside in the same room ... unless there is no room available in the facility or it is deemed medically inadvisable by the residents' attending physician and so documented". 42 CFR 483.10(e)(4)-(5): spouses, and roommates of choice when practicable, with both consenting.
    - Stage: living there.

25. **"Mom refuses showers in the nursing home. Can they make her, and will they tell us?"**
    - Lens A, sibling of elderly-parent-refuses-to-bathe-illinois (4.8), which covers a parent at home. Search "elderly parent refuses to bathe illinois help": home care company blogs, a clinic forum and caregiver forums. Follow-up search "can a nursing home force a resident to shower refuses bathing rights": caregiver and nurse forums and foreign pages. No official source was among them.
    - Source: 42 CFR 483.10(f)(1) (eCFR) gives the right to choose "activities, schedules (including sleeping and waking times), health care". 483.10(c)(6) gives "the right to request, refuse, and/or discontinue treatment".
    - What the page would hold: the choice and refusal rights, the care plan (row 21) and the notice duty (row 19). Clusters Q19 is the assisted living version; this is the nursing home one.
    - Stage: living there.

26. **"Can Mom come home from the nursing home for the holidays without losing her bed on Medicaid?"**
    - Lens B. It grows from the "therapeutic leave" lines in "The facility must give you written notice of its bed-hold policy" on illinois-nursing-home-bed-hold-hospitalization, which do not give Illinois's payment rule. Search "illinois medicaid nursing home resident home visit leave of absence bed reserve days": HFS notices (2003, 2012, 2015) and rules. The summary could not find the current section.
    - Source: 89 Ill. Adm. Code 140.523(a) (ftp.ilga.gov): from 1 July 2012 "no payments for bed reserve days will be made" to Nursing Home Care Act facilities, with one exception for therapeutic home visits by residents scoring as TBI on the MDS in qualifying facilities (75% of the rate, up to 10 days a month).
    - What the page would add: that rule, the bed-hold notice the facility must give before leave, and what to ask the facility in writing.
    - Stage: living there.

27. **"The nursing home says it can be Mom's Social Security payee. Should we let it, or can one of us?"**
    - Lens B. It grows from the brochure line on illinois-nursing-home-resident-rights that the facility may not become the payee "without your permission", and from the volunteer payee lines on illinois-money-management-program. Search "nursing home social security representative payee become payee for parent": SSA's payee guides and POMS, caregiver forums, AARP and a state council page.
    - Source: SSA POMS GN 00502.135 (secure.ssa.gov) lists nursing homes and assisted living facilities as "creditor" payees, and tells staff to evaluate each application to find "the most suitable payee". 210 ILCS 45/2-201(11) (ftp.ilga.gov) has the facility notify the State Guardian's office when a resident who cannot manage funds has no representative, guardian or family member.
    - Stage: living there.

28. **"Is Mom's money safe in the nursing home's resident account?"**
    - Lens B. It grows from the same resident-rights section (the itemized statement every 3 months). Not searched today.
    - Sources: 210 ILCS 45/2-201(1)-(2) (ftp.ilga.gov): a written statement at admission of spousal impoverishment rights and the services charged for, and written authorization before the facility manages funds. 42 CFR 483.10(f)(10)(ii) and (vi) (eCFR): funds over $100 in an interest-bearing account separate from the facility's own, and a surety bond.
    - Caution: 2-201 is shown "before amendment by P.A. 104-465". The amended text must be read on the build day.
    - Stage: living there.

29. **"Dad can't decide for himself and has no power of attorney. My sister and I disagree. Who decides at the hospital?"**
    - Lens B. It grows from "If there is no Power of Attorney, Illinois still picks someone" on illinois-advance-directive-power-of-attorney, which lists the order of surrogates. Search "illinois health care surrogate act order of priority who decides no power of attorney": the results were 755 ILCS 40/25, Public Act 104-0820, legal aid and the State Guardian's page.
    - Source: 755 ILCS 40/25 (ftp.ilga.gov, current text): the provider must try to call an identified family member "within 24 hours". When two or more surrogates in the same category disagree, "a majority of the available persons in that category ... shall control" unless the minority starts guardianship. A higher-priority person who becomes available may take over.
    - What the page would hold that the section does not: the 24-hour contact duty, the majority rule, the takeover, and the date of Public Act 104-0820's changes (to confirm at build).
    - Stage: a problem.

30. **"Mom is in danger now and court will take weeks. Can we get a temporary guardian, and for how long?"**
    - Lens A, sibling of illinois-parent-refuses-to-move-guardianship (6.6). Search "elderly parent refuses to move guardianship illinois": the State Guardian's fact sheet and guide, a bar CLE paper, law firms. The summary raised emergency guardianship as the follow-up. Follow-up search "illinois temporary guardianship emergency elderly parent 60 days": 755 ILCS 5/11a-4, the State Guardian's emergency page and bills.
    - Source: 755 ILCS 5/11a-4(b) (ftp.ilga.gov): a temporary guardianship "shall expire within 60 days after the appointment", with extensions only as listed. One extension protects against "abuse, neglect, self-neglect, exploitation, or other harm" and lasts "no more than 120 days from the date the temporary guardian was originally appointed". The ward may petition at any time to revoke it.
    - Why the nearest page does not answer it: its "Emergencies" paragraph gives the 60 days from the fact sheet but not the extensions, the harm finding or the revocation right.
    - Stage: a problem.

31. **"The doctors want Mom, who has dementia, in a psychiatric unit. Can they admit her without her consent, and can she sign herself out?"**
    - Lens B. It grows from "If a stay in a psychiatric unit is suggested" on dementia-behavior-assisted-living-illinois, which covers Medicare's payment only. Search "elderly parent dementia involuntary psychiatric admission illinois petition": legal aid pages, the Commission's petition forms, a hospital's form and a policy group's summary. The summary raised the dementia exclusion.
    - Sources, all ftp.ilga.gov:
      - 405 ILCS 5/1-129: "mental illness" "does not include ... dementia or Alzheimer's disease absent psychosis" (text before amendment by P.A. 104-698; the amended text must be read at build).
      - 405 ILCS 5/3-600 and 3-601: the involuntary petition.
      - 405 ILCS 5/3-401(b): a voluntary patient may be discharged "not to exceed 5 days, excluding Saturdays, Sundays and holidays" after written notice, unless a petition and 2 certificates are filed.
    - Stage: a problem.

32. **"Mom wants to stop hospice, or switch to another hospice. Can she, and what happens to her Medicare?"**
    - Lens A, sibling of hospice-in-assisted-living-illinois (9.1). Search "can my parent get hospice in assisted living illinois": provider and directory pages only, so the page's own question is answered. Follow-up search "medicare hospice revoke change hospice provider discharged from hospice no longer eligible": CMS manual transmittals, a contractor's page, a trade group and the CFR.
    - Sources: 42 CFR 418.28 (eCFR) lets the patient or representative revoke "at any time during an election period" with a signed, dated statement. Coverage of the benefits waived under hospice resumes, and hospice may be elected again later. 42 CFR 418.30 lets the patient change hospices "once in each election period", which "is not a revocation".
    - Why the nearest page does not answer it: medicare-hospice-benefit-explained has no revocation or change rule (0 hits).
    - Stage: living there.

33. **"Hospice says Mom is no longer terminally ill and is discharging her. What now?"**
    - Lens A, same page and search as row 32.
    - Source: 42 CFR 418.26 (eCFR) allows a hospice to discharge only if the patient moves away or transfers, is found no longer terminally ill, or is discharged for cause under the steps it lists. A written physician's discharge order is required first.
    - What the page would add: the permitted reasons, what coverage returns, and re-election later.
    - Stage: leaving/discharge.

34. **"Dad died in the nursing home on the 10th, and we had paid the whole month. Do we get the rest back?"**
    - Lens B. It grows from the assisted living death rule on parent-wants-to-leave-assisted-living-illinois (295.2010(a)(2), from PR #519), which has no nursing home twin. Search "nursing home refund after death private pay prepaid month illinois": forum questions, a bill on life care contracts, legal aid and the Veterans Homes' rule. The summary concluded, wrongly for certified homes, that the contract alone decides.
    - Source: 42 CFR 483.10(g)(18)(iii)-(iv) (eCFR): if a resident dies, the facility "must refund to the resident, resident representative, or estate ... any deposit or charges already paid, less the facility's per diem rate, for the days the resident actually resided or reserved or retained a bed ... regardless of any minimum stay or discharge notice requirements", and refunds are due "within 30 days".
    - Stage: after a death.

35. **"Dad died in the nursing home. What happens to the money in his resident account, and why did the State send a claim?"**
    - Lens A, sibling of illinois-medicaid-estate-recovery (7.6). Search "illinois medicaid estate recovery house": HFS's guide, FAQ and lien pages and legal aid, which the page covers. Follow-up search "nursing home resident funds after death illinois refund to estate": Illinois rules for other facility types, HFS notices and the Veterans Homes' rules.
    - Sources:
      - 210 ILCS 45/2-201(10) (ftp.ilga.gov): "upon the death of a resident", the facility gives the executor or administrator "a complete accounting of all the resident's personal property, including any funds".
      - 42 CFR 483.10(f)(10)(v): funds and a final accounting conveyed "within 30 days".
      - HFS provider notice https://hfs.illinois.gov/medicalproviders/notices/notice.prn150915b.html: HFS sends a "Notice of Claim for Funds in Personal, Trust and Room and Board Accounts on Death of Resident", and the facility sends the balance to the Bureau of Collections.
    - Stage: after a death.

36. **"Mom died on the 20th. Do we have to give back the Social Security that came the next month?"**
    - Lens A, sibling of illinois-medicaid-prepaid-funeral (7.3; 1 click). Search "illinois medicaid prepaid funeral irrevocable": SSA's Illinois burial-contract manual section, bills and Public Acts, which the page covers. Follow-up search "social security payment month of death return parent died": SSA's manual, usa.gov, AARP and news.
    - Sources: https://www.usa.gov/social-security-report-a-death: the payment received the month after death "must be returned", and with direct deposit the family asks the bank to return it. SSA POMS GN 02408.650 (secure.ssa.gov) treats a payment as not due when the beneficiary died before the end of the month it pays for.
    - Why the nearest page does not answer it: the prepaid funeral page uses "month of death" only for the IDHS funeral claim.
    - Stage: after a death.

37. **"Dad left no instructions and the family disagrees about burial or cremation. Who decides in Illinois, and who pays?"**
    - Lens A, sibling of illinois-medicaid-prepaid-funeral (7.3). Search: the page's main query as row 36. Follow-up search "who has the right to decide funeral arrangements illinois disposition of remains": Public Acts and bill texts, Nolo and a home-funeral group's PDF. No plain Illinois answer.
    - Source: 755 ILCS 65/5 (ftp.ilga.gov): unless there are written directions or a designated agent, the right to control disposition goes in order to:
      - a person designated in a valid written instrument;
      - an executor acting on the will's instructions;
      - the spouse;
      - the sole adult child, or a majority of the adult children;
      - the parents;
      - the next degrees of kindred.
      These persons "are liable for the reasonable costs of the disposition".
    - Stage: after a death.

38. **"Mom died this year. Does her house still get the senior exemption on this year's bill, and how do we file for her?"**
    - Lens B, from the same independent-living-evanston section as row 15. Search: as row 15.
    - Sources: https://www.cookcountyassessoril.gov/senior-freeze-exemption (FAQ): yes, "as long as your parent was alive and resided in the home on January 1" of that year. The child signs the parent's name marked "deceased", adds their own name, and attaches the death certificate and the deceased-taxpayer affidavit. The Assessor's Senior Exemption page offers a prorated exemption after a move.
    - Stage: after a death.

39. **"Mom died in the hospital. Can I, as her son or daughter, get her medical records?"**
    - Lens A, from the follow-up search of row 20, whose results named this statute. The nearest page, assisted-living-come-and-go-illinois, covers files while the resident lives there.
    - Source: 735 ILCS 5/8-2001.5 (ftp.ilga.gov): records go to the executor or administrator, or the health care agent. If none exists and the patient did not object in writing, they go to the surviving spouse, or if none, an adult child, a parent or an adult sibling. The relative signs an "Authorized Relative Certification" and pays the statutory fee.
    - Stage: after a death.

40. **"Mom has no power of attorney. Can she tell the nursing home now who should decide for her later, without a lawyer?"**
    - Lens B. It grows from the advance-directive guide's surrogate section (row 29) and from senior-living-no-family-nearby-illinois (4.0), whose "When you move in: who signs" section does not mention this form. Not searched today.
    - Source: 210 ILCS 45/2-104.2(b) (ftp.ilga.gov): "Within 30 days after admission", residents without a guardian or a health care power of attorney get written notice of "their right to provide the name of one or more potential health care surrogates that a treating physician should consider", with a declaration form.
    - Stage: moving in.

## Dropped

- Medical cannabis in a nursing home or assisted living: no Illinois rule found today (search "medical cannabis nursing home assisted living illinois resident" returned another state's FAQ and trade guidance only).
- What DON score qualifies: answered on illinois-nursing-home-preadmission-screening ("a DON score of 29 or greater").
- Long-term care Partnership policies: answered on long-term-care-insurance-assisted-living-illinois (89 Ill. Adm. Code 120.382 paragraph).
- Camera in a nursing home room: answered on camera-in-assisted-living-room-illinois (the Act "already covered nursing homes").
- Changing a Medicare plan after moving into a nursing home: answered on does-medicare-pay-for-nursing-home-care (the institutional Special Enrollment Period).
- Estate recovery's $25,000 floor and the surviving spouse: answered on illinois-medicaid-estate-recovery.
- Supportive Living's $120 allowance and a waiting list: answered on illinois-supportive-living-program; the waiting list is M3 of the clusters file.
- Small estate affidavit and death certificates: demand study 2, row 2 (a repeat).
- Arbitration in assisted living, and CPR or DNR in assisted living: clusters Q3 and Q11 (repeats). Rows 6 and 10 cover the nursing home rules and link to them.
- Hospital visitation rights (42 CFR 482.13(h), opened today): not searched, and no first-ten page is its sibling. Left for a later order.
- When a Medicare benefit period ends (the 60-day reset): Medicare.gov's skilled nursing page, opened today, does not state the rule, and no other official text was opened.
- Notice before a private-pay daily-rate increase in a nursing home: no Illinois rule was opened today. Row 18 covers the federal 60-day rule for other charges only.
- Whether Medigap suspension has a 90-day deadline: not confirmed in an official text today. It is kept as a caution in row 14, not as a fact.

## Recommendation

Build rows 1, 6, 15, 12, 17 and 4 first, for these reasons:

- **Row 1 (observation status and the 3-day count).** It meets a family in the discharge week. It has the strongest search evidence: a results page held only by national pages. It rests on two Medicare.gov sentences that need no interpretation.
- **Row 6 (nursing home arbitration).** It is the one clause a family is asked to sign at admission that federal law says cannot be a condition of getting in. It has a firm 30-day right to take back, and two Illinois sections no live page cites.
- **Row 15 (the senior exemption and freeze after a move).** It already has demand on file (DEMAND.md Open, 25 Dec). The statute states the licensed-facility rule in one sentence.
- **Row 12 (the personal needs allowance and what a Medicaid nursing home may not charge).** It turns a figure the site already prints into a list a family can check against a bill.
- **Row 17 (the room move when Medicaid starts).** It is the next question for readers of illinois-medicaid-pending-nursing-home, at 5.1 the site's best-placed Medicaid page. Its rule is narrow and has to be stated exactly.
- **Row 4 (the 30-day exempted hospital discharge).** It is the next question for readers of illinois-nursing-home-preadmission-screening, which brought the most clicks that week. It must reconcile the federal exemption with HFS's notice before it says anything.

Each of the six is answered from a rule opened today and repeats no live page or pending pull request. Before publishing, each should be re-read against the source on the day it is built: figures change yearly, and 2-201, 1-129 and 40/25 carry recent amendments.
