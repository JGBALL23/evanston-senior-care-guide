# Reader review: assisted-living-medication-help-illinois

Commit 768553fecec0173ee3b64ef20ac8537b5e31c0cd, branch claude/al-vaccinations-20261225. Read 25 December 2026 in /tmp/reader-assisted-living-medication-help-illinois. No file of the repository was changed.

What the commit changed on the page: a new section, "Flu and pneumonia shots" (two paragraphs); a new tour question; two new sources (210 ILCS 9/76 and 210 ILCS 45/2-213); the review date and "read on" date moved to 25 December 2026.

quotecheck.py: 19 quotations, 19 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 7 cited pages, 0 unreadable. The checker found no heading for any quotation (ILGA section files have none), so I read the whole of each section myself: 210 ILCS 9/76, 210 ILCS 45/2-213, 210 ILCS 45/1-113 (the definition of "facility" that 2-213 uses), and 77 Ill. Adm. Code 295 searched for influenza, pneumococcal and vaccination (only 295.2000 matches, and it repeats Section 76(a)). All were fetched from ftp.ilga.gov with ops/tools/ilga.sh.

## Table

| # | Guide's claim | Guide's scope | Source's scope (with heading) | Result |
|---|---|---|---|---|
| Q1-Q14 | Quotations in the older sections (Secs. 10, 70, 75; 295.5000; P.A. 104-0589) | Not changed by this commit | Same cited pages, read today | All FOUND. Their scope was not re-examined, because this commit did not change them |
| Q15 | "that provides medication administration as an optional service shall annually administer or arrange for administration of a vaccination against influenza to each resident" | An AL or shared housing establishment that offers medication administration; each resident | 210 ILCS 9/76 "Vaccinations" (b): "An assisted living establishment or shared housing establishment that provides medication administration as an optional service ..."; each resident | Same |
| Q16 | "unless the vaccination is medically contraindicated or the resident has refused the vaccine." | Exception to Q15 | 9/76(b), the same sentence as Q15 | Same |
| Q17 | "Influenza vaccinations for all residents age 65 or over shall be completed by November 30 ..." | Residents 65 and over, in the establishment of Q15 | 9/76(b), the sentence after Q15 | Same |
| Q18 | "shall advise the prospective resident to consult a physician ..." | An establishment that does not offer medication administration; before admission | 9/76(a): "Before a prospective resident's admission to an assisted living establishment or shared housing establishment that does not provide medication administration as an optional service" | Same |
| Q19 | "A facility shall annually administer or arrange for administration of a vaccination against influenza to each resident" | "an Illinois nursing home ... every facility" | 210 ILCS 45/2-213(a) "Vaccinations". "Facility" is defined in 45/1-113, which excludes "A home, institution, or other place operated by the federal government or agency thereof" (for example a VA medical center's nursing home) and facilities licensed under the ID/DD Community Care Act, the MC/DD Act and the Specialized Mental Health Rehabilitation Act of 2013. Illinois Department of Veterans' Affairs homes are included | **SCOPE DEFECT** (C6 below) |
| C1 | "Whether the establishment must arrange your parent's flu shot depends on the level of medication help it offers." | Establishment level: whether it offers medication administration | 9/76(a) and (b) turn on whether the establishment "provides medication administration as an optional service". An establishment that offers only reminders or supervision falls under (a) | Same |
| C2 | Pneumococcal shot for each resident 65 or over who has not had it, unless refused or contraindicated | Establishment of Q15; residents 65+ | 9/76(b): "... to each resident who is age 65 or over ... who has not received this immunization prior to or upon admission ..., unless the resident refuses the offer for vaccination or the vaccination is medically contraindicated" | Same |
| C3 | The establishment must record in the medication record whether the flu shot was given, arranged, refused or contraindicated | Establishment of Q15 | 9/76(b): "An establishment shall document in the resident's medication record that an annual vaccination against influenza was administered, arranged, refused, or medically contraindicated." | Same |
| C4 | "There, arranging the shots is left to your parent, the family and the doctor." | Every establishment without medication administration, stated as the rule | 9/76(a) sets only the duty to advise before admission. It says nothing on whether such an establishment may or will arrange shots, and 295.2000 only repeats (a) | **SCOPE DEFECT**: the guide states as a rule what the source does not say. Corrected sentence below |
| C5 | In a nursing home the duty is "the first kind" (administer or arrange) | Every Illinois nursing home | 45/2-213(a), with "facility" as defined in 45/1-113 (see Q19) | **SCOPE DEFECT**, the same as Q19. Corrected sentence below |
| C6 | Nursing home: "the same November 30 date for residents 65 and over" | NHCA facilities; residents 65+ | 45/2-213(a): "Influenza vaccinations for all residents age 65 and over shall be completed by November 30 of each year ..." | Same, once C5 is corrected |
| C7 | Nursing home: "a pneumococcal vaccination for each resident who has not had it" (no age limit) | NHCA facilities; every resident | 45/2-213(b): "to each resident ... who has not received this immunization prior to or upon admission to the facility" (no age limit) | Same |
| C8 | Tour question: "Do you arrange the yearly flu shot and the pneumonia shot, and how will we know it was given?" | Any community on the tour | A question, not a rule. It is consistent with 9/76(a) and (b) | Same |
| C9 | "Every figure on this page was read from the source listed above on 25 December 2026." | Every figure on the page | All 7 cited pages were readable today and all 19 quotations were found on them; the new figures (65, November 30, November 1) match 9/76 | Same (true as of this reading) |
| C10 | Effective texts: 9/76 (P.A. 103-844, eff. 7-1-25) and 45/2-213 (P.A. 104-234, eff. 8-15-25), given in the build comment | Current law | The source lines on both pages read exactly so today | Same |
| C11 | Links: two new source links, plus the page's internal links | Not applicable | Both ftp.ilga.gov URLs return 200. The internal links (/sourcing/, /guides/ and the five related guides) all exist on origin/main. The changed sentences hold no internal link | Same |

## Required corrections

1. **C4: the "smaller duty" paragraph (scope).** Current text: "There, arranging the shots is left to your parent, the family and the doctor."
   Source: 210 ILCS 9/76(a): "Before a prospective resident's admission to an assisted living establishment or shared housing establishment that does not provide medication administration as an optional service, the establishment shall advise the prospective resident to consult a physician to determine whether the prospective resident should obtain a vaccination against pneumococcal pneumonia or influenza, or both." Section 76 says nothing more about such establishments.
   Corrected sentence: "Section 76 does not require that establishment to give or arrange the shots, so ask whether it does; if it does not, arranging them is up to your parent, the family and the doctor."

2. **Q19 / C5: the nursing home sentence (scope: setting and VA).** Current text: "In an Illinois nursing home the rule is the first kind for every facility: Section 2-213 of the Nursing Home Care Act says ..."
   Source: 210 ILCS 45/1-113: "'Facility' does not include the following: (1) A home, institution, or other place operated by the federal government or agency thereof, or by the State of Illinois, other than homes, institutions, or other places operated by or under the authority of the Illinois Department of Veterans Affairs; ... (12) A facility licensed under the ID/DD Community Care Act; (13) A facility licensed under the Specialized Mental Health Rehabilitation Act of 2013; (14) A facility licensed under the MC/DD Act ..."
   Corrected sentence: "In a nursing home licensed under the Illinois Nursing Home Care Act (which includes the Illinois veterans' homes, but not a nursing home run by the federal government, such as one at a VA medical center), the rule is the first kind for every facility: Section 2-213 of the Nursing Home Care Act says ..." (the rest unchanged).

## Recommended additions (Improve; not defects, no bar to publish-ready)

1. **A parent who moves in during the flu season.** This is timely, since the page is dated 25 December. Source: 210 ILCS 9/76(b), scope: an establishment that provides medication administration: "Residents admitted after November 30, during the flu season, and until February 1 shall, as medically appropriate, receive an influenza vaccination prior to or upon admission or as soon as practicable if vaccine supplies are not available at the time of the admission, unless the vaccine is medically contraindicated or the resident has refused the vaccine." Nursing homes have the same sentence in 45/2-213(a). Suggested text: one sentence after the November 30 quotation.
2. **The pneumonia shot record, for the tour question "how will we know it was given?".** Source: 9/76(b), same scope: "An establishment shall document in each resident's medication record that a vaccination against pneumococcal pneumonia was offered and administered, arranged, refused, or medically contraindicated." The guide gives this record only for the flu shot.

Cost: neither section says who pays for the shot or for arranging it, and the guide makes no cost claim. Nothing is wrong here; a family may want to add "and is there a charge?" to the tour question.

Quotations checked: 19. Claims scope-checked: 16. Scope defects: 2. Corrections required: 2.
Verdict: publish-ready after corrections
Reader: agent in cse_014eaiSbxmxWMLXFaE9SWfQM
Corrections applied: c520f72, 2026-12-25, cse_014eaiSbxmxWMLXFaE9SWfQM (both scope corrections with the reader's sentences; additions: flu-season admission, pneumonia record)
