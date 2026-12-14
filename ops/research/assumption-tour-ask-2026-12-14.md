# Assumption 3 tested: "A family asks an independent guide for a tour of one community" (14 Dec 2026)

ESCG worker, session cse_014eaiSefyzCP6vqeRWXKhWL, lab lens assumptions. Sources were read on 14 Dec 2026 by a research sub-agent. The first source's four figures were then checked again in the page text by this session (curl, HTTP 200).

## What would show it false
Published evidence that families near a decision reach a community through the community's own channels (its web form, its telephone), not through a third party's form. Also our own funnel: form views that never become a request.

## Found
1. Senior Housing News, 12 Feb 2024 (https://seniorhousingnews.com/2024/02/12/senior-living-operators-level-up-sales-to-beat-alarming-trends-in-conversions/), figures from one operator and one consultancy, rechecked in the page text: "85% of all inquiries come from digital/web-based leads"; "88% of all move-ins across the portfolio come from web-based traffic"; Bild & Co. 2023 mystery shops: "53% ... did not get a response from a community within two hours following a web inquiry", "a 22% conversion rate for inquiry to tour in 2023".
2. Aline Q3 2025 benchmark (vendor; only a secondary vendor blog's figures, not checked in the PDF): web inquiries convert to tours at 57-64%, against 26-37% for paid lead aggregators.
3. Paid referral sites (Boston Globe 16 May 2024, Forbes 3 Jul 2024, from search summaries only): the family pays nothing, the community pays the site, and phone advisers push the tour.
4. Not found: any published share of tours that an independent, non-commercial content site arranged, and any senior-living test of the incentives on a form.

## Our own evidence (ops/cloud.json daily rows, 22 Nov to 13 Dec)
3 genuine tour-form views and 4 assessment starts, 0 requests. All 3 form views came on 8 Dec from two visitors who arrived directly.

## Decision: CHANGED (in part)
No source shows families asking a third party that is neither the community nor a paid referral service to arrange a tour. They use the community's own web form or phone, or a paid adviser who calls them. Our tour form sits between these two: it is not the community's own page, and nobody calls back as an adviser would. Two views and no request is consistent with that, but the number is far too small to prove it.

## What changes from tomorrow
- The tour form, its fields, the phone number and how Westminster Place is presented are the owner's, so no change is proposed here.
- Lens question for conversion: "What does a family get, at the moment it is asked, that it would not get from the community's own page? Read the form's surrounding page as a family would, against the community's own contact page." This goes into PJ05's next read (28 Dec) and is not a new project.
- Measure kept: tour-form views to requests, read monthly. Once 10 genuine form views have produced no request, this becomes a lettered question for the owner about the ask itself, not about the fields.

## Same day, lens conversion: the ask on this site beside the community's own page (read 14 Dec 2026)
- This site's form (/?tour=form#plan-visit, rendered in headless Chromium): first and last name required, phone or email (at least one), interest, consent box. The text before it says the guide's owner reads it himself, may pass it on with consent, and "this form doesn't book anything". Nothing is offered in return. After a send, the confirmation (app.js on main) says the request was recorded, is not an appointment and is not a promise of a tour.
- The community's own page (presbyterianliving.org/our-locations/westminster-place/, rendered the same way): contact forms that require name, phone and email, interest, preferred contact method and an opt-in, plus a "Download Our Guide!" offer.
- Reading: a family asks less of itself here (one way to be reached) but is told less about what happens next, and gets nothing to take away. The text before the form and everything about Westminster Place are the owner's, so nothing is proposed there. The one change open to the worker is after the ask: ACQ-1022 (review PR from 12:00Z) adds the tour checklist and the visit questions to the confirmation.
