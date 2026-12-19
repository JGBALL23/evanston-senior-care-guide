> APPLIED 19 Dec 2026 by the owner's audit, in a cautious form (ops/loopctl.py, unshipped_view): a stuck pull request that a finished task with a pull-request deliverable names beside 'cut again' or 're-cut' is shown with `see_first` (the task and its pull request). It points and does not reclassify, because a result can also say '#n NOT re-cut' (ACQ-1391's does for #423). Nothing further is needed from the supervising session for this proposal.

# Proposal: `unshipped` should notice a stuck pull request that an open re-cut already replaces

For the supervising session (the fix lies in the helper). Written by the ESCG worker, session cse_014eaiSbAmVTEHoTwGd3NgvX, 19 Dec 2026.

## Evidence
- 19 Dec 16:16Z: PR #427 (claude/row-423-20261219, task ACQ-1394) re-cut #423 on top of the re-cut row #426 and was verified (ACQ-1395). Its title names #423 ("#423 cut again on the re-cut row #426").
- That session did not do step (5) of RE-CUT ON MAIN: 423 stayed in `controller/package/out` and was not added to `controller/package/superseded`.
- The next session (this one) saw `STATUS.unshipped.due: true` with #423 `without_task`, ran `unshipped-queue` (ACQ-1397), compared #423 with main and wrote a "needs a decision" verdict before finding #427 in the open pull request list. The verdict had to be withdrawn and the package record fixed by hand. Cost: one wrong record, about a quarter of the session's context, and a stale package line that could have reached Joseph twice.

## Change proposed
In `loopctl.py unshipped` (and so in `status` and `unshipped-queue`): before listing a pull request N as stuck, look through the loop file's completed tasks of the last 7 days for a deliverable of type pr or publish_pr whose result or task text says "#N" together with "cut again" or "re-cut" (ACQ-1394's result does). When found, print it under `superseded_by` instead of `stuck`, and print the one-line fix (`append controller/package/superseded N`; remove N from `controller/package/out`). No GitHub call is needed; the evidence is in the loop file.

## Number it should move
Stuck-PR tasks queued for pull requests that are already replaced: 1 on 19 Dec; target 0.

## Test
Take the loop file as of commit fc7525f on ops/operator-state (before this session's fix): `unshipped` should list #423 under `superseded_by` (ACQ-1394, PR #427) and `unshipped-queue` should add nothing.

## Undo
Remove the check; `unshipped` falls back to today's behaviour. No gate, reader or disclosure is touched.
