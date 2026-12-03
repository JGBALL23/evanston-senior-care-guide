# F461: Invisalign's first step before a consultation

3 Dec 2026 (session cse_014eaiSdDjtvnBfn6i5iwhT6). Plan: the step from a finished assessment to a visit request is where families stop; this block reads how a company that sells a costly, uncertain decision online lowers the first step, and takes one mechanism (not words).

## Read (3 Dec 2026, Playwright, public pages only; nothing entered)
- invisalign.com/invisalign-smile-quiz (from /smile-assessment): "Is Invisalign treatment right for you?"; a counter "1/5" shown on the very first screen, whose question is "Tell us who you are." (I'm an Adult / a Teen / a Parent): the who-is-this-for question counts as step one of five.
- invisalign.com/find-a-doctor: a ZIP code and an age band only, "Search now"; above the search it says what the visit gives you ("Create a precise 3D scan of your teeth and give you a sneak peek of your new smile", "Analyze your scan", "Monitor your progress").
- The quiz was not answered past the first screen and no doctor search was run.

## Us today
Our assessment also asks who it is for first ("I'm exploring options for myself" / "I'm helping a parent or someone else"), but does not count that answer: question one then shows "0% complete" (F435, live app.js). The tour form is out of scope.

## Gap
The counting mechanism is exactly what ACQ-515 (F435, today) already proposes: count the answered audience step in the progress bar. Invisalign's quiz is a second, independent example of the same choice. The "what the visit gives you" line would sit next to the tour request and say what happens at a Westminster Place visit, which is a promise this loop may not make.

## Applied
Nothing new (the mechanism is queued as ACQ-515). Not applied: any "what a visit gives you" line (would promise for Westminster Place; near the form).

Verdict: drop (corroborates ACQ-515).
