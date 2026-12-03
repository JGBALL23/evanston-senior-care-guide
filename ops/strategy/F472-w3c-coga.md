# F472: W3C, Making Content Usable for People with Cognitive and Learning Disabilities (COGA)

3 Dec 2026 (session cse_014eaiSdDjtvnBfn6i5iwhT6). Plan: a parent or tired adult child who can follow the assessment to its result reaches the step before a tour request; this block checks the assessment against COGA's patterns.

## Read (3 Dec 2026, curl; w3.org/TR/coga-usable)
- Objectives and patterns list; 4.2.4 "Make Each Step Clear" ("In a multi-step process, this includes showing: the steps completed, the current step, the steps pending"; it helps "Someone with early stage dementia [who] is interrupted"); 4.5.2 "Let Users Go Back" ("The standard back button is the best way to do this as it is familiar to the user. Many users will try the back button first. The user should never lose their work if they press back.").
- Ours: live assessment on an iPhone 13 viewport (Playwright, ref=walk-1203f, a test walk): "Question 1 of 6", a progress bar, one question per screen, an in-page "Previous question" button (4.2.4 met, except the uncounted first step, ACQ-515). Test: arrived from another page, chose "I'm helping a parent", answered question 1, pressed the phone's Back: the browser left the site entirely and the answers were gone. Live app.js has no pushState or popstate handling.

## Gap
The most clearly broken pattern is 4.5.2: the Back button most people try first throws away the assessment.

## Applied
ACQ-522 (conversion lane, effort 2): make Back step through the questions with answers kept (history state, page memory only), app.js only, under the home page rules, tested on a phone; can share a PR with ACQ-515. The tour form, consent and privacy text are untouched.

Verdict: act (+1 task).
