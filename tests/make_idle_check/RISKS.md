# What could break the 24/7 Make plan (researched 29 Nov 2026, 17:40 to 18:00 UTC)

Owner, 29 Nov 2026 11:39 Chicago: "Can you research on what could fuck up the 24/7 make.com plan".
Marks: [M] checked by the supervising session itself, [W] taken from the worker's own records, [D] from the
vendor's documentation or press (links at the end), [E] an estimate.

## First live cycle of the idle check (all [M], Make history and record V3)

| UTC | Chicago | What happened |
|---|---|---|
| 16:48:28 | 10:48 | Controller run, 3 operations: session of 15:27 closed with work left, next session started at once |
| 16:52:42 | 10:52 | Controller run, 3 operations: session closed "stopped: no-worthwhile-work", 1 task done, own wait 51 minutes |
| 16:56:25 | 10:56 | Timer run, 4 operations: Make started a session anyway (3 min 43 s after the stop, not 51 minutes) |
| 16:56:56 | 10:56 | Controller run: that session reported "Nothing due" after 30 seconds; idle_streak 1, wake_at 17:26:56 |
| 17:41:25 | 11:41 | Timer run, 4 operations: next start (the 17:26:26 check came 30 seconds too early); session took the lock at 17:42 |

Make's half works. The session Make started at 16:56 had nothing to do [W]: the session before it had examined
six further page ideas and turned them down as already covered by live pages (Evanston home care, hospice,
adult day, senior apartments, independent living versus assisted living, "when is it time"), found the Life
Plan guide blocked by a state website it cannot read, and noted the day's limit of 2 email drafts for the
operator as used.

## Second live cycle, under the rule as revised at 17:48 UTC (all [M] unless marked)

| UTC | Chicago | What happened |
|---|---|---|
| 18:18:59 | 12:18 | Controller run, 3 operations, SUCCESS: session of 17:42 closed "stopped: no-worthwhile-work", 15 tasks done [W], own wait 30 minutes. Record V3 afterwards: wake_at 18:19:59 (one minute after the report), idle_streak 0 |
| 18:26:25 | 12:26 | Timer run, 4 operations: Make started a session 7 min 26 s after the stop (the worker's own wait would have ended at 18:48) |
| 18:27 to 18:32 | 12:27 to 12:32 | That session took the lock, planned a task of its own (ACQ-279, source "plan", a guide on getting a dementia evaluation near Evanston) and built the draft (commits c51a8204, 8ddb39d6, f620c15c on ops/operator-state) |

Not seen yet: the longer waits after two or more empty starts in a row (one empty start so far, at 16:56), and
a stop caused by the Claude plan's own limit.

## Ranked risks

1. The Claude plan runs out. Near certain every week once the worker really runs nonstop.
   - [D] Weekly limits were introduced in 2025 to curb subscribers running Claude Code in the background
     around the clock. Guidance then for the top Max tier: 24 to 40 Opus hours a week, 240 to 480 Sonnet hours.
   - [D] Scheduled tasks draw on the same subscription usage as chats; without usage credits, further runs
     are rejected until the usage window resets.
   - [M] The worker's own allowance (8 hours a day, 40 a week) was removed at 16:45 UTC on his word. The plan's
     limit is now the only stop, and it stops the outreach operator, the publish task, the daily check that
     merges, and his own chats at the same time.
   - [E] Up to about 2% of the weekly limit per worker hour (from the week of 23 Nov): nonstop lasts 2 to 3 days.
   - Levers, all his: pace it, pay for usage, or a cheaper model for routine sessions (the worker is on Opus 5.5).
2. There is not 24 hours of worthwhile work a day. Seen today, see above. The limits are outside Make:
   2 email drafts a day for the operator [W] against a referrer list of 31 organizations [W]; a state website
   the worker cannot read; search data that arrives once a week; posting slots.
3. Volume for its own sake gets the site demoted. [D] Google's spam policies name doorway abuse (pages built
   for similar searches that funnel visitors onward) and scaled content abuse (many pages made mainly to rank);
   the penalty is lower ranking or removal. On 29 Nov the worker opened five pull requests [M: #105 to #109]:
   three new Evanston pages (#105, #106, #109) and two updates to live guides (#107, #108). The worker's refusal to write keyword variants is the safeguard; do not weaken it.
4. Airtable's free limit. [D] 1,000 API calls a month per workspace; the first overage starts one 30-day grace
   period, after that calls over the limit are blocked until the 1st. [M] The worker's task prompt makes every
   session read its procedure from Airtable. [E] 2 or more calls per start; 10 starts by 17:45 UTC today;
   15 to 30 starts a day would cross 1,000 in December or January. Not measured yet (workspace settings page).
   Fix: procedure out of Airtable. That needs an edit of the worker task, which only he can make.
5. Preview feature, one account. [D] Scheduled tasks are a research preview; the fire endpoint runs under an
   experimental header; an expired GitHub connection makes the task skip runs and switch itself off after 72
   hours; a paused subscription puts tasks on hold until they are switched on again by hand; a session can
   stop on a permission prompt and wait. [M] Make recovers a silent session after 220 minutes.
6. Make itself. [M] 446 of 10,000 credits used since 27 Nov 18:39 UTC (two days, tests included); [E] 7,000
   to 8,000 a month. [D] At zero credits all scenarios pause until the reset; consecutive failed runs switch a
   scenario's schedule off, with an email. [M] Auto-purchase is off. The stall alert lives inside the timer,
   so nothing in Make watches the timer itself: the daily check must (added to its list).
7. Publishing depends on one daily check in the supervising chat. If the plan is used up, nothing is merged,
   so nothing is published. A backup check runs after Monday's reset.
8. Netlify. [M] Site plan code nf_team_dev, account opened 2 Sep 2022: the older free plan. [D] The newer
   free plan gives 300 credits a month at 15 per production deploy and pauses every site at zero. That rule
   does not seem to apply here; inferred from the plan code, the billing page was not read.

## Changed during this research

- Controller 7147057, 17:48:36 UTC: only a finished task (done above 0) earns the quick restart. Before, a
  session of 5 minutes or longer also counted, which would have restarted a session that works long and
  finishes nothing every 15 minutes without end. Waits after empty starts are now 25, 55, 115, 235, 475
  minutes so that the 15-minute check 30, 60, 120, 240 and 480 minutes later catches them (the first live
  wait of 30 minutes became 45). Not re-tested in a throwaway scenario; the Ignore handler keeps the worker's
  own wake time if the formula fails.

## Sources

- Claude scheduled tasks: https://code.claude.com/docs/en/routines
- Weekly limits, 2025: https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/
  and https://venturebeat.com/ai/anthropic-throttles-claude-rate-limits-devs-call-foul
- Airtable API limits: https://support.airtable.com/docs/managing-api-call-limits-in-airtable
- Google spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Make errors and credits: https://help.make.com/Introduction-to-errors-and-warnings and
  https://community.make.com/t/no-more-credits-to-execute-a-scenario/36444
- Netlify credits: https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/
