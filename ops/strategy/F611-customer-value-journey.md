# F611 Customer Value Journey (DigitalMarketer): the subscribe step

**Source** (read 4 Dec 2026): digitalmarketer.com/digital-marketing/digital-marketing-strategy, the section on the Customer Value Journey (web fetch). digitalmarketer.com/customer-value-journey/ now redirects to an opt-in page (go.digitalmarketer.com/1-page-blueprint-opt-in) and was not read. One web search (result list only).

**The idea.** Aware (they learn you exist), Engage (content or community that informs or entertains, kept up through the whole journey), Subscribe (contact details given in exchange for something the audience finds valuable, which DigitalMarketer calls an "ethical bribe"; webinars, samples, demos), Convert (a low-risk entry-point offer that raises commitment; acquiring the customer matters more than profit here).

**Us today.** 28 days to 3 Dec: 44 qualified visitors, 29 of them from Facebook, 3 from search; 2 checklist opens, 1 assessment start, 1 tour-form view, 0 inquiries (loopctl outcomes --days 28, 4 Dec). The site's only "come back later" step that collects nothing is the January calendar reminder (PJ10 step 1, PR #113): on main it appears on the home page and on one guide (noticed-changes-in-parent-holiday-visit); grep of main's _dist, 4 Dec. The reminder's use is not counted anywhere: cloud.json metrics hold no reminder or cal-jan figure (grep 4 Dec). The opt-in list (PJ10 step 2) is specified on drafts (research/reminder-list-spec.md) and waits on the supervising session because it changes what the site collects and the privacy notice.

**The gap.** Engage exists (guides); Subscribe as the framework means it (contact details) is closed to the worker by ROLE AND LIMITS (never change what the site collects). The permission-free stand-in exists but is unmeasured and absent from the guides Facebook visitors land on.

**One test.** None started: extending the reminder to more guides before anyone has been seen using it would be a change made blind. The missing fact is whether the reminder is used at all: requests for /downloads/remind-me-january.ics and landings with ref=cal-jan.

**Applied.** Nothing to the site. The missing measurement is named here and in the verdict, for the next monitor that reads Netlify.

**Needs Joseph.** Nothing new (the opt-in list is already with the supervising session).

**Not applied, and why.** An email capture or any other "ethical bribe" for contact details: ROLE AND LIMITS (never change what the site collects); the opt-in list stays with the supervising session.

Verdict: watch. Reopens when a monitor reads the first request for remind-me-january.ics or a ref=cal-jan landing (then: extend the line to the guides Facebook posts land on), or when the opt-in list is approved.
