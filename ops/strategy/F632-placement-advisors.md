# F632: placement-advisor franchise pages for the North Shore, from search result to booked consultation

PLAN: borrow the advisors' "numbered steps after you ask" next to our tour button, keeping it honest: our steps end with Westminster Place deciding, not a promise.

## Source
All read 4 Dec 2026 (curl and fetch; no form submitted, no chat opened). Territory pages found by web search on the franchise name plus "North Shore" or "Evanston".
- Assisted Living Locators, Chicagoland North-Shore territory: https://north-shore.assistedlivinglocators.com/ (its served-towns list names Evanston).
- Oasis Senior Advisors, Chicago North: https://www.oasissenioradvisors.com/local-advisors/chicago-north (the page says it serves Lake County, northern Cook County and the Chicago North Shore; Evanston is not named in the page text).
- CarePatrol of Chicagoland North (Park Ridge): https://carepatrol.com/chicagoland-north/ (Evanston and the North Shore are not named on the page; a chamber listing places it in the north suburbs).
- Our pages: https://evanstonseniorcareguide.com/ and https://evanstonseniorcareguide.com/assisted-living-evanston/ (plus the live app.js that renders the tour form), read 4 Dec 2026, repo main 8bf3790.

## What each page does (described, not judged)
| | First thing shown | What it asks for | What it says happens next | Speed stated | Cost to family stated |
|---|---|---|---|---|---|
| Assisted Living Locators | headline about finding care in the territory, the local advisor's photo and phone, two family testimonials | one form: first and last name, email, phone, ZIP, optional comment; then an optional 10-question care-needs check (supervision, mobility, meals, memory, toileting, phone, medication, bathing, money, doctors), each "none / some / total"; required consent to automated texts | advisor learns the situation and budget, then gives practical next steps, then coordinates tours and stays through the process | none on the page | stated as no cost |
| Oasis Senior Advisors | a short headline for families unsure how to begin, with a form beside it | step one of a two-step form: first and last name, ZIP, and "I'm a" (family, healthcare partner, community, other), then a Next button (step two not opened) | a numbered five-step approach: no-obligation consultation, needs and preferences, funding options, personalised options, tours and support | none on the page | stated as free, no obligation |
| CarePatrol | a headline offering help, a line that it is at no cost, a professional-referral banner, a phone number repeated | a "Send Request" form whose fields load by script (not visible in the fetched page) or a phone call | no step list on the territory home page; testimonials describe needs, a list, visits, follow-through | none on the page | stated as no cost |

Common pattern: before asking for anything, each page tells the family the shape of what follows, in a few numbered or plain steps, and states the family's cost. Two ask for only a name and ZIP or name and contact first, and put the longer care questions after or behind an optional step. None of the three territory pages states a response time.

## The idea
Show the steps that follow the click before the click, next to the button.
A family weighing whether to give a name wants to know three things first:
what will be asked, who reads it, and what happens after.
The advisors answer this up front with a short numbered sequence ending in the consultation.
Ours, honestly adapted, is a sequence that ends earlier and with less certainty:
you give a name, one way to reach you and the care you are looking at; the person
who runs the guide reads it himself; only with your tick may it go to Westminster Place,
who decide whether and when to get in touch. No step promises a tour, a time or a result.
No response time is shown unless the author commits to one for his own step.

## Us today
- Home: a clear three-step "How this works" for the assessment, then "Then, only if you want, ask one Evanston community about a tour." The steps after asking are not shown there; they appear in the privacy summary lower down and on the form itself.
- Assisted-living page: the "Ask about a Westminster Place tour" button sits high, with a note saying who runs the guide and that the request "does not book a tour". It says what the request is not; it does not say what does happen.
- The form (app.js planFormBlock) and the confirmation already describe the sequence accurately: read by the author, passed on only with the tick, Westminster Place decides whether and when. A visitor sees this only after clicking through, about one screen into the form block.
- Cost to the family of asking is not stated anywhere near the button.
- No response time is stated anywhere (correctly, since none has been committed).

## The gap
At the moment of decision (the button on the assisted-living page) a reader is told what the request is not, but not the three steps that follow, and not that asking costs nothing. The advisors' pages answer both before a single field. Our accurate sequence exists but sits behind the click.

## One test
Add a three-line "What happens after you ask" list under the button on /assisted-living-evanston/ only (wording in /tmp/q/F632-apply.md). Outside the form; form fields, consent and privacy text untouched.
Metric: tour-form views arriving with ?tour=assisted, per assisted-living page view, and inquiries submitted from them (existing funnel beacons plan-visit-form-view and plan-visit-submitted).
Kill: 4 Feb 2027, or after 60 genuine assisted-living page views, whichever is later, if the click-through rate is not above the baseline from the same period before. If it holds, consider the same three lines under "steps__then" on the home page.
It is a conversion change on main, so it ships with the same gate as other conversion changes (30 genuine visitors at the step, PJ05) unless Joseph decides otherwise.

## Needs Joseph
1. Approve the three-line wording (copy-only change, outside the form).
2. Decide whether he can commit to a time for his own step only (for example "within one working day I read it"). If not, the wording stays without any time. Nothing may be said about when Westminster Place responds.

## Not applied, and why
- A longer care-needs questionnaire after the contact fields (as one advisor page does): our form deliberately asks no health information and the form is not to be touched.
- Two-step forms, text-message consent, ZIP fields: would change the form's fields and consent.
- Testimonials or "families helped" counts: none exist for the tour path, and inventing or soliciting them is out of scope.
- "Personalised options" or tours of several communities: the guide does not rank or recommend communities.
- A stated response time for Westminster Place, or "book a consultation" language: would promise something on Westminster Place's behalf.
- Repeating the phone number on every screen: the guide is not the community; their own site lists how to contact them.

## Verdict: act
Copy-only, three lines, outside the form, accurate to what already happens; ships under the existing conversion gate once Joseph approves the wording.
