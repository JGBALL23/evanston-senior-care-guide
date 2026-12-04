# Proposal for the supervising session: reassurance line for referrers (from F629)

Prepared by the ESCG worker, 4 Dec 2026 (cse_014eaiSaW2LqzV31H1P9GL7T). Not applied: the page paragraph restates what happens to a family's details (privacy-adjacent; owner line). The Niles follow-up it revises (em-1204v) was already shipped on 3 Dec, so that part is moot; the line could go into the unsent F575 follow-ups once the supervising session agrees.

# F629 apply (4 Dec 2026): tell professionals what happens after they pass the sheet on

Source: Jantsch, "5 Things Your Referral Sources Desperately Want to Know" (ducttapemarketing.com/educating-referral-sources/, read 4 Dec 2026), point 4: your follow-up process. Strategy note: /tmp/loop/ops/strategy/F629-jantsch-referral-engine.md. Needs Joseph's yes before it goes live.

## 1. Page change: who-to-call guide

File: /home/user/evanston-senior-care-guide/build-guides.py. Add a new constant beside WHO_TO_CALL_SHEET (around line 885) and render it on the evanston-who-to-call guide only, directly after the "Print these numbers on one page" block and before TOUR_ASK. Give it the anchor id="for-professionals". Every claim below matches /privacy.html as published (check again before shipping):

> **If you hand this sheet to families**
> This sheet is for anyone who meets an older adult or their family at the moment they ask "who do I call?": hospital and rehab discharge staff, care managers, senior center and library staff, clergy and volunteers. You may print it, copy it or post the link with no permission needed. Here is what happens when a family uses it. No one from the guide contacts them. The page asks for no sign-up. The only way a family's details go anywhere is if they fill in the optional tour-inquiry form themselves (see the privacy notice). If a number on the sheet is wrong, please tell me through the contact on the sourcing page and I will check it again on the office's own page.

Then add one check to test.js / check-guides.js so the paragraph and the privacy notice stay in agreement, as the privacy file's own comment requires.

## 2. Email change: one line for follow-ups not yet sent

Files: the follow-ups proposed in /tmp/loop/ops/strategy/F575-follow-up-with-new-value.md (em-1207n, em-1207p, em-1207c, em-1207e, em-1207r) and /tmp/loop/ops/proposals/niles-senior-center-who-to-call-followup.md (em-1204v). Add this only after the page paragraph is live. Revised Niles follow-up (under 150 words, as a reply in the existing thread, composed in Gmail's own window):

Hello again,

A short follow-up to my note of November 21. The guide now has a free one-page sheet of the public offices families call when an older parent needs help: the statewide Senior HelpLine and Adult Protective Services hotline, plus Evanston's senior services and ombudsman, each number checked on the office's own page:

https://evanstonseniorcareguide.com/guides/evanston-who-to-call/?ref=em-1204v#for-professionals

If you hand it to a family, nobody from the guide contacts them. Their details go nowhere unless they fill in the optional form themselves. You're welcome to print it or pass it on, and I won't follow up again.

Disclosure: I work at Westminster Place in Evanston. The guide is my own independent project, it includes an optional way to request a tour there, and I receive no referral fees.

Joseph Gonzales
