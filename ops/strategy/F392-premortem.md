# F392: Gary Klein's premortem on the north star

3 Dec 2026 (session cse_014eaiSdDjtvnBfn6i5iwhT6).

## Read
- Gary Klein, "The Pre-Mortem Method", Psychology Today blog "Seeing What Others Don't" (14 Jan 2021), his own account: switch gears, imagine the plan has failed, each person writes the reasons for two minutes, go round the room, then "take another two minutes for each member to identify actions". HBR "Performing a Project Premortem" (Sept 2007) was not opened (only secondary copies found).
- Our scoreboard: loopctl outcomes (28 days to 3 Dec): 44 genuine visitors (Facebook 29, search 3, other 12), 1 tour-form view, 0 inquiries, 0 organization replies; cloud.json daily rows 27 Nov to 3 Dec; state.json facebook_post actions; Search Console read of 2 Dec (2,461 impressions, 8 clicks, average position 32.3).

## The premortem: it is 3 January 2027 and no tour request has come
1. Reach dried up. Facebook was the only source that brought visitors (29 of 44), and the last posts brought none: 2 and 3 Dec have 0 genuine visitors.
2. Search brings impressions but almost no clicks: our top pages sit near position 30 for national Medicare questions; local queries are tiny (assisted living cost evanston il: 14 impressions, position 74).
3. Outreach got no replies (0 of the sends since 17 Nov).
4. The tour step is rarely reached (1 tour-form view in 28 days), so a conversion fix cannot be measured yet.

## The reason a worker action can remove this week
Reason 1 has a cause the records can show. state.json marks a post "completed" when it is submitted, not when the group shows it: fb-rp-1130 is still "pending admin approval" with no outcome; fb-evsk-1202 has no outcome and 0 genuine visitors in 36 hours, where the same group's fb-evsk-1125 drew visitors; fb-nsh-1203 is pending. fb-glv-1124 was declined and B-EE has been pending since 13 Nov. So up to three of the last four posts may never have reached anyone, and the channel looks weaker than it is.

## Applied
- New INSPECT.md rota row "Post visibility": 48 hours after each post, its outcome and its tagged beacons are read; a post still pending or without an outcome is not counted as shipped and goes on the FOR THE OPERATOR line.
- inspect-log.md line and growth.json log line for the operator: confirm in each group whether fb-rp-1130, fb-evsk-1202 and fb-nsh-1203 are visible, and record the outcome in state.json.
The worker cannot see Facebook; the operator can.

Verdict: act (inspection row added; operator check handed over).
