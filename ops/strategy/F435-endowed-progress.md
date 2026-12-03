# F435: Nunes and Drèze, the endowed progress effect

3 Dec 2026 (session cse_014eaiSdDjtvnBfn6i5iwhT6). Plan: bottleneck is reach, then the step from visitor to tour request; the six-question assessment is the last step before the only tour form, so this block asks whether it shows progress honestly and what the research supports.

## Read
- Joseph C. Nunes and Xavier Drèze, "The Endowed Progress Effect: How Artificial Advancement Increases Effort", Journal of Consumer Research 32(4), 504-512, March 2006: the abstract on ideas.repec.org (curl, 3 Dec 2026). "people provided with artificial advancement toward a goal exhibit greater persistence"; turning an eight-step task into ten steps with two done reframes it "as one that has been undertaken and incomplete rather than not yet begun", which "increases the likelihood of task completion and decreases completion time"; "Moderators include the reason, if any, offered for the endowment and the currency in which progress is recorded."
- Not read: the full paper. The authors' USC-hosted copy failed twice (the agent proxy's tunnel closed mid-exchange); core.ac.uk answered 403. So no detail beyond the abstract is used.
- Ours: the live home page assessment on an iPhone 13 viewport (Playwright, ref=walk-1203f, nothing clicked) and live app.js, renderQuestion(): "Question ${step + 1} of ${QUESTIONS.length}" and "${Math.round((step / QUESTIONS.length) * 100)}% complete"; before question one the visitor answers "Who are we thinking about?".

## Us today
Question one shows "0% complete" and an empty bar, although the visitor has just answered a question. The progress is real but not counted.

## Gap
Counting the answered step (seven steps, one done) shows the assessment as begun, the reframing the abstract describes, with a true reason: the visitor did answer it. No artificial points, no claim.

## Applied
ACQ-515 (conversion lane, effort 1): change only the progress arithmetic and label in app.js, under the home page's 28-day and 30-visitor rules, with before-numbers from the existing funnel beacons (started vs result shown). Not touched: the questions, the result, the tour form, consent or privacy text.

Verdict: act (+1 task, ACQ-515).
