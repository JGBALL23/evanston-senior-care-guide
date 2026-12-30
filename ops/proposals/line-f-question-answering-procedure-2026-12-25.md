# How an emailed question is answered (the question line on the guides)

STATUS: IN FORCE from the moment the question line is live (site pull request #576: the line every
guide carries above its sources, and the privacy notice's section "If you email a question").
Decision: private table 'Strategy (private)', row rec3Loy7UqBHchFXV.
Prepared 25 Dec 2026 by the ESCG worker (task ACQ-1775). Brought into force on 27 Dec 2026 by the audit
session, with points 11 to 15 added so that the practice is what the privacy notice says it is.
Changed the same day (21:43Z) after the independent reader's second check: points 5 to 9 and 13 to 15
and the measure now say the same as the notice. A message is held in two places only, the mailbox
and the operator's own conversation; everything else gets numbers.
Whoever answers reads the notice's section first: every sentence of it is a promise this procedure keeps.

## What a family is offered

On every guide, above its sources (a mail link, subject "Question about: <the guide's title>"; no form, no
field, no tag, nothing counted or stored by the site):

> Have a question this page did not answer? Email it to hello@evanstonseniorcareguide.com. You get a free
> answer by email that points you to the page of this guide or the public office that answers it.
> No name, medical details or account numbers are needed. An answer is not a decision on eligibility,
> coverage or savings, and not a diagnosis. The aim is to reply within one working day, so this is not for
> emergencies. How an emailed question is handled.

## How to recognise one

A message to hello@evanstonseniorcareguide.com from a person about their own or a relative's situation,
usually with a subject that begins "Question about:". A message from an organisation, a reply inside an
outreach thread, a correction and a request to be removed are not questions: they follow their own rules.
A question that arrives another way (a reply to a post, a different subject) is treated the same.

## How each question is answered

1. **Sources.** Answers come only from the guide's published, sourced pages and from the public
   office's or program's own page, read on the day of the answer. Nothing from memory, a
   directory or a third-party summary.
2. **Every answer names the office to call** (its name, and the number or page it publishes),
   so the family can confirm with the body that decides.
3. **No promises.** Never a promise of eligibility, coverage, availability or savings. Words like
   "you qualify" or "this will be covered" are not used; the answer says what the rule or program
   states and who decides.
4. **No ranking.** No recommendation or ranking of a senior living community or a provider.
5. **Goes to the owner first, unanswered:** a question that names Westminster Place, asks for a
   tour, carries a complaint about a facility or a person, describes possible abuse or neglect,
   raises a legal matter, or describes an emergency. He is told the hour it is seen: which of these
   cases it is, never the family's words; he reads the message in the mailbox. (An emergency
   or abuse question still gets, from the owner, the public number to call: 911, or Adult Protective
   Services / the facility complaint line as the guide's pages give them. Whether the operator may
   send those numbers at once is an open point in the row named above; until it is settled there,
   this point stands as written.)
6. **Who reads, prepares and sends.** Only the designated operator opens a question, prepares its
   answer and sends it, in the mailbox's own reply window. The worker does not open a family's
   question, does not summarise or hash it and prepares no draft for it; in a monitor line it gives a
   number only ("family questions: 1 new"), and no other record of the automation gets more than
   that number.
7. **Disclosure.** Each answer carries the default line of ops/operator/disclosure-policy.md;
   an answer that names Westminster Place or leads to a tour request is one of the cases of point 5.
   `python3 ops/operator/disclosure_check.py check --kind reply FILE` passes on the text before it is sent.
   FILE is a temporary file in the operator's own session workspace, outside every repository clone;
   it is never committed and is removed straight after the check. The answer text carries nothing
   personal (point 13).
8. **First month review.** For the first month the supervising session's message to the owner gives
   the day's numbers of point 15 and nothing else about a question. It quotes neither the question
   nor the answer. He reads both in the mailbox, where each thread stays until a family asks for
   deletion, and corrects the approach when he wishes. Answers do not wait for that.
9. **Privacy.** In the repository, in every table, in every task and in every report only the numbers
   of point 15, never a family's name, address, words or details.
10. **Within one working day.** The aim is an answer within one working day; a question that waits on
    the owner gets a short note saying an answer is coming.
11. **One answer, then nothing.** After the answer nothing more is sent to that address unless the
    family writes again. The address goes on no list, into no file and into no table. No follow-up,
    no invitation, no later mailing of any kind.
12. **The answer says how it was made.** Its closing paragraph, before the default line:
    "This answer was prepared with AI tools from the guide's sourced pages and the office's own
    page, read today. It is general information, not a decision on eligibility, coverage or savings,
    and not medical, legal or financial advice. Please confirm it with the office named above."
    An answer never says or suggests that a person wrote or checked it.
13. **Nothing personal is repeated or copied.** If a message carries a name, medical details or
    account numbers, the answer does not repeat them and asks for none. Nothing from the message is
    copied into a file, a table, a task, a report or any other text outside the mailbox. The one
    other place that holds the message is the conversation of the operator that read it, which the
    notice calls the assistant's working record.
14. **Deletion on request.** When a family asks, the operator answers in one line that the message
    is being deleted, then moves the whole thread (their message, the answer and that line) to the
    mailbox's trash the same day, and adds one to that day's number of deletions (point 15). The
    notice says what that means in a Google mailbox: up to 30 days in the trash, then up to 25 days in
    which Google can restore it for the mailbox's owner, then gone for good. Nobody restores such a
    thread. Emptying the trash sooner is a permanent deletion and is done only when the owner has
    confirmed that one deletion; it shortens the 30 days and nothing else. The notice also states
    that deleting does not reach the assistant's own working record of having read the message.
    If mail retention or a legal hold (Google Vault) is ever switched on for the domain, the notice's
    sentence about deletion is changed before that takes effect.
15. **The record.** ops/state.json, key `questions`, numbers only. Per day: how many questions arrived;
    how many on each topic; how many were answered; how many of those within one working day; how
    many were passed to the owner; how many were deleted on request. A topic is one of these fixed
    headings, never words from a message: choosing a community, paying for care, Medicaid, Medicare,
    veterans' benefits, kinds of care, memory care, rights and complaints, other. A message that asks
    for help with finding or choosing a community is counted under the first heading (added 27 Dec 2026 23:12Z;
    it is one of point 5's cases and goes to the owner first). Nothing else is written down anywhere,
    and the notice lists exactly these numbers. A new number is added to the notice first.

## Shape of an answer

    Subject: Re: <their subject>

    Hello,

    <one sentence that takes up the question in general words, without repeating personal details>

    <the answer in two to five sentences: what the rule or program says, in the page's own terms>
    <the office that decides or helps: its name, and its number or page as its own page gives it today>

    <one link: the guide page that answers it, without a tag>

    <the closing paragraph of point 12>

    Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.

    Joseph Gonzales
    Evanston Senior Care Guide

## The form of an answer (added 30 Dec 2026, task ACQ-2051)

The same form as the short note that answers a request for help (netlify/functions/help-answer.mjs, `note`, on the branch claude/family-note-20261230): 60 to 100 words before the required closing paragraph of point 12, in this order:

1. ACKNOWLEDGE: one sentence that takes up the question in general words, without repeating personal details and without assuming who the care is for.
2. ANSWER: what the rule or program says, in the guide page's own terms, with nothing it does not say.
3. THE OFFICE TO CALL: the office that decides or helps, its name and its number or page as its own page gives it today.
4. ONE QUESTION that invites a reply and promises only what the guide's pages can give (for example: which part to look at next), never an introduction, a placement or a decision.

Then the closing paragraph of point 12, the default line and the signature, as in the shape above. Count the words before the closing paragraph; a longer answer goes into the linked page or an attachment, not into the email's body. No word that ranks or promises (best, top, recommend, guarantee, ideal, should choose, must, urgent).

## Measure

For 60 days from the day the line is live: the numbers of point 15, read at 30 and 60 days next to the
site's existing totals for the six questions and the tour form in the same weeks. No person is followed
from a question to another step, and no number is kept for it.

## What this does not change

The tour form, its fields and consent text, the six questions and their invitation stay as they are.
