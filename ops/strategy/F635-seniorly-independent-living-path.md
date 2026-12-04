# F635 Seniorly (now CareScout): a family's path to "independent living near Evanston", set against our independent living guide

PLAN: Bottleneck is reach (5 search clicks in 28 days, no tour request; ~25 referrer emails, no human reply). This block walks one national directory's independent-living path as a family would and takes ONE mechanism that could bring a stranger on our independent-living page one step nearer a tour request, without pressure.

## Source (all read 4 Dec 2026, curl with a phone user agent; no form filled, nothing submitted)

- https://www.seniorly.com/ answers 301 to https://www.carescout.com/ (home page). Seniorly's own pages now say it has joined CareScout, so the path below is CareScout's, reached from a Seniorly address.
- https://www.seniorly.com/how-it-works, served as https://www.carescout.com/seniorly-is-now-carescout (what changed for families, FAQ).
- https://www.seniorly.com/independent-living/illinois/evanston, served as https://www.carescout.com/independent-living/illinois/evanston (the city page a family lands on from a search).
- https://www.carescout.com/advisors (the local-advisor page and its contact form, read, not used).
- https://www.carescout.com/resources/what-is-independent-living (the explainer).
- The public script files the Evanston page loads (carescout.com/qwik/build/, bundle graph at /qwik/assets/D7SQHE73-bundle-graph.json), read only for the text a visitor sees inside the pricing-request steps and after sending. That text was not seen by submitting anything; it is what the site's own code would display.

The company is named only for what its public pages do. Nothing here judges its service, staff, listings or prices, and no community's price from its pages is repeated here.

## What a family meets, in order (mechanisms only, in our words)

1. **First screen of the city page.** A location heading, a reviewer line naming a local advisor with a last-updated date, then a short paragraph giving counts (communities, photos, reviews, prices in the area). Filters (care type, size, price band, many amenity boxes) and a map toggle sit directly above the results. A phone number with weekday hours is in the header on every page.
2. **The list.** Twenty results a page, each with a starting monthly figure, a rating, an address, a quoted review or description, and two actions: see details, or ask for pricing. The ask is attached to the very thing being compared.
3. **Offers woven into the list.** Between results the page drops in help cards that are not listings: after the fourth, a card asking whether care at home might fit better; after the fifth, an offer of personalised recommendations; later, an offer of a nurse-written care plan. Each one answers a doubt a reader might have at that point in the scroll.
4. **Below the list.** Average figures for six nearby towns, each linking to that town's page; amenity percentages for the area; cards for the other care types; about fifty links to the same category in nearby towns; then a closing offer of help. A chat bubble opens with three buttons (recommendations, pricing, home care).
5. **What it asks, and when.** The pricing request is a series of one-question steps. In the site's script the order is: who the search is for, that person's first name, age, where they are in the search, reasons for the move, interests, room preference, help needed, anything else. Name, phone and email come last, and each contact field has a small note saying why it is asked (email: to send the pricing; phone: in case more information is needed). The advisors page instead asks for location, name, phone, email and a message in one form.
6. **What it says happens after.** A confirmation screen says a local advisor (or a partner, or a community representative, depending on the area) will reach out, by phone for pricing, and a short what-happens-next answer repeats who that is and that the service is free to the family. Tour requests get a status line saying the time is "awaiting confirmation". The advisors page says an agent can come along on tours.

The single mechanism that stands out for us is in step 5: **before asking anything about the person, the path asks where the family is in its search, and the next step offered depends on the answer.** A reader who is only starting is not handed the same door as one ready to visit.

## Us today

- Live page: https://evanstonseniorcareguide.com/guides/independent-living-evanston/ (fetched 4 Dec 2026, 200; listed in https://evanstonseniorcareguide.com/sitemap.xml and linked from /guides/ and the home page). Source entry: build-guides.py, entry `independent-living-evanston` (main 8bf3790, lines ~2675-2905).
- What it already does well against this path: a tour button directly under the short answer with the employment disclosure and a "how a request is handled" link; a two-door "Two ways to go from here" section (six questions that ask nothing personal, or the tour request that says exactly what it asks and that nothing is sent until the box is ticked); a "Visiting" section with five things to notice, the line that visiting early commits no one, a tour link, and the free tour checklist PDF with no sign-up. Our "what happens after you ask" is already stated in the fork text; the directory's is stated only after sending.
- What every next step on the page assumes: the reader is either ready to ask for a tour (three links, all to /?tour=independent#plan-visit) or unsure which LEVEL OF CARE fits (the six questions). An independent-living reader usually knows the level (no care needed); what they do not know is how far along they are. No step on the page meets "just starting" or "comparing" as such.
- Traffic: Search Console read of 2 Dec 2026 showed 1 impression for this page (recorded in F603). The page is a small door today; this change does not fix reach, it makes the few readers the page gets count.
- Measurement that exists: guide pages fire no beacons; the home page fires /t/guide-choice-tour.txt when it opens with a recognised interest, and `independent` is used only by this guide (build-guides.py lines 2688, 2790, 2892; app.js line 203), so guide-choice-tour arrivals are this page's tour-door arrivals. /t/plan-visit-form-view.txt and /t/inquiry-submitted.txt follow.

## The gap

The directory sorts readers by search stage before it asks for anything, and gives each stage its own next step. Our page offers the not-yet-ready reader only "take a care-level quiz" (which does not fit someone who needs no care) or "ask for a tour" (too big a step for someone starting). The step between, "go and look before you need to, with this checklist", exists on the page but sits deep in the Visiting section, offered to everyone at once.

## One test (ready-to-build spec; not applied: site files are not edited in a study block)

**Page.** /guides/independent-living-evanston/ only, through build-guides.py entry `independent-living-evanston` and its _dist output, in one review pull request under the day's live-page limit.

**Change.** Add one new section, heading **"Where you are in this"**, placed directly after the section "Who it tends to suit" and before "Looking in Evanston: what the lists leave out". Plain HTML, no script, nothing collected, nothing stored. Proposed text (our own words):

```html
<p>People read this page at very different points. Pick the line that sounds like you; each one goes to a part of this page or one free sheet, and none asks who you are.</p>
<ul class="res__list">
  <li><strong>Just starting to wonder.</strong> The cheapest step is a visit before anyone needs to move. Take the <a href="/downloads/senior-living-tour-checklist.pdf">one-page tour checklist</a> (no email, no sign-up) and read <a href="#visiting">what a brochure cannot tell you</a>.</li>
  <li><strong>Comparing a few places.</strong> Ask each one for the <a href="#costs">written fee schedule</a> described above, and ask what happens if care needs change. If any of them charges an entrance fee, read <a href="/guides/illinois-life-plan-contracts/">Life Plan contracts and entrance fees in Illinois</a> first.</li>
  <li><strong>Ready to see one in person.</strong> Call the community on the number from its own website. If one of them is Westminster Place, where the person who runs this guide works, you can <a href="/?tour=independent#plan-visit">ask about a tour here</a>; it asks for your name and one way to reach you and sends nothing until you tick the box.</li>
</ul>
```

Plus in the same entry: `"section_ids"` gains `"What it costs, and the figure this guide will not give you": "costs"` and `"Visiting, and what a brochure cannot tell you": "visiting"` (the existing mechanism at build-guides.py ~13565 gives each heading its id). Nothing else on the page changes.

**What it must not touch (checked against the rules).** The tour URL is the existing one, unchanged, so the form, its fields, the consent box and the privacy text are untouched. No community is named, ranked or recommended; calling any community on its own number comes before Westminster Place, which appears with the employment disclosure as everywhere else. No price of Westminster Place or of anyone. No new claim needing a source (the checklist, fee-schedule and life-plan links point to content already live and audited). No urgency, no countdown: the first line says the cheapest step is a visit before anyone needs to move, which the page already says.

**Checks before shipping.** check-guides.js and test.js pass (re-pin any test that counts the page's tour links: the page goes from 3 to 4 links to /?tour=independent#plan-visit); claim-audit unchanged; 390 px phone view: list readable, no horizontal scroll; both new anchors land under the sticky nav.

**Metric.** Arrivals at /t/guide-choice-tour.txt (only this page sends `tour=independent`) per 100 genuine page views of /guides/independent-living-evanston/ (Netlify logs), compared with the same ratio for the 28 days before the merge; second reading, requests for /downloads/senior-living-tour-checklist.pdf in the same windows. A tour request (/t/inquiry-submitted.txt with interest independent) is the outcome that matters, but too rare to judge by.

**Kill date.** 5 Feb 2027 or 60 genuine page views after the merge, whichever is later. Remove the section if the tour-door ratio and the checklist requests are both no higher than before; keep it if either rises. If the page has not reached 60 views by 5 Mar 2027, record "unreadable at this traffic" rather than a result.

## Needs Joseph

Nothing. (A live-page change through the normal review pull request; it promises nothing for Westminster Place.)

## Not applied, and why

- **Contact details gathered in many small steps, with why-we-ask notes and a follow-up phone call:** our tour form, its fields, consent and privacy text are not ours to change, and the guide does not call families.
- **Starting prices, ratings, best-of titles and interleaved recommendation cards in a list of communities:** ranking or recommending communities, and printing their prices, are excluded.
- **A local person's name and photo as reviewer, a phone line with hours, a chat bubble:** these would put Joseph's name, voice or phone forward; his alone to offer, and not asked for here.
- **An advisor who comes along on tours, a free-to-the-family framing, status lines for a booked tour:** would promise something for Westminster Place or for Joseph.
- **Fifty nearby-town pages:** a reach mechanism, but it means many new thin pages; that belongs to the local-search project, not this page change.

## Verdict: act
A concrete, rule-checked spec for one section on /guides/independent-living-evanston/ (stage-sorted next steps, tour URL unchanged) with metric and kill date, ready for the next live-page pull request.
