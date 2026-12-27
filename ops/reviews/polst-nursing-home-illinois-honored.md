# Reader review: polst-nursing-home-illinois-honored

Commit a9cbdbe (branch drafts), read in /tmp/reader-polst-nursing-home-illinois-honored. Reviewed 2026-12-27.
Checker: `quotecheck.py` reports 10 quotations, 10 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 1 short term (found); 2 cited pages, 0 unreadable. I fetched both cited IDPH pages myself today (HTTP 200) and read them in full.

Sources:
- S1 = IDPH, POLST Guidance for Individuals (https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/advance-directives/polst-guidance-individuals.html)
- S2 = IDPH, Advance Directives (https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/advance-directives.html)

## Claims table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "Illinois licensed hospitals, certain Illinois licensed long-term care facilities such as nursing homes, and Illinois licensed emergency medical services personnel are required by law to honor an IDPH Uniform POLST form." | Illinois, the parent's nursing home, IDPH Uniform form | S1 "Must all health care providers honor a person's POLST form?": Illinois licensed hospitals, *certain* licensed LTC facilities (nursing homes named), licensed EMS; IDPH Uniform form | same. The quotation keeps "certain" and "Illinois licensed". The guide states plainly that IDPH does not say how this applies in assisted living. |
| Q2 | "A POLST form cannot be required as a condition of a person's treatment, care, or admission to any health care facility." | admission to a nursing home | S1 intro (POLST Guidance for Individuals): any health care facility | same (the guide's case falls inside the source's) |
| Q3 | "a medical order that communicates a patient's advance decisions about CPR and life-sustaining treatment." plus paraphrase "completed voluntarily by the patient, or their legal representative when applicable, with their health care practitioner" | any IDPH POLST | S1 "What is the IDPH Uniform POLST form?" | same |
| Q4 | Patients may receive a form at admission to a skilled nursing or LTC facility; "The POLST form is voluntary and cannot be required for admission to a facility or to receive care." | nursing home admission | S1 "Where can a patient get the POLST form?": skilled nursing or long-term care facility (such as a nursing home) | same |
| Q5 | Review it when the person "moves to a nursing home." | any POLST holder | S1 "Does a completed POLST form have an expiration date?": reviewed occasionally, e.g. new diagnosis, change in health, or a move to a nursing home | same (the guide says "for example") |
| R1 | Federal law requires that you be told of your right to make an advance directive when admitted to a health care facility; IDPH makes the standard forms, POLST included, available to download | admission to a facility, Illinois forms | S2 intro: "Federal law requires that you be told of your right to make an advance directive when you are admitted to a health care facility"; IDPH must make standard forms available, POLST listed among the four types | same |
| Q6 | "Generally, photocopies of a valid IDPH Uniform POLST Form are followed." (and "generally followed" in the short answer) | IDPH Uniform form | S1 "Are photocopies of the IDPH Uniform POLST form followed?" | same ("Generally" kept) |
| Q7 | "Older versions of the POLST form such as the IDPH Uniform DNR or the DNR/POLST Advance Directive will still be followed." | older Illinois forms | S1 intro and the section after "Must all health care providers honor…" | same |
| R2 | Health care professionals should honor the National POLST form and formally authorized out-of-state forms (MOLST, MOST, POST) | forms from other states | S1, same passage: "should honor … out of state forms that are formally authorized by a state or territory within the United States" | same ("should", not "required by law", as in the source) |
| Q8 | "The Signature of a Witness to Consent is no longer required by Illinois law and it has been removed from the POLST form." | Illinois POLST | S1 "Is a witness required for the IDPH Uniform POLST Form?" | same |
| Q9 | "POLST forms do not have an expiration date." (and "no expiration date" in the short answer) | Illinois POLST | S1 "Does a completed POLST form have an expiration date?" | same |
| R3 | The form guides emergency care when the patient cannot speak; a patient who can speak is asked and may ask for or decline different care; a legal representative's differing choices should reflect the patient's values and goals | the resident; the family member acting as representative | S1 "Once a person has completed an IDPH Uniform POLST Form, what medical care will be given to them?": "cannot speak for themselves at that time and/or has no pulse" | same (the omitted "and/or has no pulse" does not widen the claim) |
| R4 | Change or revoke: write "VOID" in large letters across page one with the date and a new signature, or destroy the form and all copies; then tell the health care professionals and have the record updated | the patient or their legal representative | S1 "What if a person changes their mind about having a POLST form or wants to change it?" | same |
| Q10 | "The POLST form, or a copy of it, should go with the person to the next setting, whether it is a hospital, rehabilitation facility, nursing home or their own home." | transfers | S1 "If a person is transferred from one facility to another, should their POLST form be sent with them?" | same |
| R5 | Without a POLST, CPR should be attempted if there is no pulse, and all life-sustaining treatments will generally be attempted | anyone without a POLST | S1 "If a patient wants all resuscitation efforts under all circumstances, do they still have to complete the IDPH Uniform POLST Form?" | same |
| R6 | If a home will not follow a valid POLST or requires one for admission: talk to the administrator, then use the complaint guide | Illinois nursing home | guide's own advice. The linked guide on main covers Illinois nursing homes and assisted living (IDPH complaint, Ombudsman) | same, and right for the reader |
| D1 | "Every figure on this page was read from the source listed above on 27 December 2026" / "Last reviewed 27 December 2026" | — | both sources read today; every statement matches them as they read today | same |
| L | Links: /guides/, /#assessment, illinois-advance-directive-power-of-attorney, illinois-care-facility-complaint, assisted-living-cost-illinois, does-medicare-pay-for-senior-care, illinois-supportive-living-program; both IDPH URLs | — | all present on origin/main; both IDPH pages return 200 | same |

The page has no payer-, year- or cost-dependent claim, and no "could not find" sentence.

## Required corrections

None. Every quotation matches the source exactly and is used within its source's scope.

## Recommended additions

These are not defects and do not block publish-ready. Apply them like corrections (Improve), and a later session verifies them.

1. At admission (the guide tells the family to ask that the form be placed in the medical record). S2, "Practitioner Orders For Life-Sustaining Treatment": "A POLST Order will not be entered into your medical record unless it contains all of the required signatures." The required signatures are the patient's or the authorized legal representative's, and the attending practitioner's. Scope: the IDPH Uniform POLST Order, Illinois.
2. A move to the hospital and back (an ambulance trip). S1, "If an Illinois licensed ambulance is called to care for a person and/or take them to the hospital, should their POLST form be followed by licensed emergency medical services personnel?": "Yes, as long as someone provides emergency medical services personnel with a copy of the POLST order form, and the order appears to be valid." Scope: Illinois licensed EMS.
3. For the family member who holds a power of attorney or acts as surrogate, and for a parent still at home. S1, "Who keeps the completed POLST form?": "A legal guardian, agent under a power of attorney for health care, or a surrogate (substitute) decision maker, should have a copy of the POLST form they can get to easily." Also: "A person should keep their POLST form with them where they live. They may wish to post a copy of the POLST form in their home in an easy to find place where it will be quickly seen by emergency medical services personnel such as on the refrigerator." Scope: any POLST holder.
4. A hospital stay that includes surgery. S1, "Is a POLST form ever suspended (not followed) during surgery or other medical procedures?": "Certain health care providers and facilities in Illinois have policies that say a POLST form may be suspended (not followed) during a surgical procedure after discussion with the person or their authorized legal representative." Scope: certain Illinois providers and facilities, during surgery.

Quotations checked: 10. Claims scope-checked: 18. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
