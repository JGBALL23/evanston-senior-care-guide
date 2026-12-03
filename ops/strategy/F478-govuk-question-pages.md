# F478: GOV.UK Design System, question, check-answers and confirmation pages

3 Dec 2026 (session cse_014eaiSdDjtvnBfn6i5iwhT6). Plan: the assessment is the last step before the result and the optional tour request; this block compares it with patterns tested on very large numbers of users, looking for a gap not already tracked (ACQ-515 progress, ACQ-522 back button).

## Read (3 Dec 2026, curl; design-system.service.gov.uk/patterns)
- Question pages: "make sure it's clear to users why you're asking each question"; "allow users to answer 'I do not know' or 'I'm not sure' if they are valid responses"; must include a back link, page heading and continue button; "Some users do not trust browser back buttons ... Always include a Back link component at the top of question pages"; a progress indicator only "If research shows it's helpful".
- Check answers: one page before the confirmation lets users see and correct what they entered.
- Confirmation pages: say "what happens next and when", give contact details and a way to save a record.
- Ours: live as.js: 25 answer labels across the six questions, none "I'm not sure", although the audience step lets an adult child answer for a parent; app.js: an in-page "Previous question" button below the options; the result shows "Why this result?" with the answers given (a check-answers view in effect).

## Gap
The clearest untracked gap: no "I'm not sure" answer where an adult child may honestly not know (being left alone for days, memory, medical needs). The back-link point is covered by ACQ-522; the result already lists the answers.

## Applied
A task for a design note and then a PR adding "I'm not sure" with a cautious scoring rule was offered to the gate and rejected (exit 5, "score 1.33 is below 2.00"); accepted. Nothing changed on the site.

Verdict: watch. Reopen if assessment completions are measured and show drop-off at a particular question, or a family's message says they did not know how to answer.
