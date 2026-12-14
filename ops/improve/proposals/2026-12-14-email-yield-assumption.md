# Assumption 17 tested: a first email to an organisation is a step toward a family (14 Dec 2026)

Strategy Lab, lens assumptions, ESCG worker session cse_014eaiSdzmZnX9XKypJtyiGq. Records only; no outside source was needed (the lens evidence has not changed since its last read, so this sprint builds from what the lab already holds).

## The assumption
The stock rule (STATUS.stock: target 250 ready, 50 per weekday) treats first emails to organisations as the main route to families. It assumes a reply or a send leads, within weeks, to families arriving.

## What would show it false
Over 28 days, emails bring far fewer genuine visitors per item than the other operator outputs, and few placements.

## What the records show (read today)
- `python3 ops/loopctl.py metrics --days 28`: 60 qualified visitors; facebook 31, referral 5, search 6, other 18. referral_emails_sent 262; placements_live 2 (the State representative's page and the 2-1-1 listing). Tour-form views 4, assessment starts 4, tour requests 0.
- ops/growth.json, shipped: email_draft 245, form_message 10, reply_draft 7, post_text 7 (plus the posts of 22 Nov to 3 Dec recorded in ops/GROWTH-LOOP.md: 30 of 57 genuine visitors, about four a post).
- ops/GROWTH-LOOP.md assumption 9: verify-our-line emails are answered by about seven in ten, other first emails by 0 to 18%; 2 genuine visitors carried verify tags.
- So: about 1 visitor per 50 to 100 emails, against about 4 per link post in November. CAVEAT (ops/operator/NEXT.md YIELD CHECK, 14 Dec 00:40Z): posts since 10 Dec bring far less (fb-nsh-1210 0 at +48 h; Facebook 2 genuine visitors in all of 6-13 Dec), and that check decides on 17 Dec whether posts after 18 Dec continue. Neither channel is proven now; no visitor from either has reached the tour form.
- What both lack is the same: a durable place a family meets the guide at the moment it looks. The two placements are the only outputs still sending visitors without a new send.

## Decision: CHANGE (not drop)
Keep emails, but judge and fill them by placements, not by sends or replies. Placements are the only email outcome that has sent families (2-1-1, the representative's page), and answer engines quote such pages (assumption 11).

## Proposed change (for the supervising session; the worker does not change the stock rule)
1. Stock per weekday: keep 50 items, but at least half of each day's first emails go to organisations that keep a public residents' resource page or bulletin a family reads (villages, townships, libraries, park-district 55-plus programs, senior centres, congregations with a printed bulletin), each asking for the one line (PJ12, PJ14 shape). Classes with 0 replies in 14 or more sends (congregations by email 0 of 7, home health 0 of 14) stop getting first emails until a new reason appears.
2. Read the email program monthly by: placements gained, visitors by em-* and placement tags, tour-path steps. Replies are logged but are not the number.
3. The worker hours freed go to what makes a placement likely: the page an office would list (a town sheet, a printable) and the fix of the first screen of the pages placements and posts land on. Post volume follows the 17 Dec YIELD CHECK, not this proposal.

Number it should move: placements_live (2 today) and referral visitors (5 in 28 days), read on 11 Jan 2027 with `metrics --days 28`.
Test without touching the live system: for the stock days 4 to 8 Jan 2027, fill half the first emails by rule 1 and compare placements and tagged visitors at +14 days with the other half.
Undo: return to the current fill order; nothing outside the stock file changes.
