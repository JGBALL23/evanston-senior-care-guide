# F779 Oak Street Health: reaching older adults and families before a first visit (4 Dec 2026)

## Source
All read 4 Dec 2026 with curl (plain request, pages answered 200); text taken from the served HTML.
- Home page, https://www.oakstreethealth.com/ (events line, "Become a Patient", the FAQ block).
- Events, https://www.oakstreethealth.com/events (event-type filter list; the event results themselves load by script for a ZIP code and were not read).
- Become a Patient, https://www.oakstreethealth.com/book-appointment (the three-step path and what happens next).
- Insurance agents, https://www.oakstreethealth.com/insurance-agents (the referrer path).
- About us, https://www.oakstreethealth.com/about-us.
- Not read: the clinic list for Illinois and Chicago (https://www.oakstreethealth.com/locations/illinois, /locations/chicago-il) renders by script; the served HTML has no clinic names, so whether any center serves Evanston or the North Shore was not established.

## The idea
Oak Street meets older adults before they are patients in three ways. (1) Events at its own centers, open to anyone: the filter lists bingo, chair yoga, coffee socials, Medicare education, "Meet the Provider", "Center Tour", "Tabling" and a warming center, and the home page says you do not need to be a patient to attend. (2) A low-commitment answer to "I am not sure yet": its FAQ says you may visit before you decide. (3) A first-visit path in three numbered steps that ends with a stated next contact: once booked, "we'll call you" to confirm insurance, address and date of birth. The home page FAQ also speaks to a family member arranging this for someone else. For referrers (insurance agents) it offers tools to introduce the service to their clients, framed around keeping the client well served. The common thread: a free, social, no-strings reason to come in first, and an exact statement of what happens after the first step.

## Us today
- The tour form already offers "Not sure yet" as an interest, says "this form doesn't book anything", and is optional (/tmp/site/_dist/app.js, INTERESTS and the plan__lead paragraph).
- After sending, the confirmation says "I read every inquiry myself and decide how to follow up" and that it "does not schedule an appointment"; it never says when anyone will hear back (/tmp/site/_dist/app.js, the plan__done paragraph). S01 found the same gap and is waiting for Joseph's response window (/tmp/loop/ops/strategy/README.md index, S01 row; /tmp/loop/ops/strategy/S01-value-of-asking-for-a-tour.md: "Joseph states a response window").
- The no-strings first step exists online: the six-question assessment asks for nothing and the tour checklist PDF needs no sign-up (/tmp/site/_dist/guides/independent-living-evanston/index.html, "Two ways to go from here").
- Referrer tools exist: ready first emails offer printables (planner PDF, who-to-call PDF) to move managers and others, e.g. Joy of Downsizing, Parse Home (/tmp/loop/ops/growth.json, ready list, tags em-1210j, em-1210p; /tmp/site/_dist/downloads/).
- Outreach already targets the places where older adults gather (Skokie Park District Active Adults, North Suburban YMCA, Patty Turner Center, North Shore Senior Center) (/tmp/loop/ops/growth.json, ready list).
- About 25 cold first emails since 17 Nov with no human reply, about 5 search clicks in 28 days, no tour request (task brief, 4 Dec 2026).

## The gap
1. No in-person, no-strings presence. Oak Street's main local reach is people physically in a room for something free and social; the guide reaches no one in person. That is Joseph's to give (his voice, his time), not something the loop can do.
2. No stated next contact after the tour form. Oak Street says who calls and what they confirm; ours says only that someone will decide. Same gap as S01, still blocked on Joseph's window.
3. Referrer tools and "not sure yet" handling: we already do this.

## Proposed change
None fits today. The one change this source argues for is the S01 one, and it needs a fact only Joseph can give. Prepared, to apply the day he gives it (file /tmp/site/app.js, the confirmation paragraph, about line 1137; live build /tmp/site/_dist/app.js):
- Old text: `I read every
            inquiry myself and decide how to follow up.`
- New text: `I read every
            inquiry myself and reply by [JOSEPH'S WINDOW, e.g. "the end of the next working day"], to say whether I have passed it on.`
Source sentence behind the pattern (not a factual claim on our page): Oak Street's Become a Patient page, step 3, "Once booked, we'll call you to confirm your Medicare insurance, address, and date of birth."

## One test
Metric: tour-form submissions per tour-form view, the 30 form views after the window is stated against the views before it (PJ05 counts form views from 5 Dec). Kill date 31 Mar 2027: if 30 views after the change bring no submission, the stated window was not what held families back.

## Needs Joseph
A reply window he can keep for a tour inquiry (one line). Separately, if he ever wants the in-person route: whether he would give a free, non-sales talk at a library or senior center (his voice and time).

## Not applied, and why
- Hosting events, tabling, "center tours": needs a place, time and Joseph in person; no spending, the loop does not appear in public.
- Insurance-agent referral partnerships and "help retain your clients" framing: a commercial referral arrangement, and anything about how the guide earns money stays out.
- Oak Street's AARP endorsement and patient testimonials: we have no honest equivalent (S08 already found social proof impossible honestly yet).
- Same-day appointments and a 24/7 line: not ours to promise.

## Verdict
WATCH. Reopens when Joseph states a reply window (apply the prepared text above the same day), or says yes to an in-person talk.
