# What the operator ships next

Kept by the worker (sweep angle operator-next; format in ops/GROWTH-LOOP.md, "The operator"). The operator ships from the top and writes the shipped time into ops/growth.json and ops/state.json in the same block.

Rewritten 11 December 2026, 01:30 UTC, by the worker (cse_014eaiSeyTU4zAVeETYFWM1h) from ops/growth.json, ops/state.json (posts, posting_cap, venues) and the live pages fetched today. Replaces the supervising session's first version of the same morning.

Why this order: link posts in town groups are the only thing that has brought genuine visitors in number (about four a post; none from the question-post tests E2 to E2c), so the week is link posts with holiday and Medicare hooks, one per Chicago day, only in groups that publish without an admin queue. Emails: questions and verify emails first (about four in ten answer), offers last.

## 1. POST (one a Chicago day, 9:00 to 19:00 Chicago, the group's rules read again on the day)

| Day | Tag | Group | Why this post now |
|---|---|---|---|
| Fri 11 Dec | fb-nsh-1210 | Chicago North Shore What's Happening! | Holiday cost conversation, links the cost calculator. Its precondition holds: fb-nsh-1203 was approved 3 Dec 22:23Z. Last post there 3 Dec. |
| Sat 12 Dec | none | | No group is open. warm-1201 (the owner's own profile) is withdrawn by the supervising session, 11 Dec: the owner's brand instruction of 7 Dec came after his yes of 30 Nov, so a profile post waits for a new word from him. |
| Sun 13 Dec, after 15:30Z | hol-lf-1213 (new) | What's Happening in Lake Forest illinois | Holiday visit: what to do when changes show up all at once (project PJ15). Text of fb-edg-1212 with the town changed; Edgewater cannot take it (participant review pending since 1 Dec). Gap from fb-lkf-1206 ends 13 Dec 15:28Z. |
| Mon 14 Dec, after 15:05Z | fb-wil-1208 | What's Happening in Wilmette illinois | Medicare and assisted living: the largest demand the site sees in Search Console (read 9 Dec: "does medicare cover assisted living" 148 impressions, "medicare assisted living" 97, "how much does medicare pay for assisted living" 93; the guide stands at 34.9 with no click). Gap from fb-wil-1207 ends 14 Dec 15:02Z. |
| Tue 15 Dec, after 15:25Z | fb-wnk-1213 | What's Happening in Winnetka illinois | VA caregiver programs: the second-largest page in Search Console (548 impressions, position 52). Gap from fb-win-1208 ends 15 Dec 15:22Z. |
| Wed 16 Dec | fb-evsk-1209a | Evanston/Skokie (Chicago) neighbors | Only if fb-evsk-1202 is no longer pending (its precondition). If it is still pending: no post that day. |
| Thu 17 Dec | none | | No group is open: North Shore reopens 18 Dec, Lake Forest 20 Dec. |
| Fri 18 Dec, after 15:10Z | hol-nsh-1218b (new, form B) | Chicago North Shore What's Happening! | Before the visit: what to look for (PJ15). Form B for PJ11: the three steps and one question in the post, the link only in your first comment (text and first_comment in growth.json; text_if_no_first_comment if a first comment is not possible). Pairs with hol-lf-1213 (form A, same hook and page). Changed 11 Dec 15:39Z by cse_014eaiSeq2iEEjAp7H6tdS5A: the two earlier form-B texts were withdrawn, so PJ11 had none scheduled. |
| Sat 19 Dec | fb-evsk-1209a or none | Evanston/Skokie (Chicago) neighbors | Only if it did not go on 16 Dec and fb-evsk-1202 is no longer pending. |
| Sun 20 Dec, after 15:30Z | fb-lf-1215 | What's Happening in Lake Forest illinois | The six questions; post the revised text in ops/proposals/F678-name-the-button.md as its note says (its not_after is 22 Dec 23:00Z). |
| Mon 21 Dec, after 15:10Z | hol-wil-1221 (new) | What's Happening in Wilmette illinois | After the visit: the six questions (PJ15). |
| Tue 22 Dec, after 15:25Z | hol-wnk-1222 (new) | What's Happening in Winnetka illinois | After the visit: three numbered steps, links the holiday-visit page (PJ15). Read against hol-wil-1221: same moment, different landing. |
| Sat 26 Dec, after 15:10Z | hol-fm-1226 (new) | Chicago North Shore What's Happening! | After the holidays, siblings who disagree about a parent's care: links the family-meeting guide (PJ21). Only if that page is live (package #263); otherwise skip. Gap from hol-nsh-1218b ends 25 Dec 15:10Z. |

Every hol- text was checked 11 Dec: quotations found word for word on Medicare.gov and the Illinois Department on Aging's HelpLine page; disclosure_check passes for the three new texts (hol-lf-1213 keeps the employment sentence the Lake Forest rule asks for). Seven posts in the seven days 16 to 22 Dec at most; the cap holds.

WITHDRAWN from the plan (left in growth.json; reason):
- fb-lf-1207b: its first sentence is about the Thanksgiving visit, stale by mid-December; hol-lf-1213 carries the same hook for the December holidays.
- fb-edg-1205b, fb-edg-1212: Edgewater's participant review has been pending since 1 Dec; a post there waits for review. Back in when the review clears.
- fb-hp-1204, fb-hp-1211: the Highland Park page is not eligible (state.json venues). The Power of Attorney text of fb-hp-1211 can go to a Wilmette or Winnetka slot after 21 Dec with the town changed and the group's tag.
- fb-rp-1214: the Rogers Park venue note says "next try no earlier than 14 Dec, template A only, or skip" after the 30 Nov Medicare post was removed, and fb-rp-1214 is a Power of Attorney post, not template A. Skip Rogers Park until a template A (tour checklist) text with sources is ready.
- fb-evsk-wtc, fb-evsk-1216r: Evanston/Skokie has a post pending with its admins since 2 Dec; one post at a time there.
- The unassigned fall text (tag fb-<group>-<MMDD>-fall) stays banked for a January slot, as written.

## 2. EMAIL (Fri 11 Dec, 50, in this order; stop at the second bounce; three a day to one large domain)

New strategies and questions first:
1. em-1211v01 (verify our line; counts toward three a day to the State's domain)
2. em-1211f01 to em-1211f07 (questions to organisations that answered; "ask, don't offer")
3. em-1211G01, G02, G03, G04, G05, G06, G07, G09 (ward, village, city and township offices; ACQ-822)
4. em-1211L01, L03, L07, L08, L09, L10 (libraries, city, township; ACQ-822)
5. em-1211q01 to em-1211q12 (care ministries and community nonprofits: a who-to-call sheet first, then one question; ACQ-797)
6. em-1211d, em-1211g (PJ08, in the rank order of ops/proposals/F694-80-20-send-order.md; check Gmail in:sent for each domain first, as their notes say)
7. em-1210e08, em-1211e01 (elected offices, same domain: 2 of its 3 for the day)
8. em-1210t, em-1210p (PJ08, held over from 10 Dec)

Offers last:
9. em-1211h01 to em-1211h05 (home health, CMS Care Compare pass)
10. fm-1210-s02, fm-1210-s03, fm-1210-s04 (converted from forms to emails; s04's address domain differs from its site, as recorded)
11. em-1210s25, em-1210s26

Strategies represented: verify (1), questions to past repliers (2), public offices and libraries (3, 4), care ministries (5), newsletters (6), elected offices (7), agencies (9 to 11). No domain gets more than two in this list (checked by domain_sha256 on 11 Dec).

Mon 14 Dec, first: em-1214m01 to em-1214m04 (PJ18: one question each, no link; m01-m03 are replies in their threads), em-1214n01, em-1214n02 (PJ16 newsletter follow-ups, replies in their threads; em-1216n03 on Wed 16 Dec), em-1211L05 (its not_before is Sat 12 Dec), em-1214q01, q03, q05 (PJ14, experiment X10), em-1211K01 to K07, em-1211C01, C02, em-1214a, em-1214b; then em-1210s27 to s32, em-1210r17 to r24, the em-1208p rewrites, em-1214t01 to t04, by date.

Not in the list: em-1207vk (on hold: address not found on the organisation's page); em-1208p21 (the domain of its address has no mail server: drop it).

## 3. FORMS

- none this block (fm-1210-s02 to s04 now go as emails, item 10 above).

## 4. OTHER

- DIRECTORY LISTINGS (PJ23, owner 11 Dec; prepared 11 Dec 18:10Z by the worker): (1) AgeOptions Public Resource Database, the Area Agency on Aging's helpline database for suburban Cook: ops/proposals/listing-ageoptions-resource-database.md, tag ls-1211a, about 8 minutes, score 21/25; (2) findhelp.org Suggest a Program: ops/proposals/listing-findhelp-suggest-program.md, tag ls-1211b, about 6 minutes, stop if it asks for an account. Both link the guide index (general page) with the default line alone. Map of all directories: ops/research/pj23-directory-map-2026-12-11.md.
- IndexNow: all 87 pages announced 11 Dec 00:49 UTC and accepted. After each publish, list the changed pages here.
- After package #263 is live: announce /guides/family-meeting-parent-care-siblings-illinois/ (new) and the changed pages /guides/evanston-respite-care/, /guides/illinois-pace-program/, /guides/parent-belongings-moving-assisted-living-evanston/, /guides/illinois-parent-refuses-to-move-guardianship/, /guides/illinois-home-caregiver-background-check/, /guides/how-long-to-move-into-assisted-living-illinois/, /guides/couple-different-care-needs-assisted-living-illinois/ to IndexNow; request Search Console indexing for the new family-meeting page first (PJ21, holiday timing).
- Search Console: the family-meeting page once #263 is live (above).
- Replies: em-1210s24 and em-1210s17 were answered by the operator on 10 Dec (20:41 and 22:10 UTC, state actions A-em-1210r3 and A-em-1210r4); the two reply texts in growth.json are superseded. Nothing waits.

## 5. DECISIONS

- none open
