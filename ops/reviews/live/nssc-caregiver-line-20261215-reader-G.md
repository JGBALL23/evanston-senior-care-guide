# nssc-caregiver-line-20261215, reader G (commit 6df3a1d; evanston-respite-care, illinois-family-caregiver-support-program)

Branch claude/nssc-caregiver-line-20261215 at 6df3a1d, cloned to /tmp/reader-nssc2. Nothing in the repository was changed, committed or pushed.

quotecheck.py results:
- evanston-respite-care: 3/3 FOUND, 14 cited pages, 0 unreadable
- illinois-family-caregiver-support-program: 12/12 FOUND (and 3 short terms, 0 not found), 6 cited pages, 0 unreadable

There are no NEAR MATCH or NOT FOUND results. The sentences this commit changes carry no quotation marks, so the checker does not test them. I read their source myself: https://www.nssc.org/programs/caregiver-support/, fetched raw with curl on 15 Dec 2026 (HTTP 200; this time it was not blocked). The source sentences below are copied from that raw page.

Source sentences, https://www.nssc.org/programs/caregiver-support/:
- Intro: "Caregiver specialists can be available after hours and on weekends by appointment only. For more information about any of our caregiver resources, please contact our Caregiver Support line at 847.784.6041 or caregiversupport@nssc.org ."
- Under "Respite for the Caregiver": "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible to receive respite services—temporary relief from your caregiver responsibilities. For a much needed break or in the event of a family emergency when there is no back-up family support, respite service may be arranged. Respite can be in-home assistance, adult day service for people living with memory loss, or a brief stay in a nursing facility."
- "Eligibility requirements:" "Must be age 60 or older or has a diagnosis of dementia or other degenerative condition" / "Must reside with family caregiver or receives significant care from a family member" / "Must reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield" / "There is some indication of caregiver stress" / "Must be open to a NSSC care coordinator and have had a comprehensive care coordination assessment in the past 12 months"
- Then: "To learn more, email caregiversupport@nssc.org or call 847.784.6041 . You can also complete this assessment form ."

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "The page offers its respite to the primary caregiver of an older adult who has physical or cognitive limitations" (both pages) | NSSC respite; the primary caregiver of an older adult with physical or cognitive limitations | Same ("Respite for the Caregiver": "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible") | same |
| 2 | Requirement: 60 or older, or dementia or another degenerative condition | person cared for | person cared for ("Eligibility requirements:") | same |
| 3 | Requirement: lives with the family caregiver or gets significant care from a family member | person cared for | person cared for (same list) | same |
| 4 | Requirement: lives in Evanston or Maine, New Trier, Niles or Northfield Township | person cared for; place | same list, same places | same |
| 5 | Requirement: some sign of caregiver stress | caregiver | "There is some indication of caregiver stress" | same |
| 6 | Requirement: "the person cared for is open to a center care coordinator and has had a comprehensive care coordination assessment in the past 12 months" | person cared for; 12 months | "Must" bullet, same subject as the other "Must" bullets; 12 months | same (correction 2 of reader F made) |
| 7 | "respite may also be arranged in a family emergency when there is no back-up family support" (evanston-respite-care) | NSSC respite, following the eligibility paragraph | "Respite for the Caregiver", eligible primary caregivers | same |
| 8 | "its caregiver specialists can be available after hours and on weekends, by appointment only" (evanston-respite-care) | NSSC caregiver specialists generally, not respite itself | Intro, all the center's caregiver resources | same (the guide does not say respite itself runs after hours) |
| 9 | Heading "Start with North Shore Senior Center and the state's resource centers" (evanston-respite-care) | section holds the NSSC paragraph and the state list | NSSC page and crc2.html "Region 13 - Suburban Chicago" | same (no longer equates the NSSC line with the Caregiver Resource Center) |
| 10 | Respite as help at home, adult day service for people living with memory loss, or a brief stay in a nursing facility (unchanged context of the changed sentence) | NSSC respite | "Respite for the Caregiver" | same |
| 11 | Caregiver Support line 847-784-6041, caregiversupport@nssc.org | NSSC's own line | Intro and "Respite for the Caregiver" | same |
| 12 | State-list quotations (Evanston & Niles Townships; Maine, New Trier & Northfield Townships; All of Suburban Cook County) | as listed | crc2.html "Region 13 - Suburban Chicago" (FOUND) | same |

Links (d): the changed paragraphs carry tel:+18477846041 (matches 847.784.6041 on the page) and cite https://www.nssc.org/programs/caregiver-support/ (reads, HTTP 200). Both guide pages exist on origin/main. The old heading "Start with the Caregiver Resource Center" is not used as an anchor anywhere in the repository, so the rename breaks no link.

Figures and dates (c): 847-784-6041, 60 or older, 12 months, and the five townships match the page as it reads today (15 Dec 2026).

Advice (e): call 847-784-6041 or email caregiversupport@nssc.org; the page gives no cost or fee for respite, and the guide gives none. Right for an Evanston family caregiver.

## Required corrections

None.

## Recommended additions (Improve; not a bar to publish-ready)

- evanston-respite-care and illinois-family-caregiver-support-program, NSSC paragraph: the page also offers a form to start without a call. Source ("Respite for the Caregiver", NSSC respite applicants): "To learn more, email caregiversupport@nssc.org or call 847.784.6041 . You can also complete this assessment form ." A later session should check where the form link points before adding it.

Quotations checked: 15. Claims scope-checked: 12. Scope defects: 0. Corrections required: 0.

## Reader check 2026-12-15

- evanston-respite-care and illinois-family-caregiver-support-program: "The page offers its respite to the primary caregiver of an older adult who has physical or cognitive limitations, and lists these requirements: ..." Source ("Respite for the Caregiver"): "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible to receive respite services". Same scope.
- Same sentence, last requirement: "and the person cared for is open to a center care coordinator and has had a comprehensive care coordination assessment in the past 12 months." Source ("Eligibility requirements:"): "Must be open to a NSSC care coordinator and have had a comprehensive care coordination assessment in the past 12 months". Same scope.
- evanston-respite-care: "The same page says respite may also be arranged in a family emergency when there is no back-up family support, and that its caregiver specialists can be available after hours and on weekends, by appointment only." Source ("Respite for the Caregiver"): "For a much needed break or in the event of a family emergency when there is no back-up family support, respite service may be arranged."; intro: "Caregiver specialists can be available after hours and on weekends by appointment only." Same scope.
- evanston-respite-care heading: "Start with North Shore Senior Center and the state's resource centers". Sources: NSSC caregiver-support page and crc2.html "Region 13 - Suburban Chicago". Same scope.

Verdict: publish-ready
Corrections verified
Reader: agent in cse_014eaiScQ8CXghycCydvKkh2
