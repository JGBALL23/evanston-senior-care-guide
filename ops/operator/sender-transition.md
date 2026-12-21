# Two sending addresses: the Gmail address and the guide's domain addresses

Prepared 20 December 2026 by the owner's audit session for the supervising session (the only sender) to adopt. It is a reading of the owner's words that day (owner_decisions 2026-12-20T15:53Z and 2026-12-20T16:43Z), not a rule of its own. It does not replace send-pass.txt or form-pass.txt: everything there stays in force, and this file says only what is different. The domain OUTREACH address is in the private table (row "Email transition of 20 Dec 2026") and is not written into this repository. The public address is hello@evanstonseniorcareguide.com. Updated 20 December 2026, 20:54Z (owner_decisions 2026-12-20T20:54Z): his Gmail signature is removed from every automated email and reply from the domain mailbox, and a live check (gate 6) comes before the first send from it.

His words, 15:53Z: "I want to transition future outreach to our professional domain email while preserving all existing conversations, relationships and automations." "Ensure no missed replies, duplicate outreach, broken automations or unnecessary changes to existing workflows. Maintain our existing outreach safeguards and gradually establish the new domain's sending reputation." "Do not delete or disconnect the original Gmail account. Do not change public contact information or send test emails without my approval."

His words, 16:43Z: "Use hello@evanstonseniorcareguide.com as the public contact address once alias delivery is verified." "Use [the domain outreach address] for new outreach under the sender name Joseph Gonzales." "Preserve existing Gmail conversations, forwarding, and tour-notification functionality." "Verify that the worker and operator can monitor both inboxes before completing the transition."

## The three addresses

- The guide's Gmail address (the Gmail account, /u/5/ in your Chrome profile): every existing thread, as today. Its older second address receives the tour notifications. The Gmail account forwards a copy of all incoming mail to the domain mailbox and keeps its own copy.
- The domain OUTREACH address (the domain mailbox): new first contacts, in steps, under the name "Joseph Gonzales".
- hello@evanstonseniorcareguide.com: the public contact, an alias delivered into the domain mailbox. On the pages only once the gates below are passed (task ACQ-1455 builds the change; it stays out of every package until then).

## What was found on 20 December (read first-hand)

- The Gmail account: forwarding on, Gmail's copy kept; one filter (Make's alerts); spam is not forwarded. No sign that the domain mailbox forwards anything back.
- Since about 16:50Z the account has a SECOND set of Gmail tools, for the domain account (tools named mcp__Gmail_<id>__..., whose description reads "Account address: ..." on the guide's own domain). Read-only searches through them worked from the audit's conversation. A chat or a scheduled task has those tools only if that connector is turned on for it.
- At 16:50Z the domain account was still NOT signed in in your Chrome profile: a link naming it fell back to another account.
- Nothing had been written to hello@ yet (search of the domain mailbox, trash included): alias delivery is not verified.
- His own test from the domain address (15:39Z) shows the name "Evanston Senior Care Guide Gonzales". His instruction is "Joseph Gonzales".
- 20:32Z, the one test draft he approved (made through the domain account's Gmail tools, read back, deleted, never sent): its From line read "Joseph Gonzales"; all three links written into its body came back as google.com/url redirects (so nothing is sent through the Gmail tools, as before); the signature the tools added came through intact.
- The domain mailbox has his premium signature: logo, name, title, the guide's name, the address and a "free assessment" button. Every web link in it goes to the home page, which disclosure_check.py counts as a tour path. Gmail puts it into every new compose box (his two empty drafts of 16:36Z hold nothing else), so in an automated email it would stand below the P.S. and repeat the name lines. His decision of 20:54Z: it stays on the mail he writes himself and comes out of every automated email and reply.
- The hash record is not a full index of who was written: of the 303 recipient domains in Sent since 1 November, 2 have no matching domain_sha256 (the item was hashed from another domain of the organisation), and every organisation on a shared mail domain shares one hash. The Sent searches stay a required layer.

## The gates. Record each on the board line for this transition as it passes.

STATUS, 21 Dec 2026, 04:45Z: ALL SIX PASSED. 1: 20 Dec 19:27Z; 2: 19:42Z; 5: 17:35:47Z; 3, 4 and 6: 21 Dec 04:2xZ to 04:45Z, the audit's live check at his request (ops/state.json outreach.domain_live_check: account index 8, one sender identity named Joseph Gonzales, his signatures read and left as they are, a new email and a reply in dry run, nothing sent). By his words of 20 Dec 22:20 Chicago (owner_decisions 2026-12-21T04:20Z) the domain steps below are ACTIVE from the next send round.

1. YOU can read the domain mailbox with your own tools: one read-only search through the domain account's Gmail tools. Write the result in "applied" on owner_decisions 2026-12-20T16:43Z.
2. THE WORKER can read it with its own tools: its session note says "domain mailbox: readable". If it says "not readable", the board carries his one step (turn the connector on for the task ESCG Queue Worker (API)); nobody else can do it.
3. SIGNED IN: the domain account is signed in in your Chrome profile. Check at the start of a run in your own tab: https://mail.google.com/mail/?authuser=<the domain outreach address>. Signed in = the path is /mail/u/<n>/ and the title carries that address. If it lands on any other account, close the tab at once and read nothing there. A first-run prompt (terms, features) is his.
4. NAME: the domain address's sender name is "Joseph Gonzales". A draft made in that mailbox at 20:32Z already carried it; once signed in, read it back (Settings, Accounts, "Send mail as"). Only if it differs, set it there (edit info): his instruction of 16:43Z; it is the one setting any session changes in that mailbox.
5. ALIAS: a message written to hello@ is found in the domain mailbox (search to:hello@evanstonseniorcareguide.com through the domain account's tools). A test email needs his yes; no session sends one before it.
6. LIVE CHECK. His words, 20:54Z: "Once I sign into [the domain address] in the operator's Chrome profile, verify the live configuration before activating professional-domain outreach." Run it in your own tab as soon as gate 3 passes. Nothing is sent and no setting changes.
   a. Account: <n> from gate 3, and a compose window whose title carries the domain address.
   b. Name: gate 4's reading.
   c. Signature: Settings, General, Signature. Write down what is chosen for "For new emails use" and for "On reply/forward use". Read only: his signature stays as he set it.
   d. A new email, never sent. An items file with ONE item: tag live-check, to = the guide's Gmail address, subject "ESCG live check (not sent)", a body in the shape of a real first contact (a link to a general page with ref=live-check, the default line, his name lines, the P.S. last), url = the compose link on /mail/u/<n>/. Build: ESCG_DRY_RUN=1 ESCG_FROM=<the domain address> ITEMS=<file> python3 ops/operator/mkbatch_send.py <tab id> live-check. Run the batch up to and including its guard and take ONE screenshot of the compose box (no logo, no button, the P.S. last). Pass: "SIGNATURE CHECK OK live-check", "GUARD OK live-check". A window opened by the link gets no signature from Gmail (seen 21 Dec), so also insert his signature by hand (the compose toolbar's "Insert signature" menu, his new-email signature), run the batch's signature step and guard again: pass = "signature removed" and "GUARD OK". Then click the compose window's "Discard draft" button (find it by that label; never the Send button) and confirm through the domain account's tools that no draft of the check is left: Gmail's full-window compose stays on screen after a discard, and a scripted click does not close it.
   e. A reply, never sent. In the domain mailbox open the thread of his own test of 15:39Z (in Sent: "ESCG domain delivery check 1220"), click Reply, wait 5 s and run the output of python3 ops/operator/mkreply_pretype.py pretype. Pass: "REPLY BOX READY ...". Type ONE test line ("Live check line, never sent."), run the output of python3 ops/operator/mkreply_pretype.py presend (pass: "NO SIGNATURE IN THE REPLY") and check that the box holds exactly that line. Open the trimmed content and run presend again. Then click the reply box's "Discard draft" button; never Send, never ctrl+Return.
   f. Through the domain account's tools: no draft from this check is left (his own two drafts of 16:36Z are his: leave them).
   g. Record in ops/state.json, outreach.domain_live_check: {"passed": true or false, "at_utc", "from_sha256_16": the first 16 hex characters of sha256 of the domain address, "account_index": <n>, "name", "signature_new", "signature_reply", "new_email": the result lines, "reply": the result lines, "by"}. mkbatch_send.py builds no domain batch until this record says passed for that address. A check that fails: "passed": false with what failed, one sentence to Joseph in the day's line, and no domain sends.
   Run it again after any send or reply was blocked by a SIGNATURE error, once the cause is found.

- Outreach from the domain address may start when gates 1 to 4 and 6 have passed.
- The hello@ pull request leaves controller/package/excluded when gates 1, 2 and 5 have passed; it then goes into the next package.
- Until then every send goes from the Gmail account exactly as today.

## Which address sends what

- A thread that exists stays where it is. Follow-ups, thank-yous, next questions and every answer to mail written to the Gmail account's addresses are sent from the Gmail account, in the thread, as today. Never continue such a thread from the domain mailbox.
- A NEW first contact (an email, or a web form where a reply address is typed) moves to the domain outreach address in steps. What a step does not cover goes from the Gmail address as today, so the day's list, its order and its size do not change.
- Listings and any form whose address will be printed for the public: the Gmail address until the hello@ line is live; hello@ after. Then the 2-1-1 listing's address is updated through 2-1-1's own update route, and the two held listing forms take hello@ when they are released.
- ONE EMAIL PER ORGANISATION, EVER counts both mailboxes together. An organisation written from the Gmail address is never written a first email from the domain address.

## The steps (his word is "gradually"; the numbers are the audit's reading: a schedule with an end, not a cap on the day's work)

- Until 50 are sent from the domain address: at most 10 of a day's first contacts leave from it.
- Until 150 are sent: at most 20 a day.
- Until 300 are sent: at most 35 a day.
- After that: every first contact. The existing ceiling of 50 a day and the 3 a day to one large domain stand as they are.
- A step is passed only if, counted over everything sent from the domain address so far, not more than 3 in 100 came back as address unknown or blocked, and Gmail showed no warning or limit notice. Otherwise stay on the step and say so in the day's line.
- Who goes first: the organisations most likely to answer (verify-our-line questions, offices), on a mail domain of their own. Recipients on shared mail domains are better left to the Gmail address during the first two steps.
- The stop rules of send-pass.txt apply to each address on its own count. Since 21 Dec 2026 (the owner, 17:19 Chicago) the stop at the second bounce covers cold outreach only, first contacts and unsolicited follow-ups; answers to incoming mail go on, from the mailbox the thread lives in.

## Sending from the domain mailbox

- Compose in that account's own window: the same compose URL on its /mail/u/<n>/ (take <n> from gate 3, each run).
- Build the batch with the sender named: ESCG_FROM=<the domain outreach address> ITEMS=<items file> python3 ops/operator/mkbatch_send.py <tab id> <tags>. The guard then throws unless the title and the From field are that address, and the script refuses any other address and any item marked "sender" for another one. With ESCG_FROM unset the script prints byte for byte what it printed before (tested 20 Dec: ops/GOVERNANCE.md).
- HIS SIGNATURE (20:54Z, option A): "Preserve my premium Gmail signature for emails I personally compose. Automatically remove it from automated outreach and replies, retaining the existing professional closing, applicable disclosures, credibility rules and opt-out placement." A domain batch runs ops/operator/strip-signature.js on the compose box right before the guard. It removes the signature, Gmail's "-- " line and the blank lines around it, and THROWS if any part of it is left or the text is not exactly the prepared body; the guard then refuses any signature again. The prepared closing (the default line, his name lines, the credibility line where it applies, the P.S. last) is the only closing that goes out. Never keep, insert or re-add the signature in automated mail, and never change his signature setting.
- "If signature removal fails, block the send and report it." An error that starts with SIGNATURE, or the guard's "signature present": that email is not sent. Do not retry it by hand, do not send it from the Gmail address instead, do not loosen a check. Stop the domain part of the round (the Gmail address's part goes on), write the error in the Check log, and tell Joseph in the day's line which email and what the error said. Then gate 6 again before the next domain round.
- If the guard throws "title", stop and report. Do not loosen the guard to get a send through.
- A domain batch sends with ctrl+Return after a focus step that puts the cursor in the message box (the button shows "Send (Ctrl-Enter)" in that window; seen 21 Dec), never with screen coordinates. If "Message sent" does not appear, do not press again: search both Sent folders first, as for any send.
- After the first send of each round, read that sent copy through the domain account's tools: its sender's display name must be "Joseph Gonzales", its links plain, and no signature in it (no logo, no button). If anything differs, stop the round and tell Joseph.

## Duplicates

- Before a round from the domain address: the round's check as today (state hashes, the Gmail account's Sent with a control, every other ready item for the same organisation) AND the same OR query with a control in the domain mailbox's Sent, through the domain account's tools.
- After the round: that query with newer_than:1d returns exactly one thread per recipient, in the mailbox that sent.

## Replies, bounces and copies

- Read both mailboxes at every run, each through its own Gmail tools: the Gmail account as today; in the domain mailbox, mail written to an address on the guide's own domain since the last run, the bounce notices after every batch, and its spam.
- A message whose To and Cc hold no address on the guide's own domain is in the domain mailbox only because the Gmail account forwarded it. It is a copy: handle it in the Gmail account, in its own thread, as today. Never answer it from the domain mailbox.
- A reply to a domain-address email is answered from the domain mailbox, in its thread, the same day, under the same rules as today (texts are files, the pre-type guard, from = the domain outreach address). In that mailbox the order is: the output of python3 ops/operator/mkreply_pretype.py pretype as the PRE-TYPE guard (it removes his reply signature first), type the text, the output of python3 ops/operator/mkreply_pretype.py presend right after typing (Gmail puts an empty line back under the typed text in that mailbox; presend removes it and refuses any signature), then the recipe's own post-type guard (exact text), then ctrl+Return. A SIGNATURE error blocks that reply as above; he may answer it himself.
- Mail written to hello@ is handled as mail written to the Gmail contact address is handled today.
- The owner now sees every partner's reply in his own inbox and may answer one himself. Before you answer a reply in either mailbox, look in the domain mailbox's Sent for an answer to the same person; if he has answered, do not answer again, and record his answer as the answer.
- Every send, reply, automatic reply and bounce at the domain addresses goes into state.json as today, with "sender": "domain" on the action (no mark = the Gmail address, so the actions on record stay true), and the growth.json item gets the same mark when shipped. The worker reads the domain mailbox too once gate 2 has passed, but your record stays the record.
- The day's one line to Joseph gives sent, bounces and replies for each address while the steps run.

## What does not change

The Gmail account, its forwarding, its filter and both of its addresses. The original Gmail connector, the worker's monitoring of the Gmail account and its duplicate check. Make (its alerts go to the Gmail address). Airtable. The scheduled tasks. The tour form: its notices are sent by the mail service's test sender to the Gmail account's older address (PLAN_VISIT_NOTIFY_TO unchanged); the forward also puts a copy in the domain mailbox. The tour-path test and its address. Every page until the hello@ pull request is merged. No setting in either mailbox is changed except, only if it differs, the one sender name of gate 4; his signature stays as he set it.

UNDO: build batches without ESCG_FROM (the default is the Gmail address) and delete this file with strip-signature.js, mkreply_pretype.py and test_strip_signature.py; the hello@ pull request is closed unmerged.
