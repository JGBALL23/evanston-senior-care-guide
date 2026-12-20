# Privacy notice: removal address hello@ (pull request #445)

**Your decision (20 Dec 2026, 11:32 Chicago):** "Verify hello@ with a test email and prepare the privacy-notice change as a separate held pull request."

**What it changes:** the address under "Asking to be removed" on /privacy.html, from norvenph@gmail.com to hello@evanstonseniorcareguide.com. The date at the foot of the page becomes "Last updated: 20 December 2026". Nothing collected, counted or stored changes, and the tour notification is untouched.

**Checked:** a test message to hello@ arrived (17:35:47Z). All 24 suites pass on the branch, and on a scratch merge with #444 (no conflicts).

**When it goes live:** in the same package as #444 (the footer and the sourcing page), once the gates in ops/operator/sender-transition.md have passed. It is in controller/package/excluded until then.

**If you would rather keep the old address on this page:** close #445; #444 does not depend on it.
