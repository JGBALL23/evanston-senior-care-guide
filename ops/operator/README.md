# Operator kit (public-safe copy)

What this is: the helper scripts and the recipes the operator passes of the Evanston Senior Care Guide automation need, copied here on 6 Dec 2026 so that a wiped workspace or a new supervising chat can pick the work up in minutes. The private notes (the owner's own words, the check log) are not here; they stay in the supervising chat.

Who the operator is: one Claude chat (the supervising session named in ops/state.json, operator.designated). Only that one chat sends partner emails, submits contact forms, posts on Facebook, answers replies and merges packages. The worker (started by Make) prepares; it never sends.

## The passes (Chicago time)

| Pass | When | Recipe |
|---|---|---|
| Daily supervising check (digest, usage meter, review and merge of a cut package) | 3:40 AM daily | the scheduled task's own text |
| Backup: did the daily check run? | 6:15 AM daily | the scheduled task's own text |
| Post-publish pass (live check, package review if one is cut, Search Console indexing, listings) | 7:05 AM daily | the scheduled task's own text |
| Partner email send, round 1 (rounds 2 and 3 on heavy days) | 8:30 AM weekdays | send-pass.txt |
| Facebook morning pass (test post when one is due, scan of 11 groups, checks) | 9:10 AM daily | facebook-operator.md |
| Contact-form pass | 10:15 AM weekdays | form-pass.txt |
| Incoming mail watch (both mailboxes; an answer inside the standing permission goes out at that check, what needs the owner goes to him at that check; a family's question from the guides' question line is answered by ops/proposals/line-f-question-answering-procedure-2026-12-25.md, in force from the deploy of site pull request #576; cold outreach and its stop are a separate matter) | at each of the four daily checks; every hour from 6 AM to 10 PM once that schedule is in force | the scheduled task's own text; inbound_watch.py; send-pass.txt STOP RULES |
| Facebook evening pass (scan, replies) | 7:30 PM daily | facebook-operator.md |

Every pass writes the heartbeat at its end: ops/state.json last_run_utc. Make's scenario "ESCG Operator Watch" sends an alert when it goes quiet in the daytime. Since 27 Dec 2026 the watch does not read GitHub: the worker's helper puts the heartbeat and its age in minutes at the session's start at the end of every report to Make (ops/loopctl.py, operator_mark: " | operator last_run_utc: <time> age <minutes>"). Between 10 AM and 11 PM Chicago the watch alerts when the worker's latest report, less than four hours old, shows an age over alert_after_min. A report without the ending is skipped. Every third hour the watch notes in the store record WATCH when it last saw the ending; when that is more than twelve hours ago while the worker keeps reporting, it sends one notice (looked at 11 AM and 5 PM Chicago, at most once in 20 hours). Two switched-off scenarios named "ESCG Operator Watch test bench" show what its formulas and conditions give with the data of the moment; they write and send nothing.

## Before anything goes to GitHub

This repository can be read by anyone. Written here: what was done and what was found (item ids, times, counts, links checked, statuses, the texts that go out, technical changes and their tests). Not written here: what is decided and by whom, anything about a person's job, how the guide earns, plans and research notes. Each of those is a row in the private table 'Strategy (private)'; here only the row's id (rec...).

- Before every push: `python3 ops/tools/public_guard.py` (exit 0 to push; exit 3: each finding says what to change; amend a commit only while it is not pushed).
- Before a pull request, a comment or a commit message is posted: `python3 ops/tools/public_guard.py --text FILE`.
- The helper refuses a command whose text is of a private kind (exit 6, nothing written).
- In a worker session's clone the helper puts a pre-push hook in place when it takes the lock (since 27 Dec 13:35Z): every `git push` there runs `python3 ops/tools/public_guard.py --push` (the commits about to be sent, without uncommitted work) and is stopped on exit 3. Any other result, a fault of the check included, lets the push through. In every other clone the check is run by hand before the push.
- For a site branch in another clone: `python3 ops/tools/public_guard.py --repo DIR` (commit messages and comments are read; a page's own public text is not).
- It reads the commits that are on no remote branch yet, and uncommitted work. What is already on GitHub is not read again.
- `python3 -I -B ops/tools/test_public_guard.py` is the check's own test (69 cases).
- While `ops/public.json` says `"public": false`, or GitHub reports the repository as private, the check passes everything.

## Files

- fb_scan.js: the collector for the Facebook group scan (paste into the page, then run twice).
- similarity_guard.py: holds emails in a batch that read too much alike (no mail-merge).
- send-pass.txt: the weekday email send (order, rounds, one email per organisation, stop rules, the Gmail send recipe).
- inbound_watch.py, test_inbound_watch.py: what the incoming-mail watch reads from the state files (cold outreach stopped or open for each sending address, answers open or held, the worker's ready reply drafts, lines the owner has not been told yet) and its offline test. Read only.
- form-pass.txt: contact-form messages (what is filled, when a form is skipped).
- tour-path-test.txt: the marked end-to-end test of the tour request path (due when the last test is older than 30 days).
- facebook-operator.md: the Facebook rules (what is never done), the pass, the groups, the post templates, the test plan.

## To restart after a loss

1. Read ops/state.json (operator, next_actions, posts, actions, experiments) and ops/esc-tour-loop.json (owner_review_needed, controller/package, owner_decisions).
2. Copy these files into the workspace.
3. List the account's scheduled tasks: each pass's full text is stored there. A pass with no next run is scheduled again from its text.
4. Rules that never bend: money is the only thing asked of the owner; a tour request is his alone to answer: no session answers, forwards, quotes or copies a tour request's notification or anything in it, in any file, table, task or message; a session records that one arrived (a hash and the time) and tells him (draft site pull request #577 puts exactly this into the privacy notice); nothing is sent through the Gmail connector (it rewrites links); no session but the operator creates, edits or deletes anything in the mailbox, drafts included: a proposed reply is plain text in ops/proposals/reply-<tag>.md and a reply_draft item without a gmail_draft field (7 Dec 2026); one email per organisation, ever, plus one follow-up; no private messages on Facebook; no person's name or personal mailbox in this repository; the owner's phone number is never entered anywhere. Automated mail from the guide's domain mailbox leaves without his Gmail signature: strip-signature.js runs before every guard, and a send or reply whose signature cannot be removed is blocked and reported, never sent (owner, 20 Dec 2026).
- mkbatch_send.py: builds a send batch for Gmail's own window with the throwing guard (see the recipes at the end of send-pass.txt).
- strip-signature.js, mkreply_pretype.py, test_strip_signature.py: the signature removal for the domain mailbox, its reply steps and its offline test (sender-transition.md).
- addrcheck.py: checks that each email's address is still on the organisation's own page (curl with a browser user agent).

Replies (ACQ-1573, 23 Dec 2026): every reply draft is checked with `python3 ops/operator/disclosure_check.py check --kind reply FILE` before it goes into ops/growth.json, and the result is written into the item. Kind `reply` is every email rule without the P.S. opt-out and the credibility line. A reply links general pages (/guides/ or the guide that fits). Since 26 Dec 2026 (owner, 26 Dec 2026, 19:56 Chicago: "Stop unnecessarily publicizing where I work."; ops/operator/disclosure-policy.md, section 0) a reply carries no employment sentence and does not link the tour request (a link with #tour, ?tour= or #plan-visit) or a page that offers it (/assisted-living-evanston/, the independent living guide, the licensed-list page); the home page and the tour checklist are general links. The one reply that carries the sentence answers a person who asks who runs the guide, which community to choose, or about his employer: check that one with `--material` (send-pass.txt, REPLY TEXTS).
