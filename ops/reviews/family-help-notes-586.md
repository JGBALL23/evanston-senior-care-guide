# Reader check of pull request #586: three wordings on the request for help (follow-up to #581)

Task ACQ-1973, session cse_014eaiSaZRjshyKXdEvaoXAg, 28 Dec 2026. This session did not write #586 and made none of the readings of #581.

Head received and checked: 2921d417a201a7b234fe21dfe745fddd874d1c09 on claude/family-help-notes-20261228, one commit on top of #581's checked head 880371731bdc.

## (1) Address and phone come from the State's record
- The new sentence (limits part of the answer, /help/ in both places, "Where the facts come from" on /help/) and the new line in the price page's sources.
- The State's facility lookup (llcs.dph.illinois.gov, read in a browser this session) for the two places notes 1 and 2 of ops/reviews/family-help-581.md name for another number or address on their own site: the Morton Grove entry (lookup by its street address) shows the same street address and phone as the entry; the Northbrook entry (lookup by its operator's name) shows the same street address and phone as the entry. Both entries hold the State's values: the sentence is true of them.
- The three Evanston places with independent living only (data/printed-prices.json, only_independent): each address in the data file is the one printed on that place's own site, read this session (its home or contact page). The new sources line is true of them.

## (2) The Carrington at Lincolnwood's price note
- Its own pricing page (read this session) prints the assisted living studio "FROM $7,100/MO.*" and the footnote "*Assisted Living Care Options and Rates Vary Based on Individual Needs". The entry now says "studio; its page says care options and rates vary with individual needs": the figure, the apartment and the attribution agree. Wording note (written down, not changed): it is a paraphrase without quotation marks ("vary with" for the page's "Vary Based on"); its meaning is the page's.

## (3) The mailbox message of the no-answer case
- netlify/functions/find-help.mjs takes requests only while every entry is read twice (PLACES.every(readTwice)); answer() in help-answer.mjs then stops (Stop) for a place's record read more than MAX_AGE = 31 days before today (or dated after today), and for choices the request handler has already refused. So, while open, the one Stop that can reach the message is a record older than 31 days, which the new message names. Wording note (written down, not changed): an unexpected error (not a Stop) also leaves no answer, and the message would then give the same reason; the console line differs. Not a fact defect of the case the text describes.

## (4) The diff against 880371731bdc
- 11 files, 30 insertions, 16 deletions: the one price note (data and the function's built copy), the one LIMITS line, the "Where the facts come from" line, the one mailbox line, the one sources line (builder and built pages), and two added checks in tools/test_find_help.mjs. No other entry's value, no reader mark and no check is touched or weakened (check-guides.js and test.js are unchanged; the test file only adds).
- Suites at 2921d417a201: tools/test_find_help.mjs 91 passed, 0 failed; check-guides.js 12709 passed, 0 failed; test.js 863/863. node tools/build_help.mjs and node tools/build_prices.mjs rebuild the committed pages byte for byte (clean tree).

## (5) One answer for Lincolnwood, read as a family would
- Printed with the command of point 5 of the private row (assisted living, Lincolnwood, 1 to 3 months, $5,000 to $7,500, own funds). Two places, alphabetical; each starting price is called one, with its page and day; the total is set apart; the new limits line reads plainly after "the prices printed on the day they were read"; "passed to no community" and the disclosure stand. Nothing ranks or presses. No line a place could fairly object to.

No fact differed: no commit on the branch.

VERDICT: PASS at 2921d417a201a7b234fe21dfe745fddd874d1c09
