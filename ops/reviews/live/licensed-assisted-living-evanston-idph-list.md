# Reader review: licensed-assisted-living-evanston-idph-list

Commit e98f2b3 on claude/licensed-list-memory-care. Reviewed 2026-12-17 by an independent reader in a clean clone at /tmp/reader-licensed-assisted-living-evanston-idph-list. No repository file was changed.

The commit changes three things: the title (in `<title>`, og:title and the JSON-LD headline), the description (in the meta description, og:description and JSON-LD), and the `intent` field in build-guides.py, which is not shown to readers. The body, the h1 and the short answer are unchanged.

Quotecheck: 1 quotation, 1 FOUND, 0 NEAR MATCH, 0 NOT FOUND. It read all 4 cited pages. I fetched the IDPH Assisted Living page and the Alzheimer's plan PDF myself. The Facility Lookup (llcs.dph.illinois.gov) is a Salesforce app that needs JavaScript, so I could not read its records today. The lookup figures below are statements dated "read 5 Dec 2026" and match the page body.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Title: "Licensed Assisted Living and Memory Care in Evanston: The State's List" | All licensed memory care in Evanston, presented as on "the State's list" | The list is IDPH's Facility Lookup for the one facility type "Assisted Living/Shared Housing Establishment" only. The IDPH Alzheimer's plan 2026–2029 ("Quality Care Measures") says dementia special care is also regulated in other settings: "Special Care Unit (SCU) regulations exist for skilled nursing and intermediate care facilities (77 IL Adm. Code 300.7000-7080; "Subpart U")" and "For Supportive Living Programs, there are basic special regulations that apply to the dementia care settings". The page's own body says "Memory care is not a separate license". | SCOPE DEFECT (setting). Corrected title: "Licensed Assisted Living in Evanston and Its Memory Care Programs: The State's List" |
| 2 | Description: "The four assisted living establishments in Evanston on IDPH's lookup" | All four are assisted living (not shared housing) | The lookup facility type is "Assisted Living/Shared Housing Establishment". The page body says "these records do not say which of the two an establishment is". The IDPH Assisted Living page names "Assisted Living and Shared Housing establishments". This commit removed "and shared housing". | SCOPE DEFECT (setting). Corrected: "The four assisted living and shared housing establishments in Evanston on IDPH's lookup, read 5 Dec 2026, and the three whose record shows an Alzheimer's Special Care Program." |
| 3 | Figure "four" with "read 5 Dec 2026" | Evanston addresses, ALSH type, as of 5 Dec 2026 | Facility Lookup, ALSH type (could not be re-read today because the app needs JavaScript). The page body gives four rows dated 5 Dec 2026. | same (dated claim; matches body) |
| 4 | "the three whose record shows an Alzheimer's Special Care Program" | Evanston ALSH records | Body records: Mather Evanston Yes, Three Crowns Park Yes, Trulee Evanston Yes, Highlands at Westminster Place No. Facility Lookup, read 5 Dec 2026. | same |
| 5 | Quotation (unchanged body): "This is a state licensure program with no federal oversight, as the residents in both assisted living and memory care areas are private pay through an establishment contract." | Illinois ALSH licensing program ("this licensing program") | Alzheimer's plan, heading "Assisted Living Facilities", describing the IDPH Division of Assisted Living's ALSH establishments, Illinois | same; FOUND word for word |
| 6 | Internal links on the page (5 guides plus /assisted-living-evanston/) | n/a | All exist on origin/main. The changed sentences contain no links. | same |

## Required corrections

1. Title (in build-guides.py `title`, which is also used for `<title>`, og:title and the JSON-LD headline). Change "Licensed Assisted Living and Memory Care in Evanston: The State's List" to "Licensed Assisted Living in Evanston and Its Memory Care Programs: The State's List". Another wording also works if it limits memory care to the assisted living establishments on this list.
   Source: IDPH, State of Illinois Alzheimer's Disease Plan 2026–2029, "Quality Care Measures": "In addition, Special Care Unit (SCU) regulations exist for skilled nursing and intermediate care facilities (77 IL Adm. Code 300.7000-7080; "Subpart U"). There are basic dementia provisions in the regulations for ALFs (77 IL Adm. Code 295.4060). For Supportive Living Programs, there are basic special regulations that apply to the dementia care settings (89 IL Adm. Code 146.600710)."
   Why: the list covers one facility type. As written, the title presents it as the state's list of licensed memory care in Evanston. It also calls memory care "licensed", which the body itself denies ("Memory care is not a separate license").

2. Description (build-guides.py `desc`). Change "The four assisted living establishments in Evanston on IDPH's lookup, read 5 Dec 2026, and the three whose record shows an Alzheimer's Special Care Program." to "The four assisted living and shared housing establishments in Evanston on IDPH's lookup, read 5 Dec 2026, and the three whose record shows an Alzheimer's Special Care Program."
   Source: IDPH Assisted Living page: "The Division of Assisted Living is responsible for all state licensure and survey processes for Assisted Living and Shared Housing establishments." The page body says: "The lookup has one facility type for assisted living and shared housing, and these records do not say which of the two an establishment is."

## Recommended additions

1. In "What the record shows, and what it does not", after "Memory care is not a separate license: …", add a sentence saying that this list covers only assisted living and shared housing establishments. In Illinois, dementia special care units also exist in nursing homes, and dementia care settings exist in the Supportive Living Program, and neither appears on this lookup type.
   Source sentence and scope (Illinois, all settings; plan heading "Quality Care Measures"): "In addition, Special Care Unit (SCU) regulations exist for skilled nursing and intermediate care facilities (77 IL Adm. Code 300.7000-7080; "Subpart U"). … For Supportive Living Programs, there are basic special regulations that apply to the dementia care settings (89 IL Adm. Code 146.600710)."
   This matters because the new title will bring readers who searched "memory care evanston il". Those readers would otherwise not learn that a nursing home or a supportive living setting might also offer dementia care.

Quotations checked: 1. Claims scope-checked: 6. Scope defects: 2. Corrections required: 2.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSe8aN3dU7mteGueGs3

Corrections applied: claude/licensed-list-memory-care 66c7ba2, 2026-12-17, cse_014eaiSe8aN3dU7mteGueGs3 (both required corrections and the recommended addition, in one commit; title shortened to "Licensed Assisted Living in Evanston and Its Memory Care Programs" to stay within the 70-character title check, description "with" for "whose record shows" to stay within 160).

## Reader check 2026-12-17

Checked commit 66c7ba2 on claude/licensed-list-memory-care in a clean clone. No repository file was changed. Quotecheck: 1/1 FOUND, 4 cited pages, 0 unreadable. I fetched the Alzheimer's plan PDF myself. Every internal link on the page exists on origin/main.

- Title (in `<title>`, og:title and the JSON-LD headline): "Licensed Assisted Living in Evanston and Its Memory Care Programs". Source: IDPH Alzheimer's plan 2026–2029, "Quality Care Measures": "In addition, Special Care Unit (SCU) regulations exist for skilled nursing and intermediate care facilities (77 IL Adm. Code 300.7000-7080; "Subpart U"). There are basic dementia provisions in the regulations for ALFs (77 IL Adm. Code 295.4060)." The title now ties memory care to the licensed assisted living establishments and no longer calls memory care a license. Same scope.
- Description (meta, og and JSON-LD): "Evanston's four assisted living and shared housing establishments on IDPH's lookup, read 5 Dec 2026, and the three with an Alzheimer's Special Care Program." Sources: the IDPH Assisted Living page, which says "The Division of Assisted Living is responsible for all state licensure and survey processes for Assisted Living and Shared Housing establishments", and the page body's four Facility Lookup rows, read 5 Dec 2026, of which three say Alzheimer's Special Care Program "Yes". "And shared housing" is restored. "With" in place of "whose record shows" claims nothing beyond the records. Same scope.
- New body sentence: "This list covers only that one facility type: IDPH's Alzheimer's plan notes that Illinois also has special care unit rules for skilled nursing and intermediate care facilities, and rules for the dementia care settings of the Supportive Living Program, so dementia care in a nursing home or a supportive living setting is not on this list." Source: the plan, "Quality Care Measures", p. 30: "In addition, Special Care Unit (SCU) regulations exist for skilled nursing and intermediate care facilities (77 IL Adm. Code 300.7000-7080; "Subpart U"). … For Supportive Living Programs, there are basic special regulations that apply to the dementia care settings (89 IL Adm. Code 146.600-710)." Both the plan and the sentence limit this to Illinois, and both name the same settings. Same scope.

Corrections verified
Reader: agent in cse_014eaiSe8aN3dU7mteGueGs3

## Reader review of commit 729a1c4 (2026-12-17)

Commit 729a1c4 on claude/licensed-list-memory-care. Reviewed 2026-12-17 by an independent reader in a clean clone at /tmp/reader-licensed-assisted-living-evanston-idph-list. No repository file was changed. The commit changes one passage: the short answer (in build-guides.py and in the built page) gains two sentences, which are reviewed below. The rest of the page is unchanged.

Added sentences: "Memory care is not a separate license: three of these records, Mather Evanston (The), Three Crowns Park and Trulee Evanston, show an Alzheimer's Special Care Program, as the lookup still did on 17 December 2026. For what that means and how families pay, see memory care in Illinois assisted living and how families pay for memory care in Illinois."

Quotecheck: 1 quotation on the page (unchanged body), 1 FOUND, 0 NEAR MATCH, 0 NOT FOUND. It read all 4 cited pages, with 0 unreadable. The added sentences contain no quotation. I re-read the IDPH Facility Lookup myself today with headless Chrome (Playwright). The name and address search fields return nothing when they are filled by script, so I paged through the whole list for the facility type Assisted Living/Shared Housing Establishment (653 results, 66 pages) and opened each Evanston row by position. The only Evanston addresses are Highlands at Westminster Place, Mather Evanston (The), Three Crowns Park and Trulee Evanston. Trulee Evanston appears twice: one record has status "Active" and the other "Inactive - CHOW", and I opened both. Each record has a section headed "Approved Services" with the field "Alzheimer's Special Care Program". That field reads Yes for Mather Evanston (The) (12 Alzheimer's units), Yes for Three Crowns Park (18), Yes for Trulee Evanston on both of its records (33), and No for Highlands at Westminster Place (85 permanent units).

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "Memory care is not a separate license" | Illinois Assisted Living/Shared Housing establishments on this list | Facility Lookup records, one facility type (ALSH). The dementia program is a field under "Approved Services" on the same ALSH record, and there is no separate facility type for it. IDPH Alzheimer's plan 2026–2029, "Quality Care Measures": "There are basic dementia provisions in the regulations for ALFs (77 IL Adm. Code 295.4060)." The page body already said the same thing and passed review. | same |
| 2 | Figure "three of these records … show an Alzheimer's Special Care Program", naming Mather Evanston (The), Three Crowns Park and Trulee Evanston | The four Evanston ALSH records on the lookup | Facility Lookup, ALSH type, Evanston records, "Approved Services": Yes for the three named, No for Highlands at Westminster Place. Read again today. | same |
| 3 | Date "as the lookup still did on 17 December 2026" | The same lookup, the same records | Facility Lookup re-read 17 Dec 2026 (today), with the same result on every record, both Trulee records included | same |
| 4 | Link "memory care in Illinois assisted living" (/guides/illinois-memory-care-assisted-living/) offered for "what that means" | Illinois assisted living memory care | The guide exists on origin/main. Its subject is what Illinois requires of memory care in IDPH-licensed assisted living, including the Special Care Disclosure Act program disclosure. | same |
| 5 | Link "how families pay for memory care in Illinois" (/guides/pay-for-memory-care-illinois/) | Paying for memory care in Illinois | The guide exists on origin/main. It says that residents of licensed Illinois assisted living memory care pay privately (IDPH plan) and then covers Supportive Living, nursing homes, the VA and insurance as separate settings or payers. For these four ALSH establishments, a family reaches the private-pay rule first. | same |
| 6 | Quotation (unchanged body): "This is a state licensure program with no federal oversight, as the residents in both assisted living and memory care areas are private pay through an establishment contract." | The Illinois ALSH licensing program | IDPH Alzheimer's plan, "Assisted Living Facilities" (the Division of Assisted Living's ALSH establishments, Illinois) | same; FOUND word for word |

Required corrections: none.

Recommended additions: none. The family this short answer addresses is looking for dementia care in Evanston. They are told which records show a dementia program, that the lookup is the current record, and where to read about the rules and about paying. The body already says that nursing home special care units and Supportive Living dementia care settings are not on this list.

Note for the owner (not a correction): the active Trulee Evanston record's license status is "Probationary", and a second record for it has status "Inactive - CHOW". This page names neither, which follows the research note's rule of no status word without a sourced explanation. A family that opens the lookup will see both records.

Quotations checked: 1. Claims scope-checked: 6. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSbEBdSLwMaLHKhbv9o

## Reader review of commit f4daf35 (2026-12-17)

Commit f4daf35 on claude/licensed-list-memory-care. Reviewed 2026-12-17 by an independent reader in a clean clone at /tmp/reader-licensed-assisted-living-evanston-idph-list. No repository file was changed. The commit adds one sentence, in build-guides.py and in the built page, under "How to read each record yourself", between the Facility Lookup paragraph and the prices paragraph. The rest of the page is unchanged.

Added sentence: "Before you visit any of them, the twelve questions to ask on a tour cover what the state's record does not." The link goes to /#tour.

Quotecheck: 1 quotation on the page (unchanged body), 1 FOUND, 0 NEAR MATCH, 0 NOT FOUND. It read all 4 cited pages, with 0 unreadable. The added sentence has no quotation and no figure from an outside source. I checked the link target on origin/main myself. _dist/index.html has `<section ... id="tour">` with the heading "Twelve questions to ask on a tour" and twelve list items. I also fetched the IDPH Alzheimer's plan PDF myself for the recommended addition below.

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "twelve questions to ask on a tour" (the figure twelve) | The home page's tour list | Home page on origin/main, section id="tour", heading "Twelve questions to ask on a tour". It has exactly twelve questions; a separate block, "Six more that families suggested", is not counted. | same |
| 2 | The questions "cover what the state's record does not" | The four Evanston ALSH records on this page: the fields listed (licensee, license expiry, units, Alzheimer's Special Care Program, latest survey) and the survey reports | The twelve cover the base rate and what is billed on top, care-level assessment and price changes, overnight staffing ratio, staff turnover, what happens when needs exceed care, private funds running out, medication management, the director's tenure, the last state survey, a 2am fall, notice of rate increases, and an unannounced mealtime visit. Only one, "What was your last state survey, and may I see it?", is about something on the record, and the home page adds "You can also look it up yourself." The others are about things the page itself says the record lacks ("Prices are not on the state's record"), or about fields the record does not have. The sentence says the questions go beyond the record. It does not say they are complete. | same |
| 3 | Instruction "Before you visit any of them" | All four establishments, Highlands at Westminster Place included | The home page's tour section is general, for any community. Its link for Westminster Place is labelled "Visiting Westminster Place in Evanston, where I work?", so the employment is disclosed where the reader lands. | same |
| 4 | Link /#tour | n/a | The anchor exists on origin/main (_dist/index.html, id="tour") | same |
| 5 | Quotation (unchanged body): "This is a state licensure program with no federal oversight, as the residents in both assisted living and memory care areas are private pay through an establishment contract." | The Illinois ALSH licensing program | IDPH Alzheimer's plan, "Assisted Living Facilities" (the Division of Assisted Living's ALSH establishments, Illinois) | same; FOUND word for word |

Required corrections: none.

## Recommended additions

1. Three of the four establishments show an Alzheimer's Special Care Program, and this page is titled for memory care. The twelve home-page questions include none about a dementia program. The guide that is already linked, memory care in Illinois assisted living (/guides/illinois-memory-care-assisted-living/), has a section "Questions to ask on a memory care tour" on origin/main, which includes "May we see the description of your dementia program that you disclosed to the state?". After the new sentence, add one like this: "If your parent needs memory care, the three with an Alzheimer's Special Care Program can also be asked the questions in <a href="/guides/illinois-memory-care-assisted-living/">memory care in Illinois assisted living</a>, including for the description of their dementia program that Illinois requires them to disclose to the state."
   Source sentence and scope (IDPH, State of Illinois Alzheimer's Disease Plan 2026–2029, heading "Quality Care Measures"; Illinois, licensed residential care settings that provide specialized dementia care, which covers the three establishments with the program and not Highlands at Westminster Place): "Illinois has an Alzheimer's Disease and Related Dementias Special Care Disclosure Act that requires licensed residential care settings that provide specialized care to individuals with dementia to disclose information about their program to the state agency responsible for licensing of that setting, as outlined in the act."

Reader: agent in cse_014eaiSbEBdSLwMaLHKhbv9o

Quotations checked: 1. Claims scope-checked: 5. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSbEBdSLwMaLHKhbv9o

## Reader check 2026-12-17

Checked commit 73fc79d on claude/licensed-list-memory-care in a clean clone at /tmp/reader-licensed-assisted-living-evanston-idph-list. No repository file was changed. The commit adds two sentences, in build-guides.py and in the built page. Quotecheck: 1/1 FOUND (the unchanged Alzheimer's plan quotation), 4 cited pages, 0 unreadable. The new sentences contain no quotation. I read both Trulee Evanston records on the IDPH Facility Lookup myself today, through the lookup's own data calls (fetchFields and getLicenseResult) for record ids a1w3d000000Io73AAC and a1wcs00000SbtmzAAB. On origin/main, the memory care guide and its "Questions to ask on a memory care tour" section both exist.

- "Trulee Evanston appears twice on the lookup, each time with a different licensee, as can happen after a change of ownership. Its row above gives the record with the most recent license start date." Source: IDPH Facility Lookup, ALSH type, 1815 Norwood Court, Evanston, read 17 Dec 2026. Record 1 has status "Inactive - CHOW", name on the license "TRULEE EVANSTON", and its latest license is effective 02/25/2026 and expires 02/24/2027. Record 2 has status "Active", the license name "Evanston Opco 1 LLC", and a license with status "Probationary", effective 11/01/2026 and expiring 02/28/2027, with 0 regular, 127 floating and 33 Alzheimer units. The two licensees differ. The record's own status, CHOW, means change of ownership, so the hedged "as can happen" is accurate. The row on the page (Evanston Opco 1 LLC, expires February 28, 2027, 0/127/33) is the record with the later start date, 11/01/2026. Same scope: the same establishment, the same lookup and facility type, Illinois. Note for the owner, not a correction: the license the row uses has the status "Probationary", which the page still does not name. A family that follows this sentence to the lookup will see it.
- "For an establishment whose record shows an Alzheimer's Special Care Program, the memory care guide has its own questions to ask on a memory care tour." Source: origin/main /guides/illinois-memory-care-assisted-living/, heading "Questions to ask on a memory care tour" ("Each of these follows from a rule above…", which includes "May we see the description of your dementia program that you disclosed to the state?"). Behind that guide is the IDPH Alzheimer's plan 2026–2029, "Quality Care Measures": "Illinois has an Alzheimer's Disease and Related Dementias Special Care Disclosure Act that requires licensed residential care settings that provide specialized care to individuals with dementia to disclose information about their program to the state agency responsible for licensing of that setting, as outlined in the act." Same scope: the sentence is limited to the establishments whose record shows the program (Mather Evanston (The), Three Crowns Park and Trulee Evanston, and not Highlands at Westminster Place), which are the Illinois licensed settings that provide dementia care. The link exists on main. This applies the earlier recommended addition.

Corrections verified
Reader: agent in cse_014eaiSbEBdSLwMaLHKhbv9o
