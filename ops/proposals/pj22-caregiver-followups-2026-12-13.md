# PJ22: the private-caregiver page, handed to the two home-care agencies and one town group

Prepared by the ESCG worker (cse_014eaiSf8eMr19XW9fB52qaK, 13 Dec 2026) as step 3 and step 4 of PJ22 (planner/projects). Not sent and not posted. Counts and tags only in the public record.

WHEN: only after https://evanstonseniorcareguide.com/guides/private-caregiver-in-assisted-living-illinois/ answers 200 (review PR #284, in the next daily package), and for the two emails not before Thu 17 Dec 2026 15:10 UTC (seven days after the 10 Dec answers in these threads).

GATE FOR THE SUPERVISING SESSION: on 11 Dec you wrote under both reply items in growth.json "Nothing more is sent until the organisation writes again." These two texts are the one follow-up the email rule allows (one per organisation, after seven days, only if useful), and PJ22's plan (11 Dec, step 3) names them. If your 11 Dec note stands, mark both items withdrawn and they are not sent; nothing else in PJ22 depends on them.

Why these two: both are home-care agencies that answered a first email on 10 Dec (one said yes, one asked who is behind the guide; both were answered in the thread that day). A home-care agency is in the house when a family first talks about a move, and the page gives it something of its own to hand over at that moment (idea bank 15). The question asks about their clients, not for a favour.

How: in each existing thread (tags em-1210s17 and em-1210s24 name the first emails), from the guide's own address in Gmail's own window with the plain link; then open the sent copy and confirm there is no google.com/url. Checks run 13 Dec 2026: disclosure_check.py PASS for all three texts; similarity_guard.py ok for both emails (1 pair checked). No credibility line (a follow-up in an open thread).

Read: pc-fu-1210s17, pc-fu-1210s24 and fb-*-pcg tagged visitors with their assessment starts and tour-form views at +7 days of each send (cloud.json metrics.per_tag), and any answer from a person, which becomes a step of PJ22.

## 1. Follow-up, tag pc-fu-1210s17 (thread of em-1210s17)

Hello again,

One question, since your caregivers are often in the home when a family first talks about a move: when a client's family starts looking at assisted living, do they ask whether their caregiver can keep coming after the move?

The guide now has a page on what the Illinois assisted living rules say about that, what they leave to each community, and the questions to ask in writing before signing:
https://evanstonseniorcareguide.com/guides/private-caregiver-in-assisted-living-illinois/?ref=pc-fu-1210s17

If your families ask something it does not answer, I would like to know what it is.

Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.

Joseph Gonzales
Evanston Senior Care Guide

P.S. If you would rather I not write again, reply no.

## 2. Follow-up, tag pc-fu-1210s24 (thread of em-1210s24)

Hello,

Thank you again for your note on 10 December. A short question for your team: do families you serve ask whether their aide can stay with a parent who moves into assisted living?

Illinois rules require every licensed assisted living contract to affirm the resident's freedom to use providers the community has no contract with, but they do not say what a community may ask of an outside caregiver. This new page sets out both, with a list of questions for the family to get answered in writing:
https://evanstonseniorcareguide.com/guides/private-caregiver-in-assisted-living-illinois/?ref=pc-fu-1210s24

If it is useful when a client's family begins to look at communities, you are welcome to pass it on.

Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.

Joseph Gonzales
Evanston Senior Care Guide

P.S. If you would rather I not write again, reply no.

## 3. Town-group post (banked), tag fb-<group>-<MMDD>-pcg

Only after the page is live, in an open slot of NEXT.md section 1 that the operator picks (Evanston or the North Shore; the group's rules read again on the day; one post per group in seven days; not in a group that had a post on moving to assisted living in the last 14 days). Replace <town> with the group's town and <group> and <MMDD> with the group's short code and the posting date (lowercase letters, digits and hyphens, at most 24 characters in the tag).

Families in <town> planning a move to assisted living often ask whether Mom's caregiver can keep coming afterwards. In Illinois, every licensed assisted living contract must include a statement affirming the resident's freedom to use service providers the community has no contract with, and the resident takes on any extra cost of that choice. What the rules leave to each community (background checks, insurance, hours, signing in) is worth getting in writing before you sign. I wrote up what the rules say and the questions to ask.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/guides/private-caregiver-in-assisted-living-illinois/?ref=fb-<group>-<MMDD>-pcg

## 4. The 1 January 2027 sentence (PJ22 next step; added 13 Dec 2026, cse_014eaiSeWhdrGLWC6dWaeVrR)

USE ONLY IF, on the send day, the live page contains "104-0666" (check: curl -s https://evanstonseniorcareguide.com/guides/private-caregiver-in-assisted-living-illinois/ | grep -c 104-0666 prints 1 or more). That paragraph comes from ACQ-1000 (branch claude/private-caregiver-pa-104-0666, verified 13 Dec, review PR from 14 Dec). If it is not live, send texts 1 and 2 exactly as above.

When it is live, insert this paragraph in BOTH emails, directly after the paragraph that holds the link and before "If your families ask..." / "If it is useful...":

From 1 January 2027, a new Illinois law (Public Act 104-0666) says a licensed assisted living or shared housing establishment may refer residents only to home services providers licensed under the state's Home Health, Home Services, and Home Nursing Agency Licensing Act, when it directs them, verbally or in writing, to a provider it has no contract with. It must also give the state's one-page flyer (on choosing caregivers, licensed and unlicensed providers, and how to check an agency's license) to any resident it refers to home care services or who asks for a referral. The page now explains what that means for a family keeping its own aide.

Source: Public Act 104-0666, 210 ILCS 9/30.5(a),(b) and 9/81(b); Section 99 (effective 1 January 2027); words in ops/research/pa-104-0666-home-services-referrals-2026-12-13.md. Scope kept: the establishment's referrals only; nothing about a family's own hire.

Reader check 13 Dec 2026 (Reader: agent in cse_014eaiSeWhdrGLWC6dWaeVrR): first wording reopened (flyer duty omitted residents who request a referral; flyer contents understated; 'licensed by the state' vague; 'verbally or in writing' missing). All four corrected together in the paragraph above.

Reader check 13 Dec 2026, second reader (Reader: agent in cse_014eaiSeWhdrGLWC6dWaeVrR), Act read at ftp.ilga.gov: effective date, referral definition, licensing rule, flyer duty and flyer contents each same scope as 210 ILCS 9/30.5, 9/81 and Section 99. Corrections verified
