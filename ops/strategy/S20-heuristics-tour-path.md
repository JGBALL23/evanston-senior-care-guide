# S20: the tour path on a phone, against the ten usability heuristics

Worked 1 Dec 2026 by the ESCG worker (cse_014eaiScovS4XD9jwFboYvDL). Verdict: **watch**.

## Source
- Nielsen Norman Group, "10 Usability Heuristics for User Interface Design" (nngroup.com/articles/ten-usability-heuristics, read 1 Dec 2026).

## The idea
Ten general rules of thumb: show status, speak the user's language, give exits and undo, stay consistent, prevent errors, let people recognize rather than remember, allow shortcuts, cut what is not needed, explain errors plainly with a way out, and keep help short and at hand.

## Us today (live path on an emulated iPhone 13, beacons blocked, 1 Dec 2026; main 71be59e app.js read for what the walk could not show)
| Heuristic | Finding | Verdict |
|---|---|---|
| 1 Status | "Question N of 6", a percent and a progress bar (app.js renderQuestion) | passes |
| 2 Real-world language | plain questions; "Think about the last few months, not the worst day" | passes |
| 3 Control and exits | "Previous question" on every step, "Change who this is about" on the first | passes |
| 4 Consistency | the one action has five names: "Start" (header), "Start assessment", "Start the 6 questions" (home), "Try the free six-question assessment" and "Take the free assessment" (guides) | weak |
| 5 Error prevention | the form names what is missing before anything is sent | passes |
| 6 Recognition | the result explains which answers produced it | passes |
| 7 Shortcuts | home shortcuts (costs, how people pay, ask about a tour); "Ask about a tour" goes straight to the form | passes |
| 8 Minimalism | on the branch walked (no significant needs) the result page is about 13,700 px, some 20 screens, with the form about 3 screens below the first result block (S03) | weak |
| 9 Errors | an empty submit lists, in plain words: "Add a first name. Add a last name. Add a phone number or an email address. Tick the box to give permission to send your details." | passes |
| 10 Help | "Why this is private, and what the result is" opens in place | passes |

## The gap
Two weak points: one action under five names (4), and a long result (8). The second is mostly content the rules require (disclosure, costs with sources, privacy), so the cheaper fix is the first.

## One test (not started)
One name for the assessment everywhere a visitor meets it, the one S07 and S16 point to ("Which care fits? 6 questions"). Metric: assessment starts per genuine visitor. Kill: 30 days or 60 guide arrivals with no rise.
Why it waits: the header and home labels sit in site-wide files (nav.js, index.html), and on main it is a conversion change that waits for 30 genuine visitors at the step (PJ05 from 5 Dec). It joins S07 and S16 as one change when it reopens.

## Needs Joseph
Nothing.

## Reopens when
PJ05 shows 30 genuine arrivals at the assessment step or on the guide pages.
