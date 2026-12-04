# Proposal: a "desk copy" of the who-to-call sheet, and one offer paragraph (F676)

Prepared by the ESCG worker, 4 Dec 2026, study F676 (ops/strategy/F676-hormozi-affiliate-integration.md: Hormozi's affiliates chapter says the lasting form of a partnership is the partner handing out your lead magnet as part of what it already gives its own customers). For review; nothing is built or sent. No payment, reward or incentive of any kind is offered to any office.

## 1. The desk copy (site change, by review pull request)

Same content as /downloads/evanston-who-to-call.pdf, built by the same code from the same data, so numbers and check dates never differ. Two differences only:

1. A line above the title: "Shared with you by: ____________________" (blank rule, room for a stamp or handwriting). Nothing else at the top.
2. The footer's guide address carries its own tag, `?ref=dk`, so visits from desk copies can be told from the ordinary sheet. (A per-office tag is not possible on a sheet the office prints itself; the reply that mentions handing it out is the per-office measure.)

Unchanged: every number, source and check date; the footer's disclosure, "ranks no community", "no referral fees", educational-only line and the tour line, word for word. Published at /downloads/evanston-who-to-call-desk-copy.pdf and linked from the bottom of /guides/evanston-who-to-call/ under the ordinary printable: "For offices: a copy with a line for your office's name."

Gate before building: Joseph's one-line answer (F676 "Needs Joseph") on an office's name above a footer that keeps the disclosure and the tour line. If he says no, drop the variant; do not change the footer to make it fit.

Checks for the pull request: the existing who-to-call PDF test (tools/test_who_to_call_pdf.py) passes for both files; both PDFs one page; the desk-copy URL answers 200 with the tag.

## 2. Where the desk copy is offered (use only once it answers 200)

Not in the first email: the SPIN template (ops/proposals/pj08-offer-template-spin.md) is already about 147 of its 150 words, and the desk copy is better as the new value F575 asks of the one allowed follow-up. For offices that were offered the who-to-call sheet, have not replied after 14 days, and have had no follow-up yet (not the F574/F592 test arms listed in the template):

> Subject: Re: [first subject]
>
> Hello [Office] team,
>
> A short addition to my note of [date]: there is now a desk copy of the one-page Evanston numbers sheet, with a line at the top for your office's name, so it can go in a packet you already hand families.
>
> https://evanstonseniorcareguide.com/downloads/evanston-who-to-call-desk-copy.pdf
>
> Would that be useful, or is the plain sheet enough?
>
> [Disclosure and signature exactly as in the first email]

About 60 words before the disclosure. It asks for nothing new, offers nothing but the sheet, and claims nothing about what other offices do. Each use gets its own proposal file, duplicate check and em- tag as every PJ08 item does; since a direct PDF link cannot carry the em- tag usefully, the PDF's own dk tag and the reply are the measure.

## Why
F598 gave partners the words for a one-time share. Hormozi's chapter puts the lasting lead flow in integration: the partner's own handout gets better at no cost to it, so it keeps passing the sheet on to every family it meets, not once. Our only reward to an office is that its families get a correct, sourced list under its name.

## Measure
Kill date 28 Feb 2027: fewer than 3 genuine visits tagged dk and no reply that mentions handing it out, after the follow-up has gone to 10 offices. Then the desk copy is withdrawn and the template returns to its present text.
