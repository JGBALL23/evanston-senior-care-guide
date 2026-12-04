# F817 Lincolnwood Place (Lincolnwood, IL): the family path from a search result to a visit request

PLAN: bottleneck is reach (0 tour requests ever; Search Console 2-29 Nov: 2461 impressions, 8 clicks). This block asks whether one mechanism on a nearby community's visit path, put in our own words, would make the guide's own path to a tour request easier without touching the tour form, its consent or privacy text, or how Westminster Place is presented.

## Source (read 4 Dec 2026)
Walked as a family member on a phone (curl with an iPhone user agent); no form was filled, submitted or started. The company's public pages are described for what they do; nothing here judges its care, staff or prices, and no price is recorded.
- Web search "Lincolnwood Place senior living Lincolnwood IL schedule a tour" (4 Dec 2026): the operator's community page leads, then the operator's neighborhood page, then listing sites (apartments.com, seniorly, caring.com) with their own forms and phone numbers. Listing sites were not walked; they are pointers.
- Community page, https://www.seniorlifestyle.com/property/illinois/lincolnwood-place/ (200; /communityinfo/ and /taste-of-senior-living/ redirect here). First screen: community name, street address, one "Main" phone number, then a "Let's Connect" form block placed before the welcome text. The in-page menu ends with "Get Started", and an events block invites the reader to an upcoming event "or schedule a tour" (link text); both are anchors to the same form on the same page, not a separate page. The page also lists two dated public talks at the community (estate and financial planning, 16 Dec; downsizing, 19 Jan), monthly activity calendars per level of care, a financial-guidance partner, a relocation partner, awards and family testimonials.
- The form behind that block, read from its public definition (forms.hsforms.com embed JSON for the form id the page loads; a GET of the definition, nothing sent): first name, last name, phone, email (all required); an optional SMS opt-in; a required choice of whom the inquiry is for (myself / a loved one); an optional tick "interested in scheduling a visit"; button "Request Info Today". So a visit is a tick on an information request, not a separate form, and every request costs a phone number and an email. A second embedded form (CliqForms/LeadGen) is also loaded on the page; its definition is fetched only by a request that records a form visit, so it was not loaded and its fields are unread.
- The same definition's after-submit message, shown on the page: a care advisor will reach out "shortly"; if a tour was requested, a team member will contact the family before the visit to confirm the appointment; office hours are stated (weekdays, business hours) with a promise to reply as soon as they can. Channel is not named; phone is the required field and SMS the opt-in.
- Neighborhood page, https://www.seniorlifestyle.com/neighborhood/lincolnwood-place/ (200): nearby parks, trail and places, closing with a "Connect With Us" section that invites the reader to contact and schedule a tour.
- Operator contact page, https://www.seniorlifestyle.com/about-us/contact-senior-lifestyle/ (200): a general "Community Contact" form (name, email, phone, reason: senior living for myself, my spouse or my parent; state, then community). No reply time stated. The operator FAQ address redirected to the home page.

## The idea
Three things carry this path. (1) The visit step sits on the same page as everything else: every "start" link scrolls to one form block that is already on screen early, so there is no second page to load. (2) The visit is a small add-on to a general question: one tick on an information request. (3) After sending, the family is told there are two contacts, a first reply and then a confirmation before the visit, and when the office answers (stated working hours). The "when" is given as office hours rather than a promised delay. Public talks at the community give a second, softer reason to come in.

## Us today
- Tour path on the guide (live, 4 Dec 2026; /tmp/site main 209f38e): /guides/independent-living-evanston/ has a "Request a Westminster Place Tour" button under the short answer, with "No assessment needed" and a "How a request is handled" link to its "Two ways to go from here" section, which says what the form asks for, that nothing is sent without the tick, that the author reads every one himself and may pass details to Westminster Place to arrange a tour. Its closing "Visiting" section repeats the tour link ("without the six questions") and offers the tour checklist PDF with no sign-up. The button goes to /?tour=independent#plan-visit on the home page (a second page load); /?tour=form serves the same home page.
- Form and after-submit text (app.js on main, plan form and plan__done): asks name, one way to reach, interest; consent tick; after sending, says the request was recorded, does not schedule an appointment or guarantee a tour, the author reads every inquiry and decides how to follow up, Westminster Place decides whether and when to contact, plus a reference number. No time, no hours.
- Records: 0 tour requests ever (brief, 4 Dec); ops/cloud.json scoreboard daily rows since 22 Nov show tour_form_views of 0 or null and tour_requests 0 on every day read.
- Already held elsewhere: "when" (reply time or hours) needs Joseph's own promise (L02, S01, F622, F624, F779); a pre-form "what happens after you ask / asking books nothing" list is prepared and held for his yes (ops/proposals/f632-what-happens-after-you-ask.md); a visible phone number and a preferred date and time are his (L03, F99, F641); the guide's own public talk is watch (F810).

## The gap
Measured against this path, the guide already does the parts that ask less: its tour step asks for one way to reach, not both phone and email; it says before the form what happens and that nothing is sent without the tick; it says after the form, plainly, that nothing is booked. What Lincolnwood Place's path has and ours lacks:
1. A stated "when" after the form (office hours, and a confirmation contact before any visit). Ours cannot say either without Joseph (his hours) or without describing Westminster Place's own handling (out of bounds). Same gap as L02 and F632; nothing new.
2. The form on the same page as the reading. Ours sends the reader to the home page. Closing that would mean placing or rendering the tour form inside the guide, which is a change to where and how the form appears: not a text change, and out of bounds for this block.
3. Public events as a softer visit. For us that would be Westminster Place's events (how Westminster Place is presented: out) or the guide's own talk (F810, watch).
4. Visit as a tick on a general question, and a "who is this for" choice: tour form fields; out.

## One test
None. Every mechanism that would change the path is either already prepared and waiting for Joseph (f632, L02) or touches the form or Westminster Place. No text change around the path is both new and supported by the guide's current text: the only true "what happens next" facts (recorded; nothing booked; the author reads it; Westminster Place decides whether and when) are already on the independent-living guide ("Two ways to go from here") or already proposed in f632. With 0 to 1 tour-form views a week, no wording change could be measured before reach rises.

## Needs Joseph
Nothing new (L02's lettered decision on a reply time, and f632's yes, already cover it).

## Not applied, and why
- Stating office hours or "we will confirm before your visit": a promise about Joseph's or Westminster Place's time and handling; his alone (L02, f632).
- Form block on the guide page itself, a visit tick on a general inquiry, a "myself / a loved one" field, an SMS opt-in, required phone and email: all change the tour form or what the site collects.
- Inviting readers to Westminster Place events: how Westminster Place is presented; excluded. The guide's own talk stays with F810.
- Header phone number: Joseph's to publish (L03).
- The community's prices, awards, partners and testimonials: not used; no community prices, no ranking.
- Wording or layout of the community's pages: not copied; only mechanisms are named.

## Verdict: drop
The one mechanism this path adds to earlier notes (the form on the same page as the reading) is a change to the tour form's placement, out of bounds; the in-bounds candidates ("what happens after you ask", "when") are already prepared in f632 and L02 and wait on Joseph. Reopen only if Joseph allows the tour form to be embedded in a guide page, or says yes to L02's reply-time line.
