# F647 Cold email reply-rate benchmarks: is 0 of about 25 a fault?

Plan: bottleneck is reach (S11); PJ08 has about 25 partner sends and 0 human replies. This block asks whether that zero says anything yet.

## Source
- Hunter, "The State of Cold Email" (hunter.io/the-state-of-cold-email), read 4 Dec 2026: average sequence reply rate 4.5% in 2025; 1 message 3.3% vs 3 messages 6.8%; more than three messages lowers the average; 2 custom attributes in the body 5.6% vs 3.6% with none; 21-50 recipients 6.2% vs 500+ 2.4%; subject of 5-6 words best; no day-of-week effect.
- Belkins, "What are B2B cold email response rates? 2026 study" (belkins.io/blog/cold-email-response-rates), read 4 Dec 2026: 7.5 million emails sent Jan-Dec 2025, 0.45% average reply rate; government among the standout industries; healthcare slightly above average (0.56-0.60%).
- Both are vendors reporting their own platform data; "reply" is defined differently; only within-source comparisons hold.

## The idea
Cold email to strangers is a low-rate channel: between roughly 0.5% and 7% of recipients reply, depending on the sender and how replies are counted. Small, personalized lists and a short sequence (up to three messages) do best.

## Us today
- growth.json ready: 11 email_draft shipped, 24 ready, 10 on hold (4 Dec 2026); state.json outreach: 2 auto-replies, 0 human replies; inspect-log 1 Dec: 9 of the first 13 sends went out under the wrong identity with a google.com/url redirect link.
- Our drafts already follow the benchmark shape: one organization each (lists of 1), the reader's own work named in the first sentence (two or more custom attributes), bodies of about 100-140 words, one link, one follow-up after 7 days (followup-north-shore-village.md read today).

## The gap
- None in the drafts. The zero is not yet evidence: at Hunter's 4.5%, the chance of 0 replies in 25 sends is about 32%; at Belkins' 0.45% it is about 89%. And 9 of the first 13 were faulty. The channel can only be judged after about 60-100 clean sends (at 4.5%, P(0 of 60) is about 6%).
- Hunter's best sequence is three messages; our rule is one follow-up (two messages). That rule is the outreach operator's and the owner's (addendum: "one follow-up after 4 days"), so it is not changed here.

## One test
Count human replies over the first 60 clean sends (sent from the guide's own address with a working link, from 1 Dec 2026). Metric: human replies / clean sends. Kill date: when 60 clean sends are reached; 0 replies then is a real signal (rework the offer, not the volume).

## Needs Joseph
nothing

## Not applied, and why
- A second follow-up: the owner's rule allows one follow-up; recorded for the operator only.
- Sequencing software, open tracking, volume: no new accounts, no spending, no tracking of private people.

## Verdict
watch: reopens at 60 clean sends (the rule above), or if a human reply arrives sooner. What changed today: the reading of "0 replies" in the PJ08 record (growth.json log line).
