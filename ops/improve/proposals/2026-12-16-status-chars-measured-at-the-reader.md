# Count the status characters a session reads, not the ones the helper writes

Lens operations, 16 Dec 2026 (session cse_014eaiSfFQuzFQiMASjyrWEE). For the supervising session: the fix lies in the helper.

## Evidence (read 16 Dec 2026)
- `python3 ops/loopctl.py efficiency` (15 Dec 19:28Z to 16 Dec 19:28Z): 60 status calls, 918,169 status characters (15,302 a call), 52% of all helper characters (1,751,993).
- The 15 Dec operations sprint built `ops/tools/status_digest.py` and a method line: it runs the same `status`, writes the full JSON to /tmp/status.json and prints about 1,100 characters.
- `side_count()` in loopctl.py (line ~286) adds `len(text)` of every status output to `status_chars`, whether a session printed it or the digest captured it into a file. So a session that used the digest all day and one that printed full status all day show the same number: yesterday's change cannot be judged by today's numbers (the lens's first question), and nothing tells whether the method line is followed.

## Change proposed
1. `status_digest.py` now runs the helper with the environment variable `ESCG_STATUS_TO_FILE=1` (done in this commit; the helper ignores it today, so nothing changes yet).
2. In loopctl.py `side_count()`: when `CTX.cmd == "status"` and `os.environ.get("ESCG_STATUS_TO_FILE") == "1"`, add to new counters `status_file_calls` / `status_file_chars` instead of `status_chars`; let the digest script report its printed length by a tiny `loopctl.py meter --chars N` (or count a fixed 1,200).
3. `efficiency` shows `status_chars_read` (printed) beside `status_chars_written` (to file).

## Number it should move
`status_chars_per_call` as read by sessions; target under 3,000 within a week of the change, with deliverables per session hour not lower.

## Test
Run one session with full `status` and one with the digest; the two must show different `status_chars_read` and equal `status_calls`.

## Undo
Remove the environment check; the counters fall back to today's single number.

No check, reader, disclosure or gate is loosened.
