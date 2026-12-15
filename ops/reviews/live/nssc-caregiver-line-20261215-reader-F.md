# nssc-caregiver-line-20261215, reader F (commit 2e0feb2; evanston-respite-care, evanston-who-to-call, illinois-who-to-call, illinois-family-caregiver-support-program)

Branch claude/nssc-caregiver-line-20261215 at 2e0feb2, cloned to /tmp/reader-nssc. Nothing in the repository was changed.

quotecheck.py results:
- evanston-respite-care: 3/3 FOUND, 14 cited pages, 0 unreadable
- evanston-who-to-call: 16/16 FOUND, 21 cited pages, 0 unreadable
- illinois-who-to-call: 8/8 FOUND (and 1 short term), 15 cited pages, 0 unreadable
- illinois-family-caregiver-support-program: 12/12 FOUND (and 3 short terms), 6 cited pages, 0 unreadable

There are no NEAR MATCH or NOT FOUND results. The sentences this commit adds carry no quotation marks, so the checker does not test them. I read the new source myself: https://www.nssc.org/programs/caregiver-support/ (read 15 Dec 2026). Curl got a Cloudflare 403. WebFetch read the page, but only as a model's extract, so the source sentences below are that extract and not a raw copy of the page.

The source sentences behind the new text, from https://www.nssc.org/programs/caregiver-support/:
- Intro: "...please contact our Caregiver Support line at 847.784.6041..."
- Under "Respite": "To learn more, email caregiversupport@nssc.org or call 847.784.6041."
- Under "Respite for the Caregiver": "For a much-needed break or in the event of a family emergency when there is no back-up family support, respite service may be arranged. Respite can be in-home assistance, adult day service for people living with memory loss, or a brief stay in a nursing facility."
- Same section: "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible to receive respite services". Then "Eligibility requirements:"
  - "Must be age 60 or older or has a diagnosis of dementia or other degenerative condition"
  - "Must reside with family caregiver or receives significant care from a family member"
  - "Must reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield"
  - "There is some indication of caregiver stress"
  - "Must be open to a NSSC care coordinator and have had a comprehensive care coordination assessment in the past 12 months"
- List of services: supportive counseling, education and workshops, support groups, respite, "Financial assistance".
- The page gives no cost or fee for respite. The only service area it states is the one in the respite requirements.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Caregiver Support line 847-784-6041 and caregiversupport@nssc.org (all four guides and the printable) | NSSC's own line, for an Evanston family caregiver | The center's own line (intro; "Respite") | same |
| 2 | Respite is "help at home, adult day service for people living with memory loss, or a brief stay in a nursing facility" (respite-care, answer and body; family-caregiver-support-program) | NSSC respite | NSSC respite ("Respite for the Caregiver") | same |
| 3 | Respite comes alongside counseling, support groups, caregiver education and financial assistance (respite-care) | NSSC services | NSSC services list | same |
| 4 | "the center's caregiver page offers respite, counseling, support groups and caregiver education, and lists who qualifies for its respite" (evanston-who-to-call) | NSSC | NSSC | same |
| 5 | "For its respite, the page lists these requirements: ..." (respite-care; family-caregiver-support-program) | Any family caregiver, as long as the five listed conditions are met | The primary caregiver of an older adult who has physical and/or cognitive limitations ("Respite for the Caregiver", the sentence that introduces "Eligibility requirements:") | SCOPE DEFECT (person): leaves out the primary-caregiver condition and the limitations condition. See correction 1. |
| 6 | Fifth requirement: "the family is open to working with a center care coordinator and has had a comprehensive care coordination assessment in the past 12 months" | the family | A "Must ..." bullet. Like the other "Must" bullets, its subject is the person cared for ("Eligibility requirements:") | SCOPE DEFECT (person): moves the condition from the person cared for to the family. See correction 2. |
| 7 | Age 60+ or dementia/degenerative condition; lives with or gets significant care from family; lives in Evanston/Maine/New Trier/Niles/Northfield; some sign of caregiver stress | the person cared for; caregiver stress | same bullets | same |
| 8 | "the first call is North Shore Senior Center's Caregiver Support line" / "In Evanston, start with ..." | Evanston family caregiver | NSSC respite covers Evanston (residence bullet) | same (the guide's own advice; the source supports it for Evanston) |
| 9 | "the center told this guide on 15 December 2026 that the guide's line about its resource center was not accurate" (four guides; "without yet saying which part" dropped) | the guide's record | the guide's own record, not a web source | same (cannot be checked against a page; the claim is no wider than before) |
| 10 | State list: Niles office 847-864-3721 (Evanston & Niles Twps), Northfield 847-784-6000 (Maine, New Trier & Northfield Twps), AgeOptions 708-383-0258 (all suburban Cook), CDFSS 312-744-4016 (Chicago) | as the list gives them | crc2.html "Region 13 - Suburban Chicago" (checker prints the context) | same |
| 11 | Printable lead: "(the caregiver row on its page and the state's list, 15 Dec 2026)"; row note "The center's own line: respite, counseling, groups." | the caregiver row | nssc page and crc2, both read 15 Dec | same |
| 12 | Sourcing page: nssc.org is cited "for its own programs and contacts" | own programs | the page as cited | same |

Links (d): the new links are tel:+18477846041 (evanston-respite-care, evanston-who-to-call, illinois-who-to-call) and the nssc source link (all four). The internal links in the changed paragraphs and /downloads/evanston-who-to-call.pdf exist on origin/main. Costs (e): neither the guides nor the source give a cost for NSSC respite, so they agree.

## Required corrections

1. In evanston-respite-care ("Start with the Caregiver Resource Center") and illinois-family-caregiver-support-program ("How to start"), replace "For its respite, the page lists these requirements:" with "The page offers its respite to the primary caregiver of an older adult who has physical or cognitive limitations, and lists these requirements:".
   Source ("Respite for the Caregiver"): "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible to receive respite services".
2. In the same two sentences, replace "and the family is open to working with a center care coordinator and has had a comprehensive care coordination assessment in the past 12 months" with "and is open to a center care coordinator and has had a comprehensive care coordination assessment in the past 12 months". The subject is then the person cared for, as in the source's other "Must" bullets.
   Source: "Must be open to a NSSC care coordinator and have had a comprehensive care coordination assessment in the past 12 months".

## Recommended additions (Improve; not a bar to publish-ready)

- evanston-respite-care, "If the caregiver is suddenly sick or in the hospital": the center's respite covers a family emergency too. Source ("Respite for the Caregiver", NSSC respite, eligible primary caregivers): "For a much-needed break or in the event of a family emergency when there is no back-up family support, respite service may be arranged."
- evanston-respite-care: the heading "Start with the Caregiver Resource Center" now sits over the NSSC paragraph. The NSSC page does not call its Caregiver Support line the Caregiver Resource Center, and the center has said the guide's resource-center line was not accurate. Consider a heading that does not equate the two, for example "Start with North Shore Senior Center's Caregiver Support line".
- Evenings and weekends (evanston-respite-care): the page says caregiver specialists can meet after hours and on weekends by appointment. The extract gave this only as a paraphrase, so a later session must copy the exact sentence before using it.

Quotations checked: 39. Claims scope-checked: 12. Scope defects: 2. Corrections required: 2.

## Reader check 2026-12-15

- "In Evanston, start with North Shore Senior Center's own Caregiver Support line, 847-784-6041, or caregiversupport@nssc.org; the center's caregiver page offers respite, counseling, support groups and caregiver education, and lists who qualifies for its respite." (evanston-who-to-call)
  - Source: nssc.org caregiver-support, intro: "contact our Caregiver Support line at 847.784.6041"; "Respite": "To learn more, email caregiversupport@nssc.org or call 847.784.6041."
  - Result: same scope.
- The answer of evanston-respite-care: "the first call is North Shore Senior Center's Caregiver Support line, 847-784-6041 ... describes its respite as help at home, adult day service for people living with memory loss, or a brief stay in a nursing facility, and lists who qualifies".
  - Source ("Respite for the Caregiver"): "Respite can be in-home assistance, adult day service for people living with memory loss, or a brief stay in a nursing facility."
  - Result: same scope.
- The NSSC paragraph in evanston-respite-care and in illinois-family-caregiver-support-program, "For its respite, the page lists these requirements: ... and the family is open to working with a center care coordinator and has had a comprehensive care coordination assessment in the past 12 months."
  - Source ("Respite for the Caregiver"): "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible to receive respite services" and "Must be open to a NSSC care coordinator and have had a comprehensive care coordination assessment in the past 12 months".
  - Still wrong: the primary-caregiver and limitations scope is missing, and the last condition is moved to "the family". See corrections 1 and 2.
- illinois-who-to-call: "North Shore Senior Center told this guide on 15 December 2026 that the guide's line about its resource center was not accurate; its own caregiver page gives its Caregiver Support line, 847-784-6041, and caregiversupport@nssc.org."
  - Source: as above.
  - Result: same scope.
- illinois-family-caregiver-support-program: "... was not accurate; the Caregiver Support line above is the one the center itself gives."
  - Source: as above.
  - Result: same scope.
- The four guides: the state-list sentences for the Niles office, the Northfield office and AgeOptions, and the drop of "without yet saying which part".
  - Source: crc2.html "Region 13 - Suburban Chicago", all three FOUND by the checker.
  - Result: same scope.
- Printable lead line "(the caregiver row on its page and the state's list, 15 Dec 2026)" and the row "North Shore Senior Center – Caregiver Support 847-784-6041 ... State list: Northfield office 847-784-6000; Niles 847-864-3721 ...; AgeOptions 708-383-0258."
  - Source: nssc page and crc2.
  - Result: same scope.

Verdict: publish-ready after corrections. The respite requirements leave out the page's own scope, the primary caregiver of an older adult with physical or cognitive limitations, and they move the care-coordinator condition to "the family". Both are two-phrase fixes, made in evanston-respite-care and in illinois-family-caregiver-support-program.

Reopened: NSSC respite requirements in evanston-respite-care and illinois-family-caregiver-support-program omit "primary caregiver of an older adult who has physical and/or cognitive limitations" and attribute the care-coordinator/assessment condition to "the family" instead of the person cared for
Reader: agent in cse_014eaiScQ8CXghycCydvKkh2
