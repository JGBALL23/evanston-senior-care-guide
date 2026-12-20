# Two sending addresses: the Gmail address and the guide's domain addresses

Prepared 20 December 2026 by the owner's audit session for the supervising session (the only sender) to adopt. It is a reading of the owner's words that day (owner_decisions 2026-12-20T15:53Z and 2026-12-20T16:43Z), not a rule of its own. It does not replace send-pass.txt or form-pass.txt: everything there stays in force, and this file says only what is different. The domain OUTREACH address is in the private table (row "Email transition of 20 Dec 2026") and is not written into this repository. The public address is hello@evanstonseniorcareguide.com.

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
- The hash record is not a full index of who was written: of the 303 recipient domains in Sent since 1 November, 2 have no matching domain_sha256 (the item was hashed from another domain of the organisation), and every organisation on a shared mail domain shares one hash. The Sent searches stay a required layer.

## The gates. Record each on the board line for this transition as it passes.

1. YOU can read the domain mailbox with your own tools: one read-only search through the domain account's Gmail tools. Write the result in "applied" on owner_decisions 2026-12-20T16:43Z.
2. THE WORKER can read it with its own tools: its session note says "domain mailbox: readable". If it says "not readable", the board carries his one step (turn the connector on for the task ESCG Queue Worker (API)); nobody else can do it.
3. SIGNED IN: the domain account is signed in in your Chrome profile. Check at the start of a run in your own tab: https://mail.google.com/mail/?authuser=<the domain outreach address>. Signed in = the path is /mail/u/<n>/ and the title carries that address. If it lands on any other account, close the tab at once and read nothing there. A first-run prompt (terms, features) is his.
4. NAME: once signed in, set the domain address's sender name to "Joseph Gonzales" (Settings, Accounts, "Send mail as", edit info). His instruction of 16:43Z; it is the one setting any session changes in that mailbox. Read it back on the same page.
5. ALIAS: a message written to hello@ is found in the domain mailbox (search to:hello@evanstonseniorcareguide.com through the domain account's tools). A test email needs his yes; no session sends one before it.

- Outreach from the domain address may start when gates 1 to 4 have passed.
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
- The stop rules of send-pass.txt apply to each address on its own count.

## Sending from the domain mailbox

- Compose in that account's own window: the same compose URL on its /mail/u/<n>/ (take <n> from gate 3, each run).
- Build the batch with the sender named: ESCG_FROM=<the domain outreach address> ITEMS=<items file> python3 ops/operator/mkbatch_send.py <tab id> <tags>. The guard then throws unless the title and the From field are that address, and the script refuses any other address and any item marked "sender" for another one. With ESCG_FROM unset the script prints byte for byte what it printed before (tested 20 Dec: ops/GOVERNANCE.md).
- NOT YET SEEN BY ANY SESSION: the domain mailbox's compose window. Before the first send, take one screenshot and read the title; if the guard throws "title", stop and report. Do not loosen the guard to get a send through.
- After the first send of each round, read that sent copy through the domain account's tools: its sender's display name must be "Joseph Gonzales" and its links plain. If the name differs, stop the round.

## Duplicates

- Before a round from the domain address: the round's check as today (state hashes, the Gmail account's Sent with a control, every other ready item for the same organisation) AND the same OR query with a control in the domain mailbox's Sent, through the domain account's tools.
- After the round: that query with newer_than:1d returns exactly one thread per recipient, in the mailbox that sent.

## Replies, bounces and copies

- Read both mailboxes at every run, each through its own Gmail tools: the Gmail account as today; in the domain mailbox, mail written to an address on the guide's own domain since the last run, the bounce notices after every batch, and its spam.
- A message whose To and Cc hold no address on the guide's own domain is in the domain mailbox only because the Gmail account forwarded it. It is a copy: handle it in the Gmail account, in its own thread, as today. Never answer it from the domain mailbox.
- A reply to a domain-address email is answered from the domain mailbox, in its thread, the same day, under the same rules as today (texts are files, the pre-type guard, from = the domain outreach address).
- Mail written to hello@ is handled as mail written to the Gmail contact address is handled today.
- The owner now sees every partner's reply in his own inbox and may answer one himself. Before you answer a reply in either mailbox, look in the domain mailbox's Sent for an answer to the same person; if he has answered, do not answer again, and record his answer as the answer.
- Every send, reply, automatic reply and bounce at the domain addresses goes into state.json as today, with "sender": "domain" on the action (no mark = the Gmail address, so the actions on record stay true), and the growth.json item gets the same mark when shipped. The worker reads the domain mailbox too once gate 2 has passed, but your record stays the record.
- The day's one line to Joseph gives sent, bounces and replies for each address while the steps run.

## What does not change

The Gmail account, its forwarding, its filter and both of its addresses. The original Gmail connector, the worker's monitoring of the Gmail account and its duplicate check. Make (its alerts go to the Gmail address). Airtable. The scheduled tasks. The tour form: its notices are sent by the mail service's test sender to the Gmail account's older address (PLAN_VISIT_NOTIFY_TO unchanged); the forward also puts a copy in the domain mailbox. The tour-path test and its address. Every page until the hello@ pull request is merged. No setting in either mailbox is changed except the one sender name of gate 4.

UNDO: build batches without ESCG_FROM (the default is the Gmail address) and delete this file; the hello@ pull request is closed unmerged.
