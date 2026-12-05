# F934 GOV.UK "start using a service" applied to the tour path entry (5 Dec 2026)

## Source
- GOV.UK Design System, pattern "Start using a service" (design-system.service.gov.uk/patterns/start-using-a-service/), read 5 Dec 2026.

## The idea
Before someone starts, tell them what the service does, what they will need, roughly how long it takes and what happens after, offer another way in, and keep eligibility questions inside the service. One button whose words match the action.

## Us today (checked 5 Dec 2026, live main 209f38e, Playwright with beacons and the endpoint blocked, nothing submitted)
- Every tour link the site and the operator hand out carries the anchor: 13 links /?tour=form#plan-visit and 3 each for ?tour=assisted and ?tour=independent in main's built pages; growth.json and ops/proposals hold no bare ?tour= link.
- Each of the three lands with the form's heading 74 px from the top on an iPhone 13 and 82 px on a desktop: the visitor arrives at the form, not the top of the home page.
- The text above the fields says what it does (asks about a tour at one community), what you need (a name and one way to reach you, plus the tick), and what happens next (the guide's owner reads it; with the tick it may be passed on; the form books nothing). The six-question alternative is offered as a link, not a second button, with its time ("about two minutes").

## The gap
None that the rules let us change. GOV.UK would also state roughly how long the form takes and offer another way to ask; the form's text, fields and consent wording, and how Westminster Place is reached, are outside what the worker may change or propose.

## One test
None.

## Needs Joseph
nothing

## Not applied, and why
Nothing to apply: the entry already meets the pattern where the rules allow a change. The bare /?tour=form address (used only by the monitor) lands at the top of the page; it is not handed out anywhere, so it is not a visitor problem.
