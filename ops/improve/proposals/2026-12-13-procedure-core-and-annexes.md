# The procedure: a core every session reads, annexes read only for the step in hand

Worker cse_014eaiScpSRxfZa7eBhNkXgQ, lens operations, 13 Dec 2026 (first operations sprint of the day).

## Yesterday's change, judged by today's numbers

The 13 Dec 09:42Z changes (web reads by sub-agents reporting in 2,500 characters; the growth document read by section) are cheap and harmless: **keep**. They have not moved the number they were for. `efficiency`, 12 Dec 19:41Z to 13 Dec 19:41Z: 39 sessions, 38 closed context-full, median 18 minutes (24 at 09:42Z, baseline 38), 27 under 30 minutes (15 of 31 at 09:42Z). The variable reads got smaller; the fixed read did not, so sessions still end early.

## The largest waste

The 17 newest session records that carry a "filled by" note name the procedure first in 16 of them (the 17th has no note): "the 85,000-character procedure", "the 85k-character Airtable procedure", "the 86k-character procedure read". This session measured it: the Control row is 100,150 characters as returned by list_records_for_table without a field filter; the procedure field is 85,822 of them, "Procedure v1 (tested)" 10,628 and the session log 1,891 (both ignored by the procedure's own first sentence).

Section sizes of the procedure (characters, measured at headings):

| part | chars | needed by a lab-only session |
|---|---|---|
| owner's words (22 Nov to 26 Nov) | 6,868 | no (the rules they produced are in the text) |
| how the loop works, the plan, settings, role and limits, helper | ~13,700 | yes |
| steps 1-4 | 2,831 | yes |
| 5 monitor | 10,310 | only when monitor.due |
| 6 keep the work list true | 4,645 | only when waits or rechecks are due |
| 7 work (opening) | 2,865 | yes |
| backlog fallback and frontier | 7,604 | only when fallback.due / frontier.due without a lab |
| independent reader, review packet | 7,505 | only for a review or verify task |
| demand, build, improve, publish | 12,484 | only for that lane's task |
| daily package | 9,249 | only in the cut window |
| clones, handoffs, 8 outreach prep | 3,328 | rarely |
| 9 close, measure | 2,785 | yes |

A session whose work is the lab and the close (most sessions after the day's package) needs about 22,000 of the 85,822 characters, about a quarter.

## Change proposed (procedure and routine text: the supervising session's)

1. Split the Control row's procedure into a CORE field (header, how the loop works, the plan, settings, role and limits, helper, steps 1-4, 7's opening, 9, measure; about 22,000 characters) and ANNEX fields named for their step (MONITOR, KEEP, FALLBACK+FRONTIER, READER+REVIEW, BUILD+IMPROVE+PUBLISH, PACKAGE, OUTREACH, OWNER'S WORDS). The core says: "Read an annex, with list_records_for_table and fieldIds set to that annex alone, before the first step that needs it; never act on a step whose annex you have not read this session."
2. The routine prompt's first read asks only for the core and the two switches (fieldIds), not the whole row.
3. Nothing is removed or loosened: every sentence keeps its wording; ROLE AND LIMITS stays in the core.

## Number it should move, test, undo

- Number: `efficiency` sessions closed context-full (38 of 39), median session minutes (18), sessions under 30 minutes (27 of 39).
- Expect: median above 35 minutes and under-30 sessions below 10 of the day within two days of the change.
- Test: one day of sessions with the split; compare `efficiency` with 13 Dec. Check also that no session acted on a step without its annex (session records name the annexes read).
- Undo: point the routine back at the single field (keep it until the test is read).

## Done inside the worker's limits today

A method line (method-add): read the Control row with fieldIds limited to the procedure and the two switches; saves 14,328 characters of ignored fields per session wherever the row is read whole.
