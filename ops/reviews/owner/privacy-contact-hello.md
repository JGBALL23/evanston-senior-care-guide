# Privacy notice: removal address hello@ (pull request #445)

**Your decision (20 Dec 2026, 11:32 Chicago):** "Verify hello@ with a test email and prepare the privacy-notice change as a separate held pull request."

**What it changes:** the address under "Asking to be removed" on /privacy.html, from norvenph@gmail.com to hello@evanstonseniorcareguide.com. The date at the foot of the page becomes "Last updated: 20 December 2026". Nothing collected, counted or stored changes, and the tour notification is untouched.

**Checked:** a test message to hello@ arrived (17:35:47Z). All 24 suites pass on the branch, and on a scratch merge with #444 (no conflicts).

**When it goes live:** in the same package as #444 (the footer and the sourcing page), once the gates in ops/operator/sender-transition.md have passed. It is in controller/package/excluded until then.

**If you would rather keep the old address on this page:** close #445; #444 does not depend on it.

**Supervising session, 20 Dec 2026, evening:** the gates have passed (the operator reads the new mailbox, 19:27Z; the worker reads it, 19:42Z; the test message to hello@ arrived, 17:35:47Z). #444 rides in the package of 21 Dec. #445 is merged as its own pull request right after that package, in the same publish, because no package cut by the worker may carry a change of the privacy notice. One commit was added to its branch (963d312c): the dated note in the page's source now says 'the earlier Gmail address' instead of spelling it. The visible notice is exactly as described above, and node test.js passes 838 of 838. **To stop it:** say 'hold 445' or close #445 before the day block of 21 Dec (15:10Z, 09:10 Chicago).

**Supervising session, 21 Dec 2026:** merged at 15:21Z as its own pull request, right after package #449 (15:16Z), on a tested tree (every suite, 381 of 381 in the browser, test.js 838 of 838). Live since 15:34Z: the notice names hello@ three times and no Gmail address; the same check found all 269 published files equal to main. No 'hold 445' was on record.
