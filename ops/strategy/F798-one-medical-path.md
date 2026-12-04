# F798 One Medical: the new-patient path and the referrer page

PLAN: bottleneck is reach (Make read 2 Dec: 2461 impressions, 8 clicks in 28 days; no tour request). The goal was a mechanism that gets a stranger, or the person advising them, to take the first step.

## Source (read 4 Dec 2026 with curl and WebFetch)
- onemedical.com home page: the headline is "Primary care designed for you"; the main button is "Book an appointment"; there is a separate entry for people 65 and over and one for "Medicare agents".
- onemedical.com/sixty-five-plus/: "The doctor's office designed for seniors"; a short become-a-patient form or a phone line; a separate link for agents and brokers.
- onemedical.com/sixty-five-plus/medicare-agents/: a page for referrers, timed to their busiest season ("This AEP, your success is our priority"). It has a refer-a-client form, an agent line, flyers for clients and flyers for agents, and an FAQ that begins "What if my client has questions...". Their seniors offices are in eight regions; Chicago is in the form's region list but has no seniors office page.

## The idea
Give the person who refers a page of their own, sorted into what they hand the client and what they read themselves, and speak to their calendar.

## Us today
- We have one printable for professionals, the referrer planner (downloads/senior-living-planner.pdf, package #168), plus the who-to-call sheet. A by-situation block goes under professional emails (ops/proposals/for-professionals-by-situation.md, F357).
- ~25 partner emails and no human reply (addendum of 4 Dec); growth.json limits.ready_stock_hold holds 32 ready email drafts.

## The gap
None new. Each mechanism has been studied before:
- a page and printables for professionals: F357 (act), F713 Brookdale (watch);
- Medicare agents as referrers: F715 (drop, a conflict with the free SHIP advice; not to be reopened as a variation);
- the first-visit path: F779 Oak Street Health.
The refer-a-client form collects personal data about a third person, so it is excluded here (no new personal data).

## Verdict: drop
Already applied or excluded. The only new element is timing the ask to the referrer's own busy season. It cannot be tested while 32 drafts wait to be sent (ready_stock_hold) and no email has had a reply to compare against.

Nothing applied; nothing to Joseph.
