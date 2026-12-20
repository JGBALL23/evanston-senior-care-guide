# Two sending addresses: the Gmail address and the guide's domain address

Prepared 20 December 2026 by the owner's audit session for the supervising session (the only sender) to adopt. It is a reading of the owner's words of that day (owner_decisions 2026-12-20T15:53Z), not a rule of its own. It does not replace send-pass.txt or form-pass.txt: everything there stays in force, and this file says only what is different when a message leaves from the domain address. The domain address itself is in the private table (row "Email transition of 20 Dec 2026") and is not written into this repository.

His words: "I want to transition future outreach to our professional domain email while preserving all existing conversations, relationships and automations." "Ensure no missed replies, duplicate outreach, broken automations or unnecessary changes to existing workflows. Maintain our existing outreach safeguards and gradually establish the new domain's sending reputation." "Do not delete or disconnect the original Gmail account. Do not change public contact information or send test emails without my approval."

## What was found on 20 December (read first-hand)

- ONE Gmail account holds both older addresses: the guide's Gmail address (default) and an older address of the same account (second "Send mail as" entry; Sent holds mail from it back to May). Tour-form notices and the privacy contact are written to that older address and arrive in this same account.
- That account forwards a copy of all incoming mail to the domain mailbox and keeps its own copy in the Inbox (Settings, read 16:20Z). Mail that Gmail files as spam is not forwarded. One filter (Make's alerts: never spam, important). No sign that the domain mailbox forwards anything back, but no session has seen its settings.
- The read-only Gmail connector, the worker's watch (monitor step c) and the publish and report tasks read the Gmail account only. None of them can see the domain mailbox: not its Inbox, not its Sent.
- In the Chrome profile you work in, the Gmail account is /u/5/ as before. The domain mailbox was NOT signed in there at 16:20Z: a link naming that account fell back to the default account.
- The domain publishes MX to Google, an SPF record for Google, a DKIM key and a DMARC record (policy none, no report address). The owner says the three passed his tests.
- The owner's own test message of 15:39Z shows the name beside the domain address as "Evanston Senior Care Guide Gonzales". That reads like a slip in the account's name fields. The name is his to set.
- The hash record is not a full index of who was written: of the 303 recipient domains in Sent since 1 November, 2 have no matching domain_sha256 (the item was hashed from another domain of the organisation), and every organisation on a shared mail domain shares one hash. The Sent search stays a required layer.

## Nothing here starts before two things that only the owner can do

1. He signs in to the domain mailbox in this Chrome profile. Check at the start of a run: open https://mail.google.com/mail/?authuser=<the domain address> in your own tab. Signed in = the path is /mail/u/<n>/ and the title carries the domain address. If it lands on any other account, close the tab at once, read nothing there, and send from the Gmail account as today. If the mailbox opens on a first-run prompt (terms, features), leave it for him.
2. The name beside the domain address no longer reads as it did on 20 December, or he says to send with it.

Until both hold, every send goes from the Gmail account exactly as today, and one line on his board says what is waiting.

## Which address sends what

- A thread that exists stays where it is. Follow-ups, thank-yous, next questions and every answer to mail written to the Gmail address are sent from the Gmail account, in the thread, as today. Never continue such a thread from the domain mailbox.
- A NEW first contact (an email, or a web form where a reply address is typed) moves to the domain address in steps. What a step does not cover goes from the Gmail address as today, so the day's list, its order and its size do not change.
- Listings and any form whose address will be printed for the public keep the Gmail address until he approves a change of the public contact (held; see the end).
- ONE EMAIL PER ORGANISATION, EVER counts both addresses together. An organisation written from the Gmail address is never written a first email from the domain address.

## The steps (his word is "gradually"; the numbers are the audit's reading: a schedule with an end, not a cap on the day's work)

- Until 50 are sent from the domain address: at most 10 of a day's first contacts leave from it.
- Until 150 are sent: at most 20 a day.
- Until 300 are sent: at most 35 a day.
- After that: every first contact. The existing ceiling of 50 a day and the 3 a day to one large domain stand as they are.
- A step is passed only if, counted over everything sent from the domain address so far, not more than 3 in 100 came back as address unknown or blocked, and Gmail showed no warning or limit notice. Otherwise stay on the step and say so in the day's line.
- Who goes first: the organisations most likely to answer (verify-our-line questions, offices), on a mail domain of their own. Answers are what a new sender's standing is made of. Recipients on shared mail domains are better left to the Gmail address during the first two steps.
- The stop rules of send-pass.txt apply to each address on its own count.

## Sending from the domain mailbox

- Compose in that account's own window: the same compose URL on its /mail/u/<n>/ (take <n> from the check above, each run: it changes when accounts sign in or out).
- Build the batch with the sender named: ESCG_FROM=<the domain address> ITEMS=<items file> python3 ops/operator/mkbatch_send.py <tab id> <tags>. The guard then throws unless the title and the From field are the domain address, and the script refuses any other address and any item marked "sender" for another one. With ESCG_FROM unset the script prints byte for byte what it printed before (tested 20 Dec: ops/GOVERNANCE.md).
- NOT YET SEEN BY ANY SESSION: the domain mailbox's compose window. Before the first send, take one screenshot and read the title; if the guard throws "title", stop and report. Do not loosen the guard to get a send through.
- The connector cannot read this mailbox, so the three sent copies of a round are read in Chrome (Sent, the message's text by JavaScript): plain links, the ref tag, the ending.
- No session changes a setting in either mailbox (forwarding, filters, addresses, signature, name) or deletes anything there.

## Duplicates

- Before a round from the domain address: the round's check as today (state hashes, the Gmail account's Sent through the connector with a control, every other ready item for the same organisation) AND the same OR query with a control in the domain mailbox's own Sent, in Chrome.
- After the round: that query with newer_than:1d returns exactly one thread per recipient, in the mailbox that sent.

## Replies, bounces and copies

- Read both mailboxes at every run. The Gmail account as today. In the domain mailbox: what was written to the domain address since the last run (search to:(<the domain address>) -from:me newer_than:3d), the bounce notices after every batch, and its Spam.
- A message that is in the domain mailbox because the Gmail account forwarded it (it is written to one of the two older addresses) is a copy. Handle it in the Gmail account, in its own thread, as today. Never answer it from the domain mailbox: that would be a second answer from a second address.
- A reply to a domain-address email is answered from the domain mailbox, in its thread, the same day, under the same rules as today (texts are files, the pre-type guard, from = the domain address).
- The owner now sees every partner's reply in his own inbox and may answer one himself from there. Before you answer a reply in the Gmail account, look in the domain mailbox's Sent for an answer to the same person; if he has answered, do not answer again, and record his answer as the answer. Until that mailbox is signed in here you cannot look: he has been asked to leave partner replies to you until then, or to say when he answers one.
- The worker's watch cannot see these replies. They reach the record only through you: every send, reply, automatic reply and bounce at the domain address goes into state.json as today, with "sender": "domain" on the action (no mark = the Gmail address, so the 635 actions on record stay true), and the growth.json item gets the same mark when shipped.
- The day's one line to Joseph gives sent, bounces and replies for each address while the steps run.

## What does not change

The Gmail account, its forwarding, its filter and both of its addresses. The connector, the worker's monitoring and its duplicate check. Make (its alerts go to the Make account's address, which is the Gmail address). The tour form: its notices are still sent by the mail service's test sender to the older address and arrive in the Gmail account, and the forward now also puts a copy in the domain mailbox. The tour-path test and its address. The site's contact line, the privacy notice and every page.

## Held for the owner's yes

- The public contact: the mailto line on 129 guides, the guides index and the sourcing page (131 pages on main d8b03b6; two lines in the build script and one in its check), the privacy notice's contact, and the address given in listing applications. Nobody writes the domain address on a page, in a listing or in this repository before he says so, and he has not yet said which address should be public.
- A test email from any session.

UNDO: build batches without ESCG_FROM (the default is the Gmail address) and delete this file. Nothing else was changed.
