# Inspect what went out

The owner, 1 Dec 2026: "just because the quotas are done doesn't mean you're done."

## Why this file exists

On 1 Dec 2026 the supervising session opened two outreach emails as they were actually sent. Both showed a google.com/url redirect address where the site's address should be, and 9 of the 13 sent since 17 Nov had gone out under the wrong sender identity. They had been out for up to 13 days. In that time the loop ended dozens of sessions with "nothing to do", because every check it ran was a check of what it was allowed to make next. None was a check of what it had already sent. The email channel was then judged weak on the strength of "0 replies".

## The rule

When the day's quotas are used, the work is not finished. Look at what already went out, on the real thing, the way the person who receives it meets it. A zero (no replies, no clicks, no visitors) is a reason to inspect, never a verdict on a channel. Nothing in this file has a daily limit.

## How to inspect

1. Open the real thing, not the draft, the template or the test: the sent copy in Gmail, the live address, the PDF as downloaded, the search result as Google prints it.
2. Meet it as its recipient does: a village clerk reading an email from a stranger, a daughter on a phone coming from a Facebook post, an editor, a person printing a sheet.
3. Write down what you saw with the date, and one of three results. Broken: fix it now (BUILD WHAT YOU FIND). Weaker than it should be: a task with the evidence. Clean: say what you checked, so it is not checked again before its interval.
4. A defect in something another part of the system sends (the operator's emails and posts) goes into the next FOR THE OPERATOR line and into the package for the supervising session.

## The rota

| What | How | Looked at again |
|---|---|---|
| Every outreach email sent | the sent copy in Gmail, full content: sender name and address, visible text, links, tag | each new send, the same day |
| Replies, bounces, auto-replies | the guide's inbox, every tab and spam: each answered or recorded | daily |
| Links that leave the site | every source link on every live page opens the page it names, statute and rule links included | weekly, and after every package |
| The tour request path | everything short of submitting: the form on a phone, consent and privacy text unchanged, error messages, the endpoint's answer to an empty request, the date of the last test notification in the inbox. Older than 30 days: one line for Joseph to allow a marked test | weekly |
| Post links | each post text's tagged link on a phone-sized screen: the first screen delivers what the post promised, the tag is intact | each post text before it is handed over; each post the day after |
| Printables | each PDF as downloaded: one page, legible, numbers equal to the guide and to the office's own page | monthly, and when its guide changes |
| Numbers a family will dial | every telephone number and hours line on live pages against the office's own page | monthly |
| How Google prints our results | the ten pages with the most impressions: title and description as printed, next to the three results above ours | weekly, after the Search Console read |
| Live pages Google does not show | live 14 days or more and absent from the Search Console pages list: indexed or not, linked or not, and why | weekly |
| How a shared link looks | the card a pasted link produces (title, description, image) for the home page and the five most-shared pages | monthly |
| Post visibility | each Facebook post's outcome in state.json (published, pending admin approval, declined) and its tagged beacons in cloud.json: a post still pending or with no outcome 48 hours after submission is not counted as shipped, and goes on the FOR THE OPERATOR line to be looked at in the group | each post, 48 hours after it is submitted |
| The calendar reminder | the .ics and the Google Calendar link as a family's calendar shows them: date not past, link lands on the tour section with ref=cal-jan, checklist opens | monthly, and on the reminder date |

## Every session

At the start of every session read ops/strategy/inspect-log.md and open an I question (frontier-add) for every row of the rota that is past its interval or has never been looked at. Add a row to the rota when you meet something that goes out and is not on it.

## Records

One line per inspection in ops/strategy/inspect-log.md: date, what, how, result. Never an email address or a private person's name in this repository; name the organization only.
- 2026-12-03 | Post visibility (new rota row, F392 premortem) | state.json facebook_post actions read against cloud.json daily rows since 25 Nov | Weaker: fb-rp-1130 (submitted 30 Nov, 'pending admin approval', no outcome recorded; only link-checker fetches), fb-evsk-1202 (2 Dec, no outcome recorded; 0 genuine visitors in 36 hours where fb-evsk-1125 drew visitors) and fb-nsh-1203 (3 Dec, pending approval) are marked completed with no evidence they became visible. Handed to the operator: confirm each is visible in its group, record the outcome.
