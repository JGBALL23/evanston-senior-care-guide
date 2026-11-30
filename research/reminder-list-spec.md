# Opt-in reminder list: specification (PJ10 step 2)

ESCG worker, session cse_014eaiSfB6D77P4U5AcVa1tP, 30 Nov 2026. Project PJ10 "Keep the visitors who are not ready yet". This is a specification for a review pull request against main. Nothing here is built, live or sent. It goes live only after Joseph names the postal address the emails will carry.

## Why it is worth building

- **Visitors leave with no way back.** 23 to 29 Nov 2026: 33 genuine visitors, 1 tour-form view, 0 tour requests (ops/cloud.json scoreboard.daily on ops/operator-state).
- **Step 1 is the no-data version.** Review PR #113 adds a calendar file and a Google Calendar link (nothing collected). The list is the step for a family who would rather get the checklist by email and one reminder.
- **Joseph's word, 29 Nov 2026, on the list:** "the email list yeah you can do whatever it takes to get more eyes".

## What exists on main today (read 30 Nov 2026)

- **netlify/functions/plan-visit.mjs**
  - Writes each tour inquiry to Netlify Blobs (store `visit-attribution`, key `visits/<iso>__<uuid>.json`) with a server timestamp and id.
  - Stores the consent sentence word for word, with `CONSENT_VERSION` and `consentedAt`; test.js asserts that the form copy in app.js and the stored sentence are identical.
  - Refuses everything unless `PLAN_VISIT_COLLECTION_ENABLED === "true"` (the fail-safe default).
  - Rejects forbidden keys outright (`REJECT_KEYS`).
  - Notifies through Resend only when `RESEND_API_KEY`, `PLAN_VISIT_NOTIFY_TO` and `PLAN_VISIT_NOTIFY_FROM` are all set; otherwise it reports `not_configured`.
  - Addresses live in environment variables, never in the repository.
- **netlify/functions/retention.mjs and retention-daily.mjs**
  - A 180-day purge, run on every submission and `@daily`, that writes a dated receipt and flags (never deletes) unreadable keys.
- **The privacy notice (_dist/privacy.html)**
  - Lists exactly what the tour form collects ("That is everything.").
  - Names Resend.
  - States 180-day deletion and its two honest limits.
  - Gives a removal address answered within 30 days.
  - Has a closed list of tallies ("That is the whole list.").

## The law the emails must meet

FTC, CAN-SPAM Act: A Compliance Guide for Business (https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business, read 30 Nov 2026):

- "Your message must include your valid physical postal address."
- "You must honor a recipient's opt-out request within 10 business days."
- "Any opt-out mechanism you offer must be able to process opt-out requests for at least 30 days after you send your message."
- "you must disclose clearly and conspicuously that your message is an advertisement". The guide also says: "If it contains only transactional or relationship content, its primary purpose is transactional or relationship."

The checklist delivered at the visitor's request is close to transactional. The January reminder that points back to a site offering a tour at Westminster Place may be read as commercial. **Treat both emails as commercial:** postal address, opt-out and a plain statement of what the email is, in both. The guide does not say that prior consent removes the advertisement disclosure, so the spec does not rely on that.

## The specification

### 1. Form

- **The field.** One email field and one button, "Email me the checklist and a January reminder".
- **The consent.** One sentence under it, shown and stored word for word. Proposed text:
  > Send the free tour checklist to this email now, and one reminder on the date I choose. Then delete my address. Nothing else is sent, and every email has a one-click unsubscribe.
- **The reminder date.** A date picker defaulting to Monday 11 January 2027, limited to 7 to 120 days ahead.
- **No conditions.** No pre-ticked box. Not a condition for the checklist link, the assessment or the tour form, all of which stay as they are.
- **Placement.** Under the reminder line of PR #113 on the homepage tour section only, at first.

### 2. Function `netlify/functions/remind-me.mjs` at `/api/remind-me`

- **Separate from the tour inquiry.** Its own store `reminder-list`, never `visit-attribution`, and its own enable flag `REMIND_ME_ENABLED === "true"`, defaulting to refuse with 503, as plan-visit does.
- **What it accepts.** Only `email`, `remindOn` and `consent`; any other key is rejected outright.
- **Validation.** Email checked with plan-visit's `EMAIL_OK`. `remindOn` must be a date inside the window.
- **The record.** `{id, email, remindOn, consentStatement, consentVersion, consentedAt, checklistSentAt, reminderSentAt, unsubToken}`, with `unsubToken` from `crypto.randomUUID()`.
- **The checklist email.** Sent through Resend at once.
  - Built from the same `RESEND_API_KEY`, with its own `REMIND_ME_FROM`.
  - Carries the checklist PDF link, a line saying who sends it and why ("you asked for it on evanstonseniorcareguide.com"), the standard disclosure, the one-click unsubscribe link and the postal address from `REMIND_ME_POSTAL_ADDRESS`.
  - **The function refuses to send** while that variable is empty. The address is never in the repository.
- **Success.** Reported only after the record is written and read back, as plan-visit does.

### 3. Scheduled function `remind-me-daily.mjs` (`@daily`)

- Sends the reminder to every record whose `remindOn` has arrived and `reminderSentAt` is empty, with the same footer.
- Deletes the record right after the reminder is sent.
- Deletes any record older than 150 days whatever its state (a stuck send never keeps an address).
- Writes a receipt like retention.mjs.

### 4. Unsubscribe

- **`GET /api/remind-me/unsubscribe?t=<token>`** shows a one-button confirmation page. **POST** deletes the record at once. A `List-Unsubscribe` header and `List-Unsubscribe-Post: List-Unsubscribe=One-Click` cover mail clients' own button.
- **A reply saying stop** goes to the operator's mailbox. The removal address already in the privacy notice handles it within the 10 business days the law allows.
- **The tokens keep working for at least 30 days after the last send.** After deletion the token simply finds nothing and the page says the address is already gone.

### 5. Privacy notice

A new section of its own, "The optional checklist and reminder email", listing exactly:

- the email address;
- the chosen date;
- the consent sentence with its version and time;
- the send times.

It also says:

- Resend carries the emails.
- The address is deleted after the reminder, on unsubscribe, or after 150 days at most.
- It is never shared with Westminster Place and never joined to a tour inquiry.

No existing sentence of the notice is weakened or removed. The tally list stays as it is: the list adds no tally.

### 6. Tests, as the inquiry tests do

- **Consent text.** The form copy and the stored consent sentence are identical.
- **Rejections.** Unknown keys are rejected; the function refuses while disabled and refuses to send without a postal address.
- **Footer.** Every email body contains the unsubscribe link, the postal address placeholder and the disclosure.
- **Deletion.** A record is deleted after its reminder and on unsubscribe, and the 150-day sweep deletes anything older.
- **Separation.** No write ever goes to `visit-attribution`.
- **Privacy notice.** The notice's new section matches the record's fields.

## What only Joseph can supply

- **The postal address** the emails carry (a street address, or a post office box or private mailbox registered under postal rules). Until he names it, the pull request is built and tested but `REMIND_ME_ENABLED` stays unset, and line 1 of the daily report says so once.
- Setting the three environment variables is a Netlify setting: the supervising session's, not the worker's.

## Measurement and the kill rule (from PJ10)

- **Measured:** sign-ups (records created, counted from the receipt, never listed), return visits carrying `ref=em-remind`, tour-form views and tour requests from them.
- **Kill rule:** by 28 Feb 2027, fewer than 5 reminder clicks and sign-ups together, or no return visit with the reminder's tag. Then the list is switched off and every record deleted.
