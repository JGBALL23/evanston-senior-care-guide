# F35. The librarian's reference interview, applied to a family that asks only about cost (2 Dec 2026)

## Source
Read 2 Dec 2026: ALA Reference & User Services Association, "Guidelines for Behavioral Performance of Reference and Information Service Providers 2023" (PDF linked from ala.org/rusa/resources/guidelines/guidelinesbehavioral), sections 1 to 6 and Appendix A read in full.

## The idea
People "seldom start and end interactions with the same inquiry": they ask what they think can be answered or what they are comfortable saying to a stranger (section 3). The librarian listens to the whole need, uses open and closed questions, restates the question and asks for confirmation (3.3 to 3.5), avoids jargon (2.6) and judgment (3.8), explains the sources chosen (4.6), checks whether the results meet the need (4.7), and before closing confirms the need was met, refers to community resources, and says plainly when a question is beyond scope (6.1, 6.3, 6.5).

## Us today
- /guides/does-medicare-pay-for-senior-care/ holds 781 of the site's impressions in the Search Console read of 25 Nov 2026 (26 Oct-22 Nov), 0 clicks, average position 32.5; dozens of queries ask only "does Medicare pay for assisted living".
- The page answers the first question at once (short answer) and already restates the bigger one ("Knowing what Medicare covers is a different question from knowing what kind of care your parent actually needs") with the six-question assessment, which is the open-question step 3.4 describes.
- The question behind the question for most of these arrivals, how the family will pay, is answered in "So who does pay for assisted living?", the seventh of eleven sections (main _dist, 2 Dec 2026).

## The gap
Section 3 says the first question is rarely the real one; our page answers the first and makes the reader scroll past five sections to reach the likely real one. The tour checklist and tour ask sit at the end of that same section, so the reader who wants it most reaches the tour path last.

## One test
One plain line under the short answer: "If the real question is how your family will pay for assisted living, skip to who does pay", linking to an id on that section. Built and checked on a phone on 2 Dec 2026 (the link sits on the first iPhone 13 screen; the click lands on the heading); every suite passed except one: check-guides.js "no other guide gives a section an id" (only the independent living guide may). Metric when shipped: tour-checklist and tour-ask clicks from this guide; kill date 28 days after merge.

## Needs Joseph
Nothing now; the assertion is the supervising session's to widen (it is a test of site behaviour, not a sourced figure, so the worker may not re-pin it).

## Not applied, and why
- The jump line: blocked by the check-guides.js assertion above. The procedure lets the worker re-pin an assertion only for a sourced correction or a figure refresh. Reopens when that assertion allows a section id on this guide; the change is two keys in the guide's dict ("after_answer" and "section_ids") and nothing else.
- Restating the visitor's question back and asking for confirmation (3.5) needs a conversation; the assessment already does the nearest honest version.

Verdict: watch.
