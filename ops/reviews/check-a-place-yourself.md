# Reader review: check-a-place-yourself (one-page PDF sheet)

Reviewed 26 December 2026 by an independent reader, at commit fc66592 on branch claude/check-a-place-sheet-20261226, read from a clone in /tmp/reader-check-a-place-yourself. No file in the repository was changed.

What was read: `_dist/downloads/check-a-place-yourself.pdf` (pdftotext; 1 US Letter page; its only link annotation is https://evanstonseniorcareguide.com/guides/check-illinois-inspection-records/?ref=sheet-check). I also read its generator `tools/check_a_place_sheet.mjs` and the new line on `_dist/for-organizations/index.html`. The PDF text matches the generator's 26 sentences.

Checker: `quotecheck.py --slug check-a-place-yourself` printed "no built page at .../_dist/guides/check-a-place-yourself/index.html", "SUMMARY: check-a-place-yourself ?/? found". The sheet is a PDF and not a guide page, so the checker read nothing. Instead I:
- ran the checker on the two pages the sheet copies from. check-illinois-inspection-records: 18/18 found, 21 cited pages, 0 unreadable. nursing-homes-evanston: 2/2 found.
- read the cited sources from its cache: 210 ILCS 9/10, 9/110, 4/15 and 45/3-210; 77 Ill. Adm. Code 295.1020; the CMS Technical Users' Guide; and the Medicare booklet 02174.
- fetched these myself today: IDPH Nursing Homes, IDPH Quarterly Reports of Nursing Home Violators, IDPH Assisted Living and HFS Supportive Living Program.

The source pages on the branch are byte-identical to main: `_dist/guides/check-illinois-inspection-records/index.html` and `_dist/guides/nursing-homes-evanston/index.html`.

## Table

| # | Sheet's claim | Sheet's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | Lead quotes the guide's title: “How to check an Illinois care community's inspection record” | the guide | the guide's h1 (straight apostrophe, same characters) | FOUND; same |
| 1 | Illinois licenses nursing homes and assisted living under different laws; records in different places; one campus can hold more than one license; ask what each part is licensed as | Illinois, all settings | 210 ILCS 45 (Nursing Home Care Act) and 210 ILCS 9 (Assisted Living and Shared Housing Act); 9/10 lets a nursing home "convert distinct parts of the facility to assisted living" | same |
| 2 | "Medicare Care Compare covers nursing homes certified by Medicare or Medicaid." | nursing homes, federal | CMS Technical Users' Guide, Introduction: ratings "for each nursing home that participates in Medicare or Medicaid" | same |
| 3 | Care Compare publishes staffing levels, including RN hours per resident per day, and staff turnover | certified nursing homes | CMS Technical Users' Guide, staffing domain: "three nurse staffing level measures (hours per resident per day) and three measures of staff turnover", including "RN hours per resident day" | same |
| 4 | Open the latest IDPH quarterly report of nursing home violators | Illinois nursing homes | IDPH, "Quarterly Reports of Nursing Home Violators" (page live today, reports listed) | same |
| 5 | "The Department’s Nursing Home Hotline, 800-252-4343, runs 24 hours a day." | under the heading A NURSING HOME | IDPH Nursing Homes: "The Department’s 24-hour a day Nursing Home Hotline (800-252-4343) receives nearly 19,000 calls and, as a result, staff respond to more than 5,000 complaints." | same (what the line is for: see Recommended additions) |
| 6 | "The Illinois Department of Public Health licenses it [assisted living]" | every place called assisted living in Illinois | 210 ILCS 9/10, definitions: "'Assisted living establishment' or 'establishment' does not mean any of the following: ... (12) A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code." HFS, Illinois Supportive Living Program: "an alternative to nursing home care for low-income older persons and persons with physical disabilities under Medicaid" | SCOPE DEFECT (correction 1) |
| 7 | "the law calls for an unannounced state visit to each establishment every year" | all assisted living | 210 ILCS 9/110(a): "an annual unannounced on-site visit at each assisted living and shared housing establishment", "to the extent feasible" during a statewide public health emergency | the scope is right for licensed establishments; supportive living is left out, as in row 6 (covered by correction 1) |
| 8 | Check that the community is on the department's online list of licensed establishments, linked from its assisted living page | all assisted living | IDPH Assisted Living: "View the list of Assisted Living and Shared Housing establishments" (links to llcs.dph.illinois.gov). Supportive living facilities are not establishments under the Act | the same defect as row 6: a supportive living community will not be on this list (covered by correction 1) |
| 9 | Ask to see its most recent state survey results and any statement of correction still in effect | licensed assisted living | 77 Ill. Adm. Code 295.1020(d), "Information to Be Made Available to the Resident by the Licensee": "The establishment shall make available for review the results of the most recent Department survey and any statement of correction currently in effect." | the scope is the same, but the sheet drops the guide's sentence that names this rule, so the next row's "The rule" has nothing to refer to (correction 2) |
| 10 | "The rule is written for residents, so a community may not have to show a family before move-in." | families before move-in | 295.1020, the heading cited in row 9 | same (once correction 2 is made) |
| 11 | Memory care: ask which license it operates under and check that record | memory care | as rows 2 to 8 | same (memory care inside a supportive living community is covered by correction 1) |
| 12 | Illinois requires a facility with an Alzheimer's special care unit to set out certain facts in writing for a potential resident or their representative | facilities with such a unit; potential residents | 210 ILCS 4/15: "A facility that offers to provide care for persons with Alzheimer's disease and related dementias through an Alzheimer's special care unit or center shall disclose ... to a potential or actual client of the facility or such a client's representative the following information in writing" | same |
| 13 | "This site found no Illinois care license for it [independent living]" ("could not find" sentence) | independent living | 210 ILCS 9/10 excludes "(9) The portion of a life care facility ... not licensed as an assisted living establishment under this Act". No care-licensing source names independent living | holds as a "could not find" |
| 14 | A finding from four years ago under different management is weaker evidence than one from last quarter | any record | reading advice (the guide's own) | same |
| 15 | Correction is normal. Repetition is the problem. | any record | reading advice | same |
| 16 | "A community missing from one quarter’s report had no state action listed that quarter. That is not the same as a clean record." | any "community", under READING A RECORD, which comes after the nursing home, assisted living, memory care and independent living sections | the quarterly report is IDPH's "Quarterly Reports of Nursing Home Violators": nursing homes only. Assisted living has no quarterly violator report | SCOPE DEFECT (correction 3) |
| 17 | Print the record and ask about a specific finding on your visit | any record | advice | same |
| 18 | Footer: the guide explains star ratings, warning symbols, Illinois's violation types and the sources behind every line | the guide | guide sections "For a nursing home, check Medicare Care Compare", "What the Illinois nursing home violation types mean", "Sources" | same |
| L | Links: www.medicare.gov/care-compare/; the IDPH violator-quarterly-reports page; the IDPH assisted-living page; the guide URL with ref=sheet-check. The for-organizations line links /downloads/check-a-place-yourself.pdf and /guides/check-illinois-inspection-records/ | — | All three official pages return 200 today. The guide is on main and carries all three hrefs, and the live guide URL returns 200. The PDF link is new in this commit, the same commit that adds the PDF | same |

## Required corrections

1. **SCOPE DEFECT, assisted living licence (rows 6 to 8, 11).** The sheet says IDPH licenses all assisted living and sends every family to IDPH's list. A Supportive Living community, the Medicaid kind that families often call assisted living, falls outside that law and is not on that list. A discharge planner's Medicaid family would wrongly conclude the community is unlicensed. Add after "linked from its assisted living page.":
   "A supportive living community, Illinois's Medicaid alternative to nursing home care, is not licensed under that law and will not be on that list; the Illinois Department of Healthcare and Family Services runs the Supportive Living Program."
   Sources: 210 ILCS 9/10, definitions: "'Assisted living establishment' or 'establishment' does not mean any of the following: ... (12) A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code." HFS, "Illinois Supportive Living Program": "Illinois developed the Supportive Living Program (SLP) as an alternative to nursing home care for low-income older persons and persons with physical disabilities under Medicaid." The parent guide check-illinois-inspection-records has the same gap. The sheet's test requires every sentence to appear word for word on the guide, so the guide needs the sentence first, or the test needs a source-cited exception.

2. **Restore the sentence that names the rule (rows 9 and 10).** Put "Illinois rules require it to make these available for review." back between "...any statement of correction still in effect." and "The rule is written for residents...". This is the guide's own sentence. Without it, "The rule" has nothing to refer to, and a family cannot tell that a rule exists or whom it covers.
   Source: 77 Ill. Adm. Code 295.1020, "Information to Be Made Available to the Resident by the Licensee", (d): "The establishment shall make available for review the results of the most recent Department survey and any statement of correction currently in effect."

3. **SCOPE DEFECT, "one quarter's report" (row 16).** The quarterly report covers nursing homes only, but the sentence says "community". Change it to:
   "A nursing home missing from one quarter’s report of violators had no state action listed that quarter. That is not the same as a clean record."
   Source: IDPH, "Quarterly Reports of Nursing Home Violators" (the report's own title and scope). The parent guide's "Read absence carefully" line has the same wording, and the word-for-word test applies here too.

## Recommended additions (not defects; apply as Improve, to be verified later)

- **Nursing home records on the visit.** Under A NURSING HOME, add the guide's "Illinois requires a nursing home to keep every state inspection report and every state or court order from the past five years for public inspection." Unlike the assisted living rule, this one is open to the public, so a family can ask before move-in. Source: 210 ILCS 45/3-210: "A facility shall retain the following for public inspection: (1) a complete copy of every inspection report of the facility received from the Department during the past 5 years; (2) a copy of every order pertaining to the facility issued by the Department or a court during the past 5 years". Scope: facilities licensed under the Nursing Home Care Act.
- **A home not on Care Compare.** Add the guide's "If it is not there, ask whether it is certified by Medicare or Medicaid." Source: the CMS Technical Users' Guide, as in row 2. Scope: nursing homes. One that takes neither Medicare nor Medicaid has no Care Compare record.
- **What the hotline is for.** Say the hotline takes complaints about nursing homes. Source: IDPH Nursing Homes, the sentence quoted in row 5. Scope: nursing homes. For assisted living, 295.1020(b) names a separate "Assisted Living Complaint Registry", and the IDPH Assisted Living page carries its complaint forms.

Quotations checked: 1. Claims scope-checked: 18. Scope defects: 2. Corrections required: 3.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSbXzCWoejHYrktHVvX

Corrections applied: PR #558 commit 368b315, 26 Dec 2026, cse_014eaiSbXzCWoejHYrktHVvX (corrections 1 and 3 also in the source guide check-illinois-inspection-records, so the word-for-word test holds).
