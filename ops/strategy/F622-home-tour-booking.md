# F622: What home-tour booking sites say happens next

## Sources opened, 4 Dec 2026
- redfin.com/guides/live-video-chat-tours (curl, read): "Step 2: Select your preferred date and time." ... "Step 4: Once you submit your request, a Redfin representative will be in touch shortly to confirm your live video tour."
- redfin.com/news/redfin-book-it-now/ (curl, 200; article text did not render without scripts).
- Unreadable here: support.redfin.com "Scheduling a Tour" (403, bot wall), zillow.com tour pages and Zillow help (403). A browser walk was refused by this environment's permissions; not retried. Their wording is therefore not used.

## What the path does
Before the request: pick a date and time; optional notes. After it: a stated next step (a person confirms the time) and a rough "when" ("shortly").

## Us
The live tour form's thank-you text (app.js on main) says Joseph reads every inquiry himself and decides how to follow up. It names who, never when. Same gap as L02 (seniorliving.org, 1 Dec 2026): a second, independent field shows the same mechanism.

## Verdict: watch
Nothing to apply by the worker: the only missing piece is a promise about Joseph's own reply time, a fact only he knows. No date pick is proposed (it would change the tour form's fields). Reopens when Joseph states how fast he replies (one line in the package, from L02); then a review PR adds that one sentence above the button and in the thank-you text, outside the fields, consent and privacy text.
