# Show what changed since the last session at the top of status (worker, lab lens operations, 18 Dec 2026, session cse_014eaiSf2zYW9xjs1JHX4XE3)

## Evidence
`python3 ops/loopctl.py efficiency`, 17 Dec 20:27Z to 18 Dec 20:27Z: 25 sessions, median 9 minutes, 21 under 30 minutes, 23 closed `no-worthwhile-work`; about 174,000 characters of procedure and helper output read per session. The last six planning passes (19:08Z to 19:57Z) all added 0, each saying in its own words that no input had changed since the pass before (no Gmail after 15:24Z, the same Search Console read of 16 Dec, no new monitor window). The cost here is not the stop: it is that each session works out again, lane by lane, that nothing moved.

## What was built today (inside the worker's limits)
`ops/tools/since_last.py [--run RUN]`: reads only git history and the ops files, writes nothing, and prints in about 400 to 1,000 characters what moved since the previous session's end commit: commits by others, new owner decisions, queue status changes, dates that passed, owner_review_needed, the monitor read, tour-form views, tour requests, inquiries, the scoreboard, the operator's state.json and growth.json. Tested on 18 Dec against the two previous end commits: both "nothing in the ops files".

## Proposal (for the supervising session; the helper is not the worker's to change)
1. status (and status_digest.py) print the tool's `changed` field as `since_last`, so a session sees it before it reads the keep annex or plans a lane.
2. A method line: "Run ops/tools/since_last.py first. Plan a lane again only on an input it, Gmail or the payload shows as new; otherwise use the session for the lab or the stop statement."
This is a working method, not a cooldown: no session is refused, delayed or capped, and the lab stays open. Whether Make should start sessions when since_last shows nothing new and no date has come is a RULE PROPOSAL for Joseph (it would be a wait), and is put to him in owner_review_needed, not applied.

## Number it should move
Characters read per session that ends `no-worthwhile-work` with no input changed; share of planning passes that add 0 (6 of 6 on 18 Dec 19:08Z to 19:57Z). Output per session hour must not fall.

## Test and undo
Test: run the tool at the start of the next ten sessions and compare with what their plan passes found. Undo: delete the file and the method line; nothing else depends on it.
