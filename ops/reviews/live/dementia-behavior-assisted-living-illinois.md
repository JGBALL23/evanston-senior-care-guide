# Reader review: dementia-behavior-assisted-living-illinois (commit 6d2d585, branch claude/accuracy-20261228)

Independent reader, 28 Dec 2026. What I checked: the sentences commit 6d2d585 added in the section about a hospital stay. These are three new paragraphs: "What the Illinois Mental Health Code says about dementia", "A voluntary admission" and "An emergency admission against a parent's will". I also checked the five new source entries (405 ILCS 5/1-129, 1-119, 3-400, 3-401, 3-601).

How I checked: I cloned the branch to /tmp/reader-dementia-behavior-assisted-living-illinois and changed no file there. I ran `python3 /tmp/loop/ops/quotecheck.py --site ... --slug dementia-behavior-assisted-living-illinois` and read its whole output: 39 quotations, 39 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 13 cited pages, 0 unreadable. I read every changed quotation's source text in full myself through `ops/tools/ilga.sh ilcs 405 5 <sec>` on 28 Dec 2026. I also read 3-600, which the code comment cites. The checker prints no headings for ILGA files, so I judged scope from each section's full text.

## Table

| # | Guide's claim | Guide's scope | Source's scope (section / heading) | Result |
|---|---|---|---|---|
| Q1 | Definition of mental illness does not include "dementia or Alzheimer's disease absent psychosis" (text before P.A. 104-698) | Illinois Mental Health Code, current text | 405 ILCS 5/1-129, "(Text of Section before amendment by P.A. 104-698) Sec. 1-129. Mental illness", "...but does not include a developmental disability, dementia or Alzheimer's disease absent psychosis, ..." | same (FOUND) |
| Q2 | From 1 January 2027 the amended definition leaves out "a neurocognitive disorder absent psychosis" | Illinois, from 1 Jan 2027 | 1-129, "(Text of Section after amendment by P.A. 104-698)", "(Source: P.A. 104-698, eff. 1-1-27.)" | same (FOUND) |
| Q3 | Each ground for inpatient admission against a person's will begins with "A person with mental illness" | involuntary admission on an inpatient basis | 405 ILCS 5/1-119, "Person subject to involuntary admission on an inpatient basis" means: paragraphs (1), (2) and (3) each begin "A person with mental illness" | same (FOUND) |
| Q4 | Voluntary admission if the director documents the person is clinically suitable and "has the capacity to consent to voluntary admission" | anyone 16 or older, "admitted as a voluntary recipient" (no facility type or purpose in the sentence) | 405 ILCS 5/3-400, "Voluntary admission to mental health facility", (a) "admitted to a mental health facility as a voluntary recipient for treatment of a mental illness" | wording FOUND; scope see C3 |
| Q5 | Discharge request "must be in writing, and discharge is not automatic" | voluntary recipient | 3-400(b)(2) | same (FOUND) |
| Q6 | Application may be executed by "Any interested person, 18 or older, at the request of the person seeking admission" | family member who signs, only at the parent's request | 3-401(a)2 | same (FOUND) |
| Q7 | Copy of the form goes to any "parent, guardian, relative, attorney, or friend who accompanied the recipient to the facility" | the person and the family members who came with them | 3-401(b) | same (FOUND) |
| Q8 | Petition when "immediate hospitalization is necessary for the protection of such person or others from physical harm" | emergency admission against the person's will | 405 ILCS 5/3-601, "Involuntary admission; petition", (a) "subject to involuntary admission on an inpatient basis and in such a condition that ..." | same (FOUND). The heading "emergency admission" and the word "hospitalization" carry the inpatient limit |
| Q9 | "Knowingly making a material false statement in the petition is a Class A misdemeanor." | the petitioner | 3-601(c) | same (FOUND) |
| C1 | P.A. 104-698; amended text from 1 January 2027 | Illinois, by date | 1-129 "eff. 1-1-27"; before-amendment text in force on 28 Dec 2026 | same |
| C2 | Whether symptoms meet the definition is for clinicians, and for an admission against the person's will, the court | Illinois admission | 3-400(a): the facility director determines and documents. 1-119 closing sentence: "the court may consider evidence ..." | same |
| C3 | "a person 16 or older may be admitted as a voluntary recipient if ..." | any admission as a voluntary recipient, for whatever condition | 3-400(a): admission "to a mental health facility as a voluntary recipient for treatment of a mental illness" | **SCOPE DEFECT**. The sentence leaves out the facility type and the purpose. That purpose is exactly what the paragraph above says dementia without psychosis falls outside. Corrected sentence below |
| C4 | Within 5 business days after the written request, the facility must discharge or start commitment proceedings | voluntary recipient | 3-400(b)(3) "Within 5 business days after receipt of the written request for discharge, the facility must either discharge the person or initiate commitment proceedings." 3-401(b) agrees ("not to exceed 5 days, excluding Saturdays, Sundays and holidays") | same |
| C5 | The application may be signed by the person, if 18 or older | the parent | 3-401(a)1 "The person seeking admission, if 18 or older". The minor route (a)3 does not apply to this reader | same |
| C6 | A copy of the application form is given to the person | the parent | 3-401(b) "a copy of the application form shall be given to the recipient" | same |
| C7 | Any person 18 or older may present a petition to the facility director of a mental health facility in the county where the person lives or is present | any adult, including the family member | 3-601(a) "any person 18 years of age or older may present a petition to the facility director of a mental health facility in the county where the respondent resides or is present". 3-600: the respondent is 18 or older | same |
| C8 | Petition must describe signs and symptoms and the behavior, and give names and addresses of spouse, guardian, close relatives and witnesses | the petition | 3-601(b)1-4 | same as far as it goes; see Recommended additions |
| C9 | "ask the doctor what diagnosis an admission would rest on" | the family | follows from 1-129 (both texts) and 1-119 | same |
| C10 | "The Code's later steps (certificates, examination and the court hearing) are not set out on this page." | page statement | true of the page; 3-401(b) refers to "a petition and 2 certificates" | same |
| C11 | Links: five new ftp.ilga.gov 405 ILCS 5 URLs; internal links /, /#assessment, /guides/, /sourcing/ | none | all five ILGA files read on 28 Dec 2026 and match the cited sections. On origin/main, _dist/index.html (with id="assessment"), _dist/guides/, _dist/sourcing/ and this page all exist | same |

## Required corrections

1. C3, SCOPE DEFECT, paragraph "A voluntary admission", first sentence.
   - Now: "Under 405 ILCS 5/3-400, a person 16 or older may be admitted as a voluntary recipient if the facility director documents that the person is clinically suitable and &ldquo;has the capacity to consent to voluntary admission&rdquo;."
   - Corrected: "Under 405 ILCS 5/3-400, a person 16 or older may be admitted to a mental health facility as a voluntary recipient for treatment of a mental illness if the facility director documents that the person is clinically suitable and &ldquo;has the capacity to consent to voluntary admission&rdquo;."
   - Source sentence (405 ILCS 5/3-400(a), "Voluntary admission to mental health facility"): "Any person 16 or older, including a person adjudicated a person with a disability, may be admitted to a mental health facility as a voluntary recipient for treatment of a mental illness upon the filing of an application with the facility director of the facility if the facility director determines and documents in the recipient's medical record that the person (1) is clinically suitable for admission as a voluntary recipient and (2) has the capacity to consent to voluntary admission."

## Recommended additions (Improve; not a bar to publish-ready; a later session verifies them)

1. Paragraph "An emergency admission against a parent's will": what the petition must say about the family member who signs it, and the parent's health care agent.
   - Source (405 ILCS 5/3-601(b), "Involuntary admission; petition"): "2. The name and address of the spouse, parent, guardian, substitute decision maker, if any, and close relative, or if none, the name and address of any known friend of the respondent ..." and "3. The petitioner's relationship to the respondent and a statement as to whether the petitioner has legal or financial interest in the matter or is involved in litigation with the respondent. If the petitioner has a legal or financial interest in the matter or is involved in litigation with the respondent, a statement of why the petitioner believes it would not be practicable or possible for someone else to be the petitioner."
   - Scope: anyone 18 or older who presents the petition. That plainly includes the adult child this page addresses, who may be a health care agent or an heir.
   - Suggested sentence: "It must also name any substitute decision maker, such as a health care agent, and state the petitioner&rsquo;s relationship to your parent and whether the petitioner has a legal or financial interest in the matter."

Quotations checked: 9. Claims scope-checked: 20. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections (one scope defect: 3-400 voluntary admission must be stated as admission to a mental health facility for treatment of a mental illness)

Reader: agent in cse_014eaiSb2CoSaJJrDiku8V3m
Corrections applied: claude/accuracy-20261228 f9d35f8e, 2026-12-28, cse_014eaiSb2CoSaJJrDiku8V3m (the scope correction as the reader worded it, and the recommended addition on 3-601(b); quotation checker: 39 quotations, 39 found).
