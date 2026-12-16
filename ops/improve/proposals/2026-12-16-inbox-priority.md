# Inbox monitoring: put corrections and substantive replies first (owner, 15 Dec 2026 21:57Z)

For the supervising session. The owner asked the worker to "review whether our current inbox monitoring process adequately prioritizes substantive responses, factual corrections, and potential professional relationships" and to improve it "without introducing unnecessary monitoring, excessive resource consumption, or changes to functioning processes". The monitor pass is procedure text (ANNEX monitor, check c), which only the supervising session changes, so this is a proposal.

## What works (evidence in ops/cloud.json outreach_watch, read 16 Dec 2026)
- 33 organisation replies are recorded by hash, each with a class and a one-line kind (decline, thanks, verify answer, interest). The senior centre's correction of 15 Dec was recorded the same day and became a correction task the same day (ACQ-1125/1126, then PR #343, verified by independent readers).
- No message text, names or addresses are kept in the public repository.

## Gaps found
1. Check c only keeps inbox messages that sit in threads of sent mail containing "evanstonseniorcareguide". A correction or question that arrives as a NEW thread (an organisation writing first to the site's address, or replying from a different address that breaks the thread) is not seen by the worker's pass.
2. A reply's kind is free text. Nothing in the pass says that a reply reporting a factual error outranks a thank-you; the same-day handling on 15 Dec came from the supervising session, not from the pass.
3. outreach_watch.note still reads "no new org replies since 11 Dec" after three replies were recorded on 14 and 15 Dec: the summary line is not refreshed when replies are added.

## Smallest change (no new tool, about one extra Gmail search per monitor pass)
- Check c adds one search: in:inbox newer_than:3d -in:sent -from:onboarding@resend.dev -category:promotions -category:social, keeping only messages that mention the guide (evanstonseniorcareguide or "Senior Care Guide") and are not already recorded by hash.
- Each recorded reply gets a fixed priority field: `correction` (says something on the site is wrong or out of date), `question`, `relationship` (offers or asks to work together), `decline`, `thanks`, `auto`. Hash, class and date only, as now.
- A `correction` adds a priority-1 verification task at once (lane technical, key correction:<sha8>) and heads FOR THE OPERATOR in the next package; `question` and `relationship` head FOR THE OPERATOR. Nothing else changes; no new alert type (corrections are not tour requests).
- The pass rewrites outreach_watch.note from the recorded list each time.

## Test without touching the live system
Run the extra search by hand once in the supervising chat and count messages it finds that check c missed over the last 30 days. If that count is 0, take only the priority field and the note fix.

## Undo
Remove the extra search sentence and the priority field from ANNEX monitor; the recorded hashes stay valid.
