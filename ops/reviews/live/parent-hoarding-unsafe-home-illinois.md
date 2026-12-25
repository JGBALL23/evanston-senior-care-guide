# parent-hoarding-unsafe-home-illinois: live correction (24 Dec 2026)

Correction applied: commit 61df90a on claude/accuracy-20261224, 24 Dec 2026, ESCG worker cse_014eaiSaX5778zpeDRK667vo (ACQ-1609).

## Reader check 2026-12-24

Independent reader, clone of claude/accuracy-20261224 at 61df90a. quotecheck: 20 quotations, 20 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 5 cited pages, 0 unreadable. I also fetched https://www.metrofamily.org/aps/ (HTTP 200) and the task force PDF (HTTP 200) myself.

- "For Adult Protective Services it names Metropolitan Family Services, with its APS line, 312-986-4332, and its Skokie office at 847-425-7500." Source: Hoarding Task Force Guide 2024 (PDF), under "To refer to Adult Protective Services call:": "Metropolitan Family Services, APS Hotline - 312-986-4332 (Monday-Friday, 8:30am-5pm) / Skokie Office - 847-425-7500 / Covers ... Skokie, and Evanston". Same scope: both numbers are attributed to the 2024 task force guide, and the 8:30am hours are rightly dropped from this sentence.
- "Metropolitan Family Services' own APS page, read on 24 December 2026, says it takes reports for adults living in "the City of Evanston and Niles Township" and gives the hours of that line for them as "M-F 9 am to 5 pm"." Source: metrofamily.org/aps/, under "Abuse, Neglect and Exploitation, and Self-Neglect Can Happen to Anyone.": "Metropolitan Family Services responds to reports of abuse, neglect and exploitation, and self-neglect of adults age 60 years or older and adults with a disability ages 18-59 living in the City of Evanston and Niles Township and the South Side of Chicago."; under "WHERE DO YOU CALL?": "City of Evanston and Niles Township 312-986-4332 (M-F 9 am to 5 pm) City of Chicago 312-986-4332 (M-F 8:30 am to 5 pm)". Both quotations are exact, and the hours are correctly limited to the Evanston and Niles Township line (place scope same). SCOPE DEFECT (person): the source covers only adults aged 60 or older and adults aged 18 to 59 with a disability, but the guide says "adults" with no age limit in this sentence. Corrected sentence: "Metropolitan Family Services' own APS page, read on 24 December 2026, says it takes reports for adults aged 60 or older, and adults aged 18 to 59 with a disability, living in "the City of Evanston and Niles Township", and gives the hours of that line for them as "M-F 9 am to 5 pm"."
- "Outside those hours the state's 24-hour hotline below is the number." Source: metrofamily.org/aps/, under "WHERE DO YOU CALL?": "Illinois Department on Aging Statewide 24/7 1-866-800-1409". Same scope (statewide, the same eligible adults).
- Sources list: the new entry "Metropolitan Family Services — Adult Protective Services" links to https://www.metrofamily.org/aps/, which resolves (HTTP 200) and is the page quoted. Same scope.
- Fine print: "Every figure on this page was read from the source listed above on 16 December 2026, except the hours of Metropolitan Family Services' APS line, read from its own APS page on 24 December 2026." This matches the commit: only the hours came from the new page. Same scope.
- Outside the page text: the commit also adds a 2,872-line CA certificate bundle, .ilga-bundle.pem, at the repository root. It is unrelated to this guide, and the commit message does not mention it. This is not a page defect, but the packager should know about it.

Quotations checked: 2. Claims scope-checked: 6. Scope defects: 1. Corrections required: 1.
Reopened: the Metropolitan Family Services sentence says the agency takes reports for "adults" in Evanston and Niles Township, but its page limits this to adults aged 60 or older and adults aged 18 to 59 with a disability; add that age scope to the same sentence (corrected sentence above).

Reader: agent in cse_014eaiSaX5778zpeDRK667vo

Correction applied: commit 4e5c3c4 on claude/accuracy-20261224, 24 Dec 2026, cse_014eaiSaX5778zpeDRK667vo (the reopened sentence; the stray .ilga-bundle.pem removed).

## Reader check 2026-12-24

Independent reader, clone of claude/accuracy-20261224 at 4e5c3c4. quotecheck: 20 quotations, 20 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 5 cited pages, 0 unreadable. I fetched https://www.metrofamily.org/aps/ myself (HTTP 200); the text below matches what it serves today.

- "Metropolitan Family Services' own APS page, read on 24 December 2026, says it takes reports for adults aged 60 or older, and adults aged 18 to 59 with a disability, living in "the City of Evanston and Niles Township", and gives the hours of that line for them as "M-F 9 am to 5 pm"." Source: metrofamily.org/aps/, under "Abuse, Neglect and Exploitation, and Self-Neglect Can Happen to Anyone.": "Metropolitan Family Services responds to reports of abuse, neglect and exploitation, and self-neglect of adults age 60 years or older and adults with a disability ages 18-59 living in the City of Evanston and Niles Township and the South Side of Chicago."; under "WHERE DO YOU CALL?": "City of Evanston and Niles Township 312-986-4332 (M-F 9 am to 5 pm)". Same scope: the person scope (60 or older; 18 to 59 with a disability) now appears in the same sentence, the place scope is Evanston and Niles Township, and the hours are those of that line, not the Chicago line (8:30 am). Both quotations are exact. The build-guides.py source and the _dist page carry the same wording. The sentences around it are unchanged, and the Sources link (https://www.metrofamily.org/aps/) is unchanged and resolves.
- Outside the page text: .ilga-bundle.pem has been removed from the branch. The only .pem left in the tree, certs/sectigo-public-server-authentication-ca-ov-r40.pem, is also on main, so this branch did not add it.

Corrections verified

Reader: agent in cse_014eaiSaX5778zpeDRK667vo


## Re-check of unmatched passages, 25 Dec 2026 (ACQ-1712, run cse_014eaiSbxmxWMLXFaE9SWfQM)
Main 1454eb4. Each passage the supervising session's check of 25 Dec did not match, re-read today at its cited source with ops/quotecheck.py (ILGA reachable from this environment):
- "Hoarding can fall under the self-neglect category only when the hoarding behavior and situation meets the threshold in which the person is endangered" (both places): stands word for word, 25 Dec 2026, in the Department on Aging's self-neglect brochure, https://ilaging.illinois.gov/content/dam/soi/en/web/aging/engage/documents/engage2change-self-neglect-brochure.pdf. No change.
- "problems such as homelessness, alcoholism, substance abuse or hoarding do not in and of themselves rise to the danger levels that would allow for APS to intervene.": stands word for word, 25 Dec 2026, in the same brochure. No change.
Result: holds; nothing on this page changes. The earlier misses were the checker's (PDF text and a page it could not reach), not the sources'.
