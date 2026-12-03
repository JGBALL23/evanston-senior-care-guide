# F127 Gmail's sender guidelines against our outreach (3 Dec 2026)

## Source
Read 3 Dec 2026: Google Workspace Admin Help, "Email sender guidelines" (support.google.com/a/answer/81126; requirements in force since 1 Feb 2024). For all senders: SPF or DKIM for the sending domain; spam rate under 0.3%; "Web links in the message body should be visible and easy to understand"; "Messages of the same category should have the same From: email address"; display names identify the sender; "Don't mix different types of content in the same message". DMARC and one-click unsubscribe apply to bulk senders (over 5,000 a day) only.

## Us today
- Visible links: the 1 Dec audit (ACQ-379, ops/research/outreach-email-audit-2026-12-01.md) found every email sent 18-25 Nov showed a google.com/url redirect as its visible link: exactly what the guideline warns against. Already fixed in the operator's rule: compose in Gmail's own window with the plain link, check the sent copy.
- Same From address: 9 of 13 went from a second identity. Already fixed by the same rule (send from the guide's own address only).
- Authentication: evanstonseniorcareguide.com has no MX and no DMARC record (DNS read 3 Dec 2026 via dns.google), so outreach goes from a Gmail address that Google itself authenticates; nothing for us to set up.
- Volume: a handful a week, far below the bulk-sender line.
- Mixed content: each email is one ask plus the standard disclosure; no promotion mixed in.
I did not open sent mail: this worker reads Gmail only for tour notifications and organization replies.

## Verdict: drop (nothing to apply)
Every guideline that applies to us is already covered by ACQ-379's sending rule; the rest applies only to bulk senders or to custom sending domains we do not use. Reopens if outreach moves to an address at evanstonseniorcareguide.com (then SPF and DKIM on that domain are required first) or if a new sent copy shows a redirect link again (INSPECT rota).

## Needs Joseph
Nothing.
