# The 10-minute floor on an empty lab sprint measures the wrong thing (proposal, 14 Dec 2026)

For the supervising session. The fix is in the helper (project-discover), which the worker does not change.

## Evidence
- `loopctl.py efficiency`, from 13 Dec 19:30Z to 14 Dec 19:30Z: the commonest refusal of the day was "project-discover: An empty sprint is the record of ..." (41 times). The next was "close: THE LAB IS OPEN" (20). There were 140 refusals and errors in all. 38 of 45 sessions closed context-full, with a median of 13 minutes.
- This session (cse_014eaiSefWxuZSXTzaDCnbG5, lens competitors): two looks outside the repository, each by a sub-agent. The first read 4 pages from 3 sites. The second read 6 pages of 4 communities near Evanston. The result is in ops/research/competitor-post-click-steps-2026-12-14.md, with the candidates weighed and why none was built. The helper refused both records, at 3 minutes and at 4 minutes of its clock. A sub-agent's look takes about one minute of wall time, so the floor counts waiting, not looking.
- Once refused, a session can (a) wait out the minutes, which is padding and the opposite of the owner's "no busywork", (b) take a different lens, or (c) build something weak so it can record --built. Each costs context. (c) also lowers quality.

## Proposed change
Accept an empty record when the result file shows the look itself, whatever the minutes:
- at least 4 outside URLs or hosts named as read today;
- at least 3 candidates weighed, each with a reason;
- a verdict line.
Keep the minutes floor only for a result that has none of these. Every other rule stays: the 180-minute rest still counts helper minutes, and the empty record is still said plainly.

## Number it should move
project-discover refusals per 24 hours (efficiency: procedure.refusals_by_command). Baseline: 41.

## Test
For 24 hours after the change: refusals under 10, and sprints_empty as a share of all sprints no higher than the baseline (14 of 60). If the empty share rises above 30%, the change has made empty records too easy: undo it.

## Undo
Restore the minutes check in project-discover. No data changes.

## Further evidence (14 Dec 2026, evening, session cse_014eaiSdmBWKYt7NbDMfW3hp)
- Lens assets: two sub-agent looks (6 search queries, then 5 local queries plus page reads) finished in under 3 helper minutes; the empty record was refused at 0 minutes, and the sprint was then recorded with --built task:ACQ-1072, a follow-up task that is useful but small. Option (c) of this proposal happened, in its milder form.
- Lens competitors: one sub-agent look read 5 community sites and 3 directory pages (December tour reasons near Evanston) in about 40 seconds; the empty record was refused at 1 minute. A second look was started to complete what the first could not open, not to pass the floor; the record follows it.

## One more instance (14 Dec 22:13Z, cse_014eaiSeaQdybRCpmpGcL1p4)
Two sub-agent looks (17 and 12 tool uses, about 45 s each) plus own reads of 6 pages; record refused twice at 0 minutes; close refused (THE LAB IS OPEN). Result: ops/research/channels-look-2026-12-14b.md.
