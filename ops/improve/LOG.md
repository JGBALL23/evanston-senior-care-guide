# Improvement log

Kept by the supervising session. One entry per change: what changed, the number it should move, the value before, the day it is read, and the verdict (kept, corrected or undone). The same entries are in planner/improve/log, where `python3 ops/loopctl.py efficiency` shows the newest five.

## Baseline: the first 16-hour day (11 Dec 23:27 UTC to 12 Dec 15:09 UTC)

- 25 sessions (18 working sessions and 7 of a few minutes at the 16-hour mark), 14.8 hours.
- By the worker's 197 commits: 84% of the time ended in something built, 10% in searches that found nothing, 6% in starting and closing. The old figure, 5.9 productive hours, counted timed tasks only.
- Stock 344 minutes, guides with reviews and fixes 309, lab 74, planning and sweeps 59, package 36, monitoring 33, project steps 21, starting 35, closing 22.
- Median working session 38 minutes; 7 of 18 under 30 minutes; 16 closed for a full context.
- A status: 26,000 characters, 17,000 of them the same standing texts at every call.
- Output: 153 stock items (12 put on hold by the supervising session as padding), 42 tasks, 11 pull requests, 5 strategies opened, 7 parked. Tour requests that day: 0.

## 12 Dec 2026 (helper v4.11)

1. Complete time accounting. Number: share of session time the helper sees as work. Before: 40%. Expected: within 5 points of the commit timeline. Read 14 Dec.
2. A status prints the standing texts once per session. Number: characters per status call, sessions under 30 minutes, median session. Before: 26,000; 7 of 18; 38 minutes. Read 14 Dec.
3. Classes that gave nothing and organisations screened are remembered. Number: minutes ending in a search that found nothing. Before: 10%. Expected: under 5%. Read 15 Dec.
4. A close for a full context inside 45 minutes names what filled it. Number: causes named. Read 14 Dec.
5. Lens operations once a day, and method lines. Number: one measured improvement a day, kept or undone. Read 19 Dec.
6. Ten standing rules are shown (nine were active since 18:52 UTC and the oldest was cut off; no session ran in between); the two rules on hours are one.

## 13 Dec 2026 (helper v4.11.1)

1. Found at the 00:25 UTC check: the first session after the day's pause (12 Dec 23:57 UTC) did the monitoring pass and closed with usage-reserve after two minutes, with 100 minutes of room (55 above the margin). Two causes: the session judged the first ready task longer than the room, and the hours rule spoke of inside and outside the window without saying that the rolling 24 hours hold until the window is in force (the supervising session's wording). Changed: a close with usage-reserve is refused while budget.over is false and work is eligible; status says in one line what holds; the rule says it too. Number: usage-reserve closes while not over. Before: 1 of 1. Expected: none. Read 13 Dec.

## 13 Dec 2026, the daily check

Verdict, v4.11.1 (a close with usage-reserve only when over): KEPT. None since the change. The next session (01:12 UTC) took the first ready task and the worker ran 8.2 hours in 17 sessions to 09:24 UTC.

Measured, last 24 hours to 09:42 UTC: 31 sessions, 12.7 hours, median 24 minutes (baseline 38), 15 under 30 minutes, 23 closed for a full context. Of the 17 measured sessions' time, 7.2 hours ended in something built, 0.7 in a search that found nothing, 0.1 in closing. Deliverables per session hour 11.2 (baseline 8.8). Status 18,400 characters a call (baseline 26,000).

Largest waste found: what a session reads before it works. The closes name it: the procedure (85,000 characters), the growth document (35,000, read whole because every lens said so), the first status (27,000) and sub-agent reports of about 12,000 characters each.

Changed today: (1) a method line: web searches and page reads go to sub-agents that report in 2,500 characters; (2) the lab reads the growth document by section. Number: sessions under 30 minutes, median session. Read 14 Dec.

Next, not yet done: the procedure split into a core and annexes read only for the step in hand (it is the largest single read at the start of every session); the worker's proposal of 13 Dec on the first status (ops/improve/proposals/2026-12-13-status-first-call.md) goes in with it.

Direction, not speed: eleven new guides in one night. Ninety live guides bring about two search visitors a week, so pages are not what is missing. New guides are held to three a day; the lab's other sprints build what reaches families within a week or lifts a page that is already visited.

## 13 Dec 2026, worker (cse_014eaiSewc68YdrJqLkkqhj9): the quotation checker reads ILGA

ops/quotecheck.py fetched ilga.gov with plain curl, so every statute quotation came back "unreadable" and each review fetched it by hand; one session parked a dated update for that reason alone. It now maps ilga.gov addresses to ftp.ilga.gov exactly as check-citations.sh does and adds the ops/certs intermediate only after openssl verifies it against the system store; the bundle lives in the checker cache, never in a site clone. Before: illinois-advance-directive-power-of-attorney 12/13 found, 2 unreadable; after: 13/13. The canonical copy on claude/escg-loop-tools is unchanged (outside this worker's branches): the supervising session may copy it there. Also: check-citations.sh leaves .ilga-bundle.pem in the site root, so `git add -A` in a clone commits it; add only the files the change touched, or delete it first.

## 13 Dec 2026, worker (cse_014eaiScpSRxfZa7eBhNkXgQ): the fixed read is the procedure

38 of 39 sessions in 24 hours closed context-full, median 18 minutes; 16 of the 17 newest filled-by notes name the 85,822-character procedure first. Filed ops/improve/proposals/2026-12-13-procedure-core-and-annexes.md (core of about 22,000 characters, annexes read per step). Method line added: read the Control row with fieldIds (14,328 characters of ignored fields per whole-row read). The 13 Dec 09:42Z method lines: kept; they did not move the median.

## 14 Dec 2026, supervising session: the fixed read, the status and the honest close

Joseph, 13 Dec: "worker sessions are still frequently exhausting their context"; "Maximize meaningful output per hour, token, and dollar"; "Distinguish genuine productivity improvements from simply reducing reported usage." Baseline, the 24 hours to 14 Dec 00:23Z: 54 sessions, 19.2 session hours, median 15 minutes, 41 under 30 minutes, every one closed context-full; 102 tasks, 66 stock items, 53 sprints that built and 7 that did not; 10.7 deliverables per session hour; 0 tour requests, 3 tour-form views, 15 qualified visitors in 7 days. Each session began by reading about 138,000 characters before any work: the Control row (100,150, of which 85,822 the procedure and 12,500 two dead fields), the first status (29,300) and the plan print (9,100).

Changed (helper 4.12, procedure v5, all tested on a copy of the live state before the push): the procedure's text is unchanged but lives in a core (28,860 characters) and eight annexes read per step, with the helper refusing the record of a step whose annex was not read; the status carries the plan in short and prints less on later calls; `handover` is a close of its own after three empty sprints in a row, so that context-full means a full context again; the quotation checker can write its report to a file; `research WORD` finds what earlier sessions wrote. Expected start of a session: about 57,000 characters plus the annexes of its step (keep 4,767, build 12,733, review 7,429, monitor 9,811, package 9,896, fallback 7,805, outreach 2,756).

What decides whether it stays: output per session hour (10.7) and the share of sessions that reach 30 minutes, read 15 Dec on the first full window day, beside tour-form views and visitors. Fewer characters with less built is not an improvement and is reversed. Not done yet and continuing: the ten standing rules are 9,258 characters at every start (which of them belong to one step only); the outreach annex still carries the disclosure line of 27 Nov, which the rule DISCLOSURE AND BRAND overrides; the real cap on output is what the operator ships a day (50 emails, one post, one package), not what the worker can prepare.

## 15 Dec 2026: CAPACITY, NOT A QUOTA (owner, 14 Dec 17:53 Chicago)

Found, 24 hours to 14 Dec 23:55Z (`efficiency`): 5.33 of 14.0 session hours ended in "lab: nothing found" (38%; 10% on the 11 to 12 Dec baseline day); 134 helper refusals; 38 sessions, median 15 minutes, 27 closed context-full. The lab log of 15:09 to 23:54Z: 60 sprints, 59 offered beyond cadence, each lens four times in nine hours; 40 "built" in 60 minutes in all, mostly a small task or a note; 20 empty in 210 minutes. The queue held no ready task (50 waiting on data, 5 on the owner, 2 blocked) and the stock stood at 226 to 266 ready against 40 to 50 shipped a weekday. Cause: three rules of 11 to 13 Dec written to fill the hours (the lab always on, a ten-minute floor on an empty sprint, a close refused while a lens could be offered). The worker named each of them in its proposals of 13 and 14 Dec.

Changed (state only, helper 4.12.3 unchanged): the lab on cadence; cadences by how often a lens's evidence changes; partners and channels ask the placements question; the stock three days deep and filled by placements; standing rule HOURS AND ORDER replaced by CAPACITY, NOT A QUOTA; ops/strategy/SCORECARD.md.

Numbers to move, and reads: nothing-found under 10% of session time and refusals under 20 a day (16 and 21 Dec); placements 4 or more and referral visitors 10 or more in the 28 days to 11 Jan 2027. Kept only if tour-path steps and placements do not fall.

Undo: planner/project_discovery/always_on true and cadence_hours from cadence_was_hours; planner/stock/days_ahead from days_ahead_was; retire the new standing rule and un-retire HOURS AND ORDER.

## 15 Dec 2026, daily check: verdicts

- procedure-v5: KEPT. Characters per session 163,021 to about 88,400 (14 Dec) and 82,286 since; reviews as deep (193 of 193 quotations on the package of 14 Dec). The median session and output per hour did not rise on 14 Dec; the cause was the always-on lab, replaced that night.
- status-diet-2: partly, kept. status-first-call: partly; a first status is 30,504 characters with neither how-text; the ten standing rules are 9,269 of it.
- handover: superseded by lab-on-cadence. empty-searches: failed (38% against a target under 5%) and replaced by lab-on-cadence.
- First nine hours on cadence (15 Dec 00:08 to 09:40Z): 5 sessions, each closed no-worthwhile-work with a next due time; three priority tasks done in 5, 25 and a few minutes (six follow-ups carrying ranked guides, the discharge-channels map with a printable, the attribution inventory); no refusal for an open lab; idle between due items. Read in full on 16 Dec.
- New: steps-by-channel (the worker's proposal): attribution_read.py as the standing read; the printables' tour line tagged per sheet.

## 16 Dec 2026: the day after CAPACITY (supervising session, on the owner's message of 15 Dec 22:15 Chicago)

- Measured, window of 15 Dec: 18 sessions, 5.52 session hours, 14.3 deliverables a session hour, 13 refusals; discovery 0.2 hours in all (14 Dec: 7.5 hours, 5.3 empty). Gaps: 225 and 157 minutes with nothing allowed, six shorter waits for dated checks.
- Causes: (1) all sixteen lens clocks carried the stamps of 14 Dec 21:28Z to 23:54Z, so no lens was due before 17 Dec 22:05Z; (2) the opportunity look was rested 12 hours at 15:53Z by a close that skipped it, and 24 hours at 03:58Z by a night watch; (3) the standing rule said to close at once with nothing eligible, and the look was read as filler under it (the skip of 15 Dec 00:14Z quotes the rule).
- Changed (state only; sandbox 18 of 18, /home/claude/mig/day1215/sim1216.py): rests 3 h then 6 h and the rest lifted; twelve lens clocks spread; rule CAPACITY and project_discovery.how reworded. Key look-when-queue-empty, read 19 Dec; lab-on-cadence judged partly, corrected.
- Evidence handed to the worker (NEXT.md section 5) and one proposal task: the own-line loop (18 answers to 41 questions about an organisation's own line; 3% to 7% for every other kind).

## 16 Dec 2026, daily check: two verdicts, one line retired, the inbox proposal accepted

- quotecheck-out: KEPT. 447 characters reach the builder for a guide with 22 quotations (35,173 go to the file); none of 29 filled-by notes since the change names checker output.
- evening-tail: PJ30 at up to three pages a day kept; the measure (output in the last two window hours) retired, overtaken by the capacity regime and by the opportunity look.
- Method line retired: the context number at a context-full close. 22 of 26 closes answered 'no meter shown'; a session cannot see one. The filled-by note stays.
- The worker's proposal 2026-12-16-inbox-priority: ACCEPTED. Its test, run by hand: the two substantive new-thread messages of the last eleven days were recorded by the pass, beyond the letter of check c; two link pitches were not. The text now says what the sessions did, and every message gets a priority. Key inbox-new-threads, read 30 Dec.
- The window of 15 Dec in one line: 17 sessions, 5.5 hours, 14.4 deliverables per session hour, 13 refusals; no fault. The settings of 16 Dec 04:36Z (the look at an empty queue, lens clocks spread) get their first read on the evening of 16 Dec.

## 16 Dec 2026: the privacy page and the monitoring

- The owner approved correcting the privacy page's disclosure of short tags in links (his words: owner_decisions 2026-12-16T15:05Z).
- Verifying the wording against the code and against our own practice showed a gap that is not about tags: the monitoring read single request details to count distinct visitors and noted single visits by area and minute, while the page says actions are counted, not people. Corrected in the practice, not in the page: totals only, from 16 Dec (standing rule; the scorecard marks the series break).
- Lesson for every later change: before a new tag kind, a new counted step or a new way of reading traffic is built, read the privacy page and the home page's sentences on counting first; the page is the owner's and the practice follows it.

## 17 Dec 2026: the false alert, the owner's review rule, two helper lines

- 16 Dec, 20:58Z: a monitor counted three counter files fetched by the operator's own live check as a form submission and alerted the owner. Under the totals rule a monitor can no longer sort out single requests, so the filter has to be in the read itself: every /t/ step is counted with UserAgentCategory = browser, and a tour request is its notification email or a POST answered 200 on /api/plan-visit (standing rule 19; metrics.tour_path_read). The owner asked for an investigation and then for one marked test: the form saved and its notification arrived one second later (owner_decisions 2026-12-16T22:37Z, 22:50Z, 23:02Z). Lesson: when a rule removes a way of reading, check which false signals that way of reading used to remove.
- The owner, 16 Dec: no redesign of the form or the assessment from conversion numbers; reviews at 25, 50 and 100 genuine tour-form views (2 on record). A method line now carries it; it took the slot of the research-lookup line.
- research-lookup, read 17 Dec: NOT SHOWN, the method line retired. Of 60 lab sprints since 14 Dec one names an earlier-dated file in its result; the two investigations that reused earlier looks had been told to in their task text. The helper cannot count the command's use, so the line's own effect cannot be told apart. The command stays in the helper.
- Helper 4.12.4, on the worker's proposal of 16 Dec: status characters are counted where they are read (a digest call counts 1,200 and its full output is counted as kept in a file). Baseline 16 to 17 Dec, every call counted in full: 15,120 characters a call over 84 calls. Key status-chars-at-the-reader, read 24 Dec.
- The regime's first full day (24 hours to 17 Dec 09:43Z): 27 sessions, 8.0 hours, 7.25 built against 0.87 that found nothing, discovery about 1 hour, 16.2 deliverables per session hour, 5 context-full stops. Within the targets; the looks added two page topics and nothing that is not a page. Verdict 19 Dec.
- One session in 72 closed with no annex on its record and 19 helper calls: its meter had been reset mid-session (its first explore had passed the gate). Not counted as a fault; a second case within a week gives the gate a fallback to the controller's core.

## 17 Dec 2026, day block: the Facebook rule read, the tour-path line, what fifty emails showed

- Facebook, read at the time the rule set (17 Dec 15:30Z): 4 genuine visits from the posts of 13, 14 and 15 Dec; the threshold was fewer than 3. KEPT: daily posting stays. The yield is a third of November's, so the rule's next reads stand (five posts in a row, three posts with no visitor in one group).
- Scorecard line 5 still carried the ten-view trigger of 14 Dec and a per-visitor reading. It now carries the owner's rule of 16 Dec (reviews at 25, 50 and 100 genuine tour-form views) and the totals rule.
- Fifty emails, one round: nineteen stored texts needed a correction before they could go (two British spellings, seventeen guesses about the reader's own work stated as fact). The check for the first exists and missed one; there is no check for the second, and a word list would not catch it. It goes to the worker as a writing rule in ops/operator/NEXT.md section 2, and is read again on the next round: fewer than five such corrections in fifty texts would show the rule arrived.
- The same read, corrected the same day: by tag alone the three posts brought 2 visits (the worker's count); by Facebook-referred visits to the posted guide in its first 48 hours, 4. The result sits on the threshold. Decision: the seasonal posts already prepared go as scheduled through 22 Dec, then the scorecard's own rule decides; the second way of counting is the one used from now on, written beside the tag-only number.

## 17 Dec 2026, the owner's instruction on rules: no clock of our own (helper v5.0)

- The owner, 17 Dec 11:09 Chicago: governing rules are his; no cooldown, waiting period, research limit or strategy restriction that he did not authorize; no artificial productivity targets; nothing replaced under another name.
- Found: at 17:17Z every planning lane was cooling, backlog discovery was resting until 18:08Z, the lab offered one lens by cadence, 19 stock classes were closed for 14 days; a session closed after three minutes with nothing offered. The worker had used 3.0 of the window's first 5.3 hours.
- Changed: the helper (v5.0) has no cooldown, rest, cadence gate, daily cap or doubling retry, and no close that forces sprints. The lab is always open; a session that says nothing is worth doing has looked first, and Make looks again at its next 15-minute check. Texts brought in line: three standing rules, the lab's and the stock's instructions, annexes fallback, keep and outreach, the scorecard (lines 3, 4, 7), the growth loop, the operator's notes. New: ops/GOVERNANCE.md.
- Kept: everything the owner set or named (the list is in ops/GOVERNANCE.md).
- Measured by: what the looks ship and what that brings (placements, visits, tour-path steps); hours are reported, never a target. Baseline: 17 Dec to 17:17Z as above. Reads: 19 and 24 Dec. If empty looks pass a third of session time on two days, that goes to the owner as evidence with a recommendation; no brake is added here.

- 2026-12-18 package-one-cut: kept (18 Dec). Ready at the 15:10 UTC block on 16, 17 and 18 Dec; one cut on 18 Dec, four on 17 Dec without lateness. Evidence, not a rule.
- 2026-12-18 ACQ-1356 compounding report: new ops/tools/compounding.py (read-only; labels verified, estimate, incomplete, automated). First output ops/research/compounding-2026-12.md: older pages ~133 search impressions per page against ~47 for younger (estimate); outside listings 0 and 1 tagged visits (incomplete); 0 genuine tour requests (verified). Proposal ops/improve/proposals/2026-12-18-compounding-headlines.md.
- 2026-12-19T09:47Z no-clock-of-our-own: kept (2026-12-19): no hour of 18 Dec was idle because of a cooldown, a rest or a cadence gate; none exists since 17 Dec and the lab offered a lens at every look. Sessions ran 5.4 of the window's 16 hours: 4.6 hours ended in something built, 0.8 hours in looks that found nothing, which is 55% of the time spent on looks (lab, stock, discovery) and above the third expected. The idle hours have another cause: 20 of 24 sessions closed for lack of work after a median of 9 minutes, and the next start comes 15 minutes after such a close on Make's 15-minute grid (the supervising session's number, the owner's to change; ops/GOVERNANCE.md). Since helper 5.1 the closes give reasons: 'needs-evidence' 18 times (the same Search Console read of 16 Dec; experiments with read dates from 21 to 30 Dec) and 'low-value' 21 times; 11 of 19 closes were followed within an hour by a session that built. EVIDENCE, NO BRAKE AND NO TARGET: what would feed the looks is fresh evidence (a Search Console read before 23 Dec, which the supervising session can supply), the owner's open decisions (five ledger entries wait for him) and the day's package shipping the open review pull requests. Next read 24 Dec.
- 2026-12-19T09:47Z lens-operations: kept as a lens, the count as evidence only (2026-12-19): five changes with a number each were recorded by sessions between 12 and 19 Dec (status-first-call, lab-on-cadence, stock-by-placements, lens-questions-placements, facebook-daily-posting-read); three have a verdict and two wait for their read days (26 Dec, 11 Jan). That is the five expected by 19 Dec, not one a day; a day without a measured improvement is not a fault and nothing is made up to fill it (owner, 17 Dec: no artificial productivity targets).
- 2026-12-19T15:44Z no-clock-of-our-own: CORRECTION (2026-12-19T15:44Z, supervising session): this verdict left out one late start. On 18 Dec, 175 minutes of the working day (21:46Z to 00:41Z) had no session: the session that closed at 21:46Z reported 216 minutes to Make instead of the helper's 15 (ops/GOVERNANCE.md, 19 December 2026; found and repaired by the owner's audit). The gap stood in this check's own list of gaps and was not read as a fault. So of the 636 idle minutes of that working day, 175 were one late start, and the rest were the short closes for lack of work described above. The check's tool now prints a late start inside the working day on a line of its own.
- 2026-12-22T09:52Z question-no-link-read: read 22 Dec 2026: 97 first emails of this kind went out from 14 to 21 Dec (ops/state.json actions whose kind says one question and no link). 5 were answered by a person, about 1 in 20; 5 were not delivered; 2 got an automatic reply. Of the 5 answers 3 were a no, 1 said it had nothing to add, and 1 was a referral organisation asking to be listed (that listing waits for the owner's yes). Nobody answered the question itself. So the question is answered at the rate of the offer (about 1 in 20, ledger EMAIL-OFFER) and far below the request to check an own entry (20 answers in 42); its one useful answer was a listing request. Evidence for ranking a day's emails, never a prohibition (supervising session, daily check).
- 2026-12-24T09:45Z no-clock-of-our-own: kept (2026-12-24): no clock stands and none held a start. In the 24 hours to 09:45Z there were 28 sessions, one every 30 minutes through the window, each with an end: 4.45 hours in sessions, of which 3.75 built something (27 tasks), 0.53 went to looks that found nothing and 0.32 to closing. Of the time on looks (lab and stock, 0.65 hours) 0.53 found nothing, far above the third expected on 17 Dec, and 17 of the 28 sessions closed after a median of 3 minutes. The cause is not a clock. Every stop statement names what would make a look worthwhile, and it is the same list each time: the owner's open decisions (the community pages of line D, a way of earning, line C), a Search Console read whose period ends after 27 Dec, and the operator's sends. A look that finds nothing costs about three minutes and about six of Make's operations (301 in the day, of which Make's own timers take about 141). Evidence for the owner in the morning message of 24 Dec; no brake is added here. Next read 7 Jan 2027. (supervising session, daily check)
