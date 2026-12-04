# F568: After-action review of the Facebook group posts, 22 Nov to 3 Dec 2026

## Source
- National Wildfire Coordinating Group, WFLDP Toolbox, "After Action Reviews" (nwcg.gov/wfldp/toolbox/aars), read in full with curl on 4 Dec 2026 (UTC): definition, tips, ground rules, facilitation tactics including "ask why five times". NWCG notes the AAR "was developed by the military".
- The Army's own texts could not be read from here: the TC 25-20 copies on dtic.mil and acq.osd.mil and the army.mil article on its successor TC 7-0.1 (2025) answered 403, 404 or a certificate error. The four questions below are the common form of the Army AAR as NWCG and Wharton's "After-Action Reviews: Simple Yet Powerful Tool" (knowledge.wharton.upenn.edu, read 4 Dec 2026) describe it.

## The idea
An AAR is a short, blame-free review held right after an event by the people who ran it. It asks: what was supposed to happen; what happened; why the two differ; what to keep and what to change next time. NWCG's emphasis: why something was done matters more than what was done, and a cause blamed on "the system" is turned back into "what can we change at our level?". Ask why until the root cause shows.

## Us today (records read 4 Dec 2026)
1. Supposed to happen: PJ03's posting plan treats each group post as shipped when the operator submits it, and expects genuine visitors by tag (cloud.json metrics.per_tag, scoreboard.daily).
2. What happened (genuine visitors by tag): fb-nsh-1126 5 (state.json outcome "approved, live"); fb-lkf-1129 4, with 3 tour-question views and 1 checklist open ("published immediately (no admin queue)"); fb-wnk-1201 7 (kind "group post (published)"). Zero: fb-wil-1118, fb-wnk-1120, fb-rp-1122, fb-glv-1124, fb-rp-1130 ("pending admin approval", no outcome), fb-evsk-1202 (no outcome; only preview fetches), fb-nsh-1203 ("pending approval"). No post produced a tour-form view.
3. Why: every post with a recorded "published" or "approved, live" outcome drew visitors; every post of the last week without one drew none. Asked down: zero visitors, because nobody saw the post; nobody saw it, because it sat in an admin queue or its status is unknown; its status is unknown, because the plan counts a submission as shipped and the next post to the same group is already scheduled (P-NSH-1210 would be the second post into the North Shore queue while fb-nsh-1203 may still wait there). The 3 Dec inspection (inspect-log, post visibility row) found the same gap and handed it to the operator; this review turns it into a rule on the texts themselves.
4. Keep: groups that publish without a queue (Lake Forest, Winnetka) and the tagged links. Change: a post is a result only once it is visible.

## The gap
The posting plan has no step that checks the previous post in a group before the next is put into the same queue, so a held post can silently waste two slots.

## One test
Applied 4 Dec 2026 in ops/growth.json: P-NSH-1210, P-RP-1214 and P-EVSK-1216-AS (fb-evsk-1209a) now carry a `precondition`: confirm the group's previous post is visible before posting; if it is pending or declined, record that and give the slot to a group that publishes without a queue. Metric: genuine visitors per submitted post, 4-16 Dec, against 22 Nov-3 Dec (3 of 10 posts with visitors). Kill date: 17 Dec 2026; drop the precondition if no slot was reassigned or the rate did not change.

## Needs Joseph
Nothing.

## Not applied, and why
Talking to group admins about their queues: contacting anyone is the operator's or Joseph's step, not the worker's.
