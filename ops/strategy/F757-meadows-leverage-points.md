# F757: Meadows, leverage points, applied to the outreach pipeline

Plan: today's bottleneck is reach (no tour request; 0 human replies to partner emails). This block asks where the system that produces reach piles up.

## Source
Donella Meadows, "Leverage Points: Places to Intervene in a System", her own text at donellameadows.org (read 4 Dec 2026): the twelve places, least to most effective, with #11 (buffers relative to flows), #9 (delays), #6 (information flows: "Missing feedback is one of the most common causes of system malfunction") and #5 (rules), and her warning that people often push a leverage point in the wrong direction.

## The idea
A system's output is set by its flows, not by the stocks behind them. Adding to a stock whose outflow is fixed changes nothing downstream and makes the stock age. The strong levers are the information that reaches the actor who controls the flow (#6) and the rules that define what counts as progress (#5); numbers and buffer sizes (#12, #11) are the weakest.

## Us today (ops/growth.json ready, read 4 Dec 2026 09:10Z)
- Stock: 32 email drafts and 20 post texts with status ready, plus 12 banked post texts and 10 drafts on hold. The oldest ready draft dates from 28 Nov.
- Outflow: 11 emails and 3 posts shipped from this list (operator's own record: 24 emails and 11 posts completed since 17 Nov in ops/state.json actions). The operator sends about 5 emails a day.
- Feedback: 0 human replies (cloud.json scoreboard.totals.org_replies), and the 1 Dec audit found the early sends defective (ops/research/outreach-email-audit-2026-12-01.md).
- The worker's sessions keep adding roster entries and proposals (F749-F754 this morning, six more checked entries, no sendable target).

## The gap
The worker pushes the weakest lever (#11, a bigger buffer) and pushes it the wrong way: at 32 ready drafts against about 5 sends a day the stock already covers six or more days, so each new draft waits longer and ages (dated hooks, seasonal posts past their not_after_utc). The missing lever is #6: what the sent emails and posts produced (reply, bounce, visitors by tag) should decide which kind of draft is made next, and that feedback is thin because sends are few.

## One test
For 7 days (to 11 Dec 2026), while ready email drafts number 15 or more, the worker adds no new email draft or roster proposal and spends that time on inspection of what went out (I07, I03) and on pages; measure: days of stock (ready / sends per day) and the share of ready drafts older than 7 days. Kill: if the operator's send rate rises above the stock's growth, lift the hold.

## Applied this session
A dated stock rule was appended to ops/growth.json limits (ready_stock_hold) with the counts above, so that the next session that prepares outreach reads it first, and a line went into ops/cloud.json log for the supervising session.

## Needs Joseph
Nothing.

## Not applied, and why
- Raising the send rate: sending is the operator's, within its own limits; the worker never sends.

Verdict: act.
