# F678: How a tutoring franchise names its first small step

## Source
Read 4 Dec 2026 (2026-12-04), as a parent on a phone (Playwright, iPhone-sized screen, every non-GET request blocked, no form touched, no slot picked):
- Home page: https://www.mathnasium.com/
- How it works: https://www.mathnasium.com/how-it-works
- FAQ: https://www.mathnasium.com/faq
- A center page near us: https://www.mathnasium.com/math-centers/glenview and its enrollment page https://www.mathnasium.com/math-centers/glenview/enrollment
- The page that center's "Schedule Assessment" button opens (an outside booking page, viewed only): https://www2.apptoto.com/b/mngl_info/?radid=glenview
- (Evanston, Wilmette and Skokie center slugs returned 404; Glenview is the nearest center page found.)

What the pages do, in order:
1. First screen: a center finder ("find a local center"), then the subject line. The free first step appears on the home page three times, always as the same button label, and the same label recurs on the how-it-works page and the center page.
2. The first step has one fixed name everywhere (a free assessment). Right after the button, every page shows the same three numbered steps: the assessment, then a personal plan built from it, then the sessions.
3. The FAQ answers "what happens during the first assessment" in plain steps: meet the child, a short tour of the center, a spoken and a written part, framed as not feeling like a test.
4. The center's button opens a day-and-slot picker that describes the step as a visit to meet the instructors and get the assessment, with the center's phone number if no time suits.
5. Follow-up is described on the enrollment FAQ: the team reaches out personally within one business day to schedule the first visit.

## The idea
The first step is small, free, has one name, and the name is the label of the button the family will press. Everywhere that name appears, the same short numbered list says what happens after it. So the family reads the step's name before arriving, sees the same words on arrival, and already knows the next two steps. Nothing has to be translated between the invitation and the page.

## Us today
- Site home page, read live 4 Dec 2026 (?ref=fb-lf-1215 returns 200, id=assessment present): the button says "Start the 6 questions"; the nav says "Which care fits? 6 questions"; a numbered "How this works" (1 answer 6 questions, about two minutes; 2 see which kind of care fits and why; 3 see what it costs and how people pay). So the page already has the numbered after-steps.
- Post texts in /tmp/loop/ops/growth.json ("ready", type post_text) name the same step five different ways and never by the button: "a free six-question check" (P-JAN-S09-L3), "a free check of six questions about daily life" (P-LF-1215-AS, P-EVSK-1216-AS), "a six-question assessment" (P-PROFILE-WARM), "a two-minute assessment" (P-WARM-DIRECT), "the free check" (P-SIBLINGS-SEPARATE). They describe the after-steps in one prose sentence, not as the list the family will see.
- /tmp/loop/ops/cloud.json metrics.per_tag: fb-wnk-1201, the assessment post, drew 7 genuine visitors and 0 assessment starts; fb-lkf-1129 4 visitors, 0 starts. Families arrive and do not press the first button.
- Referrer drafts in /tmp/loop/ops/proposals/ (e.g. cmss-senior-connections-who-to-call.md) offer the who-to-call sheet, not the assessment; the sheet is itself the small step there and is named consistently.

## The gap
Our page names the step by its button and lists what follows; our posts name it something else and describe it in prose. A reader who clicked for "a free check" lands on "Start the 6 questions" and "Which care fits?" and has to make the connection. With 7 visitors and 0 starts on the best post, the hand-off from post to button is the one place a wording change can be measured.

## One test
- Smallest test: one post, P-LF-1215-AS (Lake Forest, slot Tue 15 Dec), rewritten so it names the step by the button label (Start the 6 questions) and gives the same three numbered steps the page shows. Everything else unchanged: venue, date, tag fb-lf-1215, disclosure, link last. Text in /tmp/loop/ops/proposals/F678-name-the-button.md.
- Comparison: P-EVSK-1216-AS (tag fb-evsk-1209a, 9 Dec) stays in the old prose form; baseline fb-wnk-1201 (7 visitors, 0 starts).
- Metric: assessment_starts / genuine_visitors for fb-lf-1215 over 14 days (cloud.json per_tag).
- Kill date: 29 Dec 2026. Keep the form for the next assessment post if fb-lf-1215 has at least 1 start from at least 3 visitors; drop it if it has 3+ visitors and 0 starts; with fewer than 3 visitors, record "no read" and do not decide on it.

## Needs Joseph
Nothing. Same post, same slot, same disclosure; wording only.

## Not applied, and why
- A center-finder or location step first: we have one guide and no locations to pick.
- Booking a time slot, a phone number on the step, "we reach out within one business day": our first step collects no contact details by design; follow-up promises belong to the tour form, which is out of bounds here.
- Reframing referrer emails around the assessment: their small step (the printed sheet) is already one consistently named thing; changing the offer would confound the running subject-line test (F574).
- Renaming the site's own labels so nav, button and heading match: a site change, larger than a one-post test; revisit only if the test reads positive.
- Testimonials, results percentages, membership terms: not part of the first-step question; nothing about money.
