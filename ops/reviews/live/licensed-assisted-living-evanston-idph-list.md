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
