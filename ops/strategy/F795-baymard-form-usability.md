# F795 Baymard Institute: unexplained personal-data requests and abandonment

PLAN: no tour request yet (PJ05 tour path). This block asks whether form-usability research names a fault on the step before, or at, our tour form.

## Source
Read 4 Dec 2026 on baymard.com: "Checkout Experience: Don't Require Seemingly Unnecessary Information" (Holst, 2012) and its successor "Always Explain Why the 'Phone' Field Is Required" (key takeaways and stats, 2025 data: 14% of shoppers reluctant to give a phone number, 39% of benchmarked sites require one without explanation). A search summary of "mark both required and optional fields" was seen; that article itself was not read.

## The idea
People treat a request for personal data they do not see a reason for as an intrusion; some give false data or leave. They forgive the request when the reason is stated next to it. The cure is to explain, make the field optional, or drop it.

## Us today
Read in main 209f38e app.js (the tour form, lines 504-600) and _dist/index.html:
- Phone and email are both optional, one of them required, with the hint "Give at least one, whichever you actually answer"; the purpose is stated above the form ("one way to reach you").
- The form says, before any field, that the six assessment questions asked for nothing and that this form needs a name, one way to reach you and a tick.
- The steps before it (assessment, checklist PDF, calendar reminder) ask for no name, email or phone number, and say so.

## The gap
None: the site already does what the research recommends. Marking each field required or optional matters for long forms by Baymard's own scope; ours has five inputs.

## Verdict: drop
We already apply it. Also, by rule, the tour form's fields, consent and privacy text are not the worker's to change.

## Needs Joseph
nothing

## Not applied, and why
Nothing to apply.
