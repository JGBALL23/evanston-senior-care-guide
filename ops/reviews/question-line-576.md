# Reader check of #576 at 8623cd51b5, 27 December 2026

Clone: `git clone --branch claude/question-line-20261227 https://github.com/JGBALL23/evanston-senior-care-guide /tmp/reader-576`; `git rev-parse HEAD` gave `8623cd51b5b62d82b2d62ecce87fd3e0374ce8ff`; `git fetch origin main` done. I read the PR description and its first comment with `gh api .../pulls/576` and `gh api .../issues/576/comments`, read only. I changed no file in the repository. My scripts ran from a scratch directory outside the clone. `git status --short` was empty after every build and suite.

Build: `python3 -B build-guides.py` gave "sitemap.xml regenerated with 167 URLs" and `python3 -B tools/build_hub.py` rebuilt the hub. Neither changed any file, so `_dist` is current. `staged/privacy.html` and `_dist/privacy.html` are byte-identical. `app.js`, `nav.js`, `paying-nav.js` and `styles.css` are each identical to their `_dist` copies (`cmp`).

## (1) Privacy notice against the code and the built pages

Read: `git diff origin/main...HEAD -- staged/privacy.html app.js paying-nav.js build-guides.py nav.js index.html`, and the rendered notice text of `_dist/privacy.html`.

- **The section and the two changed sentences** read word for word as the PR description quotes them. The section is at `staged/privacy.html:419` (`<h3 class="h3" id="questions">`), placed between "Asking to be removed" and "Children". The notice is dated "Last updated: 27 December 2026".
- **The line is a mail link with a subject and nothing else.** `ask_line` (`build-guides.py:36475`) emits `<a href="mailto:hello@evanstonseniorcareguide.com?subject=...">`. I checked all 161 built guides with a node script. Each has exactly one `aside.bridge--ask` holding two links. The first is `mailto:hello@...?subject=<one value>`, with no other parameter, no fragment and no tag. The second is `/privacy.html#questions`. There is no form, input, button, script, textarea, select, onclick or `data-` attribute inside the line.
- **The subject is the guide's own title.** On all 161 guides the decoded subject equals `Question about: ` plus the visible H1. It is not the `<title>` element, which is a shorter SEO title. The notice says "the name of the guide you were reading", which this matches.
- **No script of the site looks at mail links.** `grep -rn mailto` over the served JS (`app.js`, `nav.js`, `paying-nav.js`, `pay-plan*.js`, `calc.js`, `guides.js`, `assessment.js`) finds nothing. Guide pages load only `/nav.js` (Playwright, `script[src]`). nav.js has a capture-phase click listener on every link, but `nav.js:127` returns at once for any href that does not start with `/`. I ran a tagged arrival (`?ref=reader-test`) on a guide in Playwright and dispatched a click on the mail link. The href was unchanged afterwards, and the only request was the browser's own `mailto:` navigation. Nothing went to `/t/` or the site. (See doubt 1 on the word "looks".)
- **No count file exists for the question line.** `ls t _dist/t` shows the 31 existing marks and none for questions, mail or asking. No beacon in `app.js` or `paying-nav.js` refers to it.
- **"Asking to be removed" (`staged/privacy.html:410`)** now names the AI assistant as a second reader of the address. This agrees with the new section.
- **The list of steps that carry the arrival note (`staged/privacy.html:323-328`)** matches the code exactly. These calls in `app.js` append `?s=` + SOURCE: started (1345, 1550), tourQuestions (1551, 1624), checklist (1555), completed (793), planView/directFormView (1151-1152), planSubmit (1255), planSaved (1266) and wpSite (1553). In `paying-nav.js`, `beaconUrl` appends `?s=` + `channel()`, which reads the note the same way `app.js` `channel()` does. `inquirySubmitted` (`app.js:1274`) has no note.
- **Browser check of the marks.** I served `_dist` from a local node static server on 127.0.0.1 and ran Playwright Chromium at 1280x900. I tried three arrivals: tagged (`?ref=reader-test`), direct, and referred (`Referer: https://www.examplenews.com/story/1`). The site reads `utm_source`, then `ref`, then the referrer host (`app.js` `channel()`, lines 61-77). For each arrival I ran three flows: the direct tour form (`/?tour=form#plan-visit`), the six questions followed by the result's tour form, and the payment navigator answered to the end. Form submission went to a fulfilled local route for `/api/plan-visit`. No request left the machine. Requests to `/t/` seen:
  - Tagged: `direct-inquiry-form-view.txt?s=reader-test`, `plan-visit-form-view.txt?s=reader-test`, `pay-nav-started.txt?s=reader-test`, `pay-nav-completed.txt?s=reader-test`, and `inquiry-submitted.txt` with no query.
  - Direct: the same four marks with `?s=direct`; `inquiry-submitted.txt` with no query.
  - Referred: the same four marks with `?s=examplenews`; `inquiry-submitted.txt` with no query.
  - Other marks as the notice says: landed, assessment-started, assessment-completed, plan-visit-submitted and plan-visit-saved carry `?s=`. audience, q2, q4, result-*, westminster-card-view and viewed-costs do not.
- The claims about Google as the mailbox provider, the assistant reading the mail, the count by topic, and deletion on request describe operations outside the repository. The code cannot confirm or refute them (doubts 3 to 6).

## (2) The line on guides at 390 px and 1280 px

Playwright, local server, viewports 390x844 and 1280x844. I used six guides from six categories: Costs (`assisted-living-cost-illinois`), Medicare (`does-medicare-pay-for-senior-care`), Paying with Medicaid (`illinois-supportive-living-program`), Veterans' benefits (`va-aid-and-attendance-benefit`), Legal and planning (`illinois-advance-directive-power-of-attorney`) and Staying at home (`illinois-community-care-program`).

- **Position:** the line sits above the "Sources" heading on every page and at both widths (gap 53 px at 390, 69 px at 1280). On all 161 built guides, the `</aside>` is followed directly by `<section class="res__block"><h2 class="res__h">Sources</h2>`.
- **Overflow:** none. `scrollWidth` equals the viewport width (390 and 1280), and no element of the line extends past the viewport. The screenshot at 390 px shows the line wrapping cleanly, including the long address.
- **Words:** across all 161 guides there is one distinct text, and it is identical to the PR description: "Have a question this page did not answer? Email it to hello@evanstonseniorcareguide.com. You get a free answer ... How an emailed question is handled."
- **Mail link:** the subject equals "Question about: " plus the H1 on every page checked, and on all 161.
- **Second link:** clicking it opens `/privacy.html#questions`. The anchor exists once, as an H3, "If you email a question". After the smooth scroll (`scroll-behavior: smooth`) the heading rests 20 px from the top at both widths (`scroll-margin-top: 20px`). A direct `goto` gives the same result. The privacy page does not overflow (`scrollWidth` 390 / 1280).

## (3) Where it is not

- `grep -l bridge--ask` over all `_dist` HTML returns 161 files, all of them `_dist/guides/<slug>/index.html`. There are 161 guide directories, plus `guides/index.html`, which does not carry the line. `privacy.html#questions`, `Question%20about` and "did not answer" appear on no page outside the guides. The source tree has no copy of the line outside `_dist`.
- **Home page:** `_dist/index.html` has 0 `mailto:` links, the same as on main. Other non-guide pages keep their existing plain `mailto:hello@...` links with no subject (senior-living-evanston 1, for-organizations 2, guides index 1, sourcing 2). None of these is the question line.
- **Wording:** the line names no community (its only proper noun is the guide's address). It has no employment wording and no word about AI or tools. `check-guides.js` also checks this.

## (4) What is untouched

- `git diff origin/main...HEAD -- netlify` printed nothing.
- `git diff origin/main...HEAD -- assessment.js` printed nothing, so the six questions are unchanged.
- In `app.js`, the only lines changed that are not comments are the two form-view beacons (1151-1152). The form markup, fields, consent sentence, consent statement and version are not in the diff. `index.html` changes one HTML comment.
- `styles.css`, `calc.js`, `pay-plan.js` and `pay-plan-data.js` change only comments, except for two CSS rules: `.bridge--ask .bridge__go + .bridge__go { margin-top: 10px; }` and `.h3[id] { scroll-margin-top: 20px; }`.
- In the notice, the tour-form section, its list of collected fields and the stored consent wording are unchanged.

## (5) The methodology sentence

- In `_dist/sourcing/index.html`, under "Who writes the guides, and how AI tools are used": "Questions that readers email to the guide are answered the same way. An answer is prepared with AI tools from the guides' sourced pages and the public office's own page, and it names the office to confirm with. A question the tools should not answer goes to the author."
- `grep -rl "Questions that readers email to the guide"` over `_dist` finds only `_dist/sourcing/index.html`. In the source it appears only in `build-guides.py` (SOURCING_BODY).
- The PR description calls this "one new sentence" and does not quote it, so it cannot be compared word for word. It is three sentences (doubt 7).

## (6) Suites on this head (final line of each)

- `node test.js`: `866/866 passed`
- `node check-guides.js`: `12820 passed, 0 failed   (12820 checks)`
- `node tools/test_tour_reach.mjs`: `65/65 passed`
- `node tools/test_tour_source.mjs`: `35 passed, 0 failed`
- `node tools/test_back_keeps_tour_form.mjs`: `11 passed, 0 failed   (Back keeps the tour form)`
- `node tools/simple_first_check.mjs`: `383/383 Simple First checks passed`, exit 0, on three separate runs, including one straight after `test_back_keeps_tour_form.mjs`. Its first run inside a back-to-back loop of all the browser suites ended with a Node error trace that I did not capture, and I could not reproduce it (doubt 8).
- `node tools/test_inquiry_validation.mjs`: `36/36 inquiry-validation checks passed`
- `node tools/direct_inquiry_consistency.mjs`: `29/29 passed`
- `node tools/test_start_source.mjs`: `21/21 assessment-start source checks passed`
- `node tools/test_checklist_click.mjs`: `30/30 checklist-click checks passed`
- `node tools/test_guide_ref_carry.mjs`: `29 passed, 0 failed`
- `node tools/test_cost_calculator.mjs`: `33 passed, 0 failed   (cost calculator)`
- `node tools/test_pay_plan_layout.mjs`: `all passed (pay plan layout: families A, E and I; C printed)`
- `node tools/wf5_browser_walk.mjs`: `262/262 Workflow #5 browser checks passed`
- `node tools/test_pay_plan.js`: `706670 passed, 0 failed   (pay plan, 14336 answer combinations)`
- `node tools/test_paying_nav.js`: `1046505 passed, 0 failed   (payment tool screens, 14336 answer combinations)`
- `python3 -B tools/test_reminder_link.py`: `35 passed, 0 failed   (35 checks)`
- `python3 -B tools/test_publish.py`: `32/32 passed`
- `python3 -B tools/test_printables_general.py`: `PASS test_printables_general: 0 failure(s)`
- The twelve `tools/test_*_pdf.py`: each ends `PASS <name>: 0 failure(s)`. The exception is `test_checklist_pdf.py`, whose last line is `0 failed`.

## The two earlier changes (2a0bd41e, d4da772c)

Merge base with main: `205e64ce`. My script took the line ranges each head added (`git diff -U0 205e64ce <head>`) and checked them against the hunks of `git diff -U0 <head> HEAD`, using old-side numbering.

- **d4da772c:** 17 files changed, and none of its changed lines is touched between d4da772c and 8623cd51.
- **2a0bd41e:** 8 overlapping hunks, all in `check-guides.js` lines 2848-2930. Running the same check from 2a0bd41e to d4da772c gives exactly the same 8 hunks. They were made inside the #575 branch itself, by 6cd45af2 and d4da772c, which extend the served-comments check to `.css`, before the merge. Nothing that 2a0bd41e or d4da772c changed was altered by the merge 63554676 or by 8623cd51.

## Faults

none

## Doubts for the audit session

1. Notice, `staged/privacy.html:423`, and the PR's "no script of the site looks at mail links": nav.js's document-level capture click listener (`nav.js:119-136`) does read the href of any clicked link, the mail link included, before returning at `nav.js:127`. It changes nothing and sends nothing, as the browser test confirms. The notice itself does not use the word "looks", so this concerns the PR's wording only.
2. HTML comment in `staged/privacy.html:99-101`: "every step of the tally that follows the arrival carries the note except the confirmed-lead mark". This is true only for the steps named in the visible sentence. q2, q4, result-*, viewed-costs, restarted, westminster-card-view, state-directory-click, audience-* and guide-choice-* carry no note. The visible notice is correct ("That is the whole list"). The comment is served in the page source and is inaccurate if read literally.
3. `staged/privacy.html:423` says "this site ... counts nothing when you use it", and `:440` says the guide's own records keep "a count of questions by topic". These are consistent only if "this site" and "the guide's records" are read as different things. The audit may want the two to say so plainly.
4. `staged/privacy.html:445` says "deleting it removes it from the mailbox". With Google's mailbox, a deleted message normally sits in Trash for up to 30 days unless it is removed for good. Whether that happens is an operational question that cannot be checked here.
5. `staged/privacy.html:197` says "Three outside companies are involved, and no others" (Netlify, Resend, Google Fonts). That section is about the tour-form record. A removal request emailed to the hello@ address, which the notice now says the assistant reads, would also pass through Google and Anthropic. The scope of "no others" may need a word.
6. The bold sentence at `staged/privacy.html:427-429` says questions "are not shared". The next two paragraphs disclose processing by Google and Anthropic under their own terms. A literal reader may see a tension. Whether processors count as sharing is for the audit to decide.
7. The methodology text is three sentences, while the PR description says "one new sentence" and does not quote it. Its first sentence, "answered the same way", directly follows a paragraph about organizations confirming facts by email, so what "the same way" refers to is not immediate.
8. `tools/simple_first_check.mjs` failed once, uncaptured, in a back-to-back loop, then passed 383/383 three times. It may be a transient port or browser start-up issue rather than a fault of this change.

Verdict: ready to merge
Reader: agent in cse_014eaiSc2qXwuceBnybbNvx2

## Confirmation of be6674b579, 2026-12-27

Clone of `claude/question-line-20261227` in /tmp/reader-576b. The head is `be6674b5799238cfd7b87ccd0c56766223222232` and its parent is `8623cd51b5b62d82b2d62ecce87fd3e0374ce8ff`. Only `git diff 8623cd51b5..be6674b579` was checked. Nothing in the repository was changed.

### (1) Nothing else changed

- The diff touches exactly six files, and no others: `_dist/privacy.html`, `_dist/sourcing/index.html`, `build-guides.py`, `check-guides.js`, `staged/privacy.html` and `test.js` (82 lines added, 44 removed).
- `cmp staged/privacy.html _dist/privacy.html` shows the two copies are byte-identical.
- Both builds exit 0: `python3 -B build-guides.py`, then `python3 -B tools/build_hub.py`. Afterwards `git status --porcelain` is empty, and it is still empty after all three test runs.

### (2) Each changed sentence of the notice

(a) "this site sends nothing, stores nothing and does not count the click, and the link carries no tag": holds.
- Every served script was read for mail-link handling: the nine `_dist/*.js` files, plus the one inline script on /for-organizations/, which only copies text and handles `button[data-copy]`.
- None of them contains `mailto`.
- `nav.js:122-137` is a document-level capture click listener. It reads the clicked link's href and returns at line 127, `if (href.charAt(0) !== "/" || href.charAt(1) === "/") { return; }`, so a mailto link leaves at once.
- The other document click handlers do not match a mail link:
  - `app.js:87` matches `a[href^="/?"]`, `:1532` matches `a[href^="/?tour="]`, `:1546` matches `[data-beacon]` and `:1597` matches `a[href^="#"]`.
  - `paying-nav.js:359` matches `[data-pay-nav-care]`.
  - `nav.js:46` only closes the menu.
- Every mail link in `_dist` is a bare `<a href="mailto:...">`: no data-, onclick or ref attribute. There are 161 question-line links with a subject and 164 footer links.
- No count file exists for the line. `_dist/t/` holds only the funnel files (landed, assessment-*, plan-visit-*, pay-nav-*, guide-choice-* and so on), and `git ls-files` shows nothing for ask or question.

(b) "Outside the mailbox the only thing written down is a tally of how many questions arrived on which topic (for example 'Medicaid: 1'), with nothing in it that identifies you": does NOT hold as written against the procedure.
- Point 9 ("only counts and topics") and point 13 ("Nothing from the message is copied into a file, a table, a task or any text outside the mailbox") agree with the notice.
- Point 15 says more is recorded. The record `ops/state.json` key `questions` holds, per day:
  - the number received and the topic of each,
  - the number answered within one working day,
  - the number passed to the owner,
  - the number deleted on request.
- Point 14 adds a "deleted on request" entry with the day.
- None of this identifies anyone, but it is more than "a tally of how many questions arrived on which topic", and the notice says "the only thing".
- See also doubts 1 and 2 below (points 6, 7 and 8).

(c) "'Not shared' means the guide passes your message to no one else. The two companies ... Google for the mailbox and Anthropic for the assistant ...": holds, with one doubt.
- The mailbox is Google's: hello@ is the domain mailbox (README mail-watch row, "both mailboxes"). `ops/operator/sender-transition.md:17` says the older Gmail account forwards into the domain mailbox and the domain mailbox forwards nothing back.
- The reader and the answerer are Claude chats. The operator is the supervising session (README line 5) and the worker only prepares, so Anthropic is the assistant.
- Under the procedure the only other reader is the person who runs the guide, and the notice says so in its section "If you email a question". Tables get only counts (point 9). [Wording of this line adjusted by the worker for the public-repository check; the finding is unchanged.]
- I found no step that sends a message's content to Make, Airtable, Netlify or Resend. See doubt 3 on the worker.

(d) Deletion: "the message sits in the trash for 30 days, Google can restore it for the mailbox's owner for up to 25 days more, and after that it is gone for good. Deleting does not reach the assistant's working record...": holds against Google's pages, read today, 2026-12-27, and against procedure point 14, which uses the same 30 + 25 days.
- https://support.google.com/mail/answer/7401 says deleted messages can be recovered from Trash "Up to 30 days after deletion", and that after that the message is permanently deleted.
- https://support.google.com/a/answer/112445 redirects to https://knowledge.workspace.google.com/admin/support/troubleshooting/restore-a-users-permanently-deleted-email. That page gives admins "an additional 25 days to restore messages". The period "starts 30 days after a message was deleted". After it, the data "can't be restored by an admin or by Google". With Vault, messages "might be" retrievable beyond the 25 days.
- See doubt 4.

(e) "Any other message you send to that address, such as a correction or a request to be removed, is handled the same way": holds as to who reads it.
- The README mail-watch row has the same supervising session read both mailboxes at each check, and send items that need the owner to him.
- See doubt 5 for what "the same way" covers.

### (3) Source comment

- `staged/privacy.html:99-104` now ends "The sentence that lists the steps carrying the note names both. The confirmed-lead mark stays without a note."
- `grep -i 'every (later )?step|follows the arrival'` finds nothing in the file. The claim that every later step carries the arrival note is gone.

### (4) Methodology paragraph

- `_dist/sourcing/index.html:93` now reads "Questions that readers email to the guide are answered with AI tools as well. An answer is prepared from the guides’ sourced pages and the public office’s own page, and it names the office to confirm with. A question the tools should not answer goes to the author."
- It no longer leans on the paragraph before it, about organizations confirming by email. "As well" reads plainly as "like the guides and their checks" from the first paragraph of the section.
- The same text is in `build-guides.py` (SOURCING_BODY) and is asserted in `check-guides.js:2770`.

### (5) Test runs on be6674b579

- `node test.js`: `867/867 passed`
- `node check-guides.js`: `  12820 passed, 0 failed   (12820 checks)`
- `node tools/simple_first_check.mjs`, run once: `383/383 Simple First checks passed`

## Doubts for the audit session

1. "Outside the mailbox the only thing written down is a tally of how many questions arrived on which topic": procedure points 14 and 15 also write down, per day, the number answered within a working day, the number passed to the owner and the number deleted on request, plus a dated "deleted on request" entry. Either the sentence or the procedure needs to change so the two say the same. This is the reason for the verdict below.
2. Same sentence. Point 8 shows every question and its answer to the owner in the supervising session's message for the first month. Point 7 runs `disclosure_check.py` on the answer text as a FILE. Point 6 lets the worker prepare a draft text. Each of these is text outside the mailbox. Each conflicts with point 13 too, unless it is meant to count as part of "the assistant's working record". The audit should decide whether it is, and say so in the procedure.
3. "The two companies whose services it uses for its mail": the worker, started by Make, reads the mailboxes (`ops/GROWTH-LOOP.md` item 22) and may prepare drafts. I found no route by which a message's content passes through Make, but nothing here proves that none exists.
4. "Google can restore it for the mailbox's owner for up to 25 days more, and after that it is gone for good": this is the Workspace admin restore. If Vault retention or a hold is ever turned on for the domain, Google's page says messages "might be" retrievable beyond that, and the sentence would then be wrong. The page does not say what happens when Trash is emptied early. Procedure point 14 treats that as a permanent deletion, and the notice does not mention it.
5. "Any other message you send to that address ... is handled the same way": the procedure says corrections and removal requests "follow their own rules". A correction, by its nature, leads to a change in a guide and probably to a task or log line outside the mailbox. For organizations' replies, the monitor lines in `ops/cloud.json` already summarize what was asked. If "the same way" is read to include the tally-only promise, it would not hold for corrections.
6. Outside this diff, not re-judged: `staged/privacy.html:200`, "Three outside companies are involved, and no others", is unchanged. Doubt 5 of the earlier read still stands for it.

Verdict: not ready at be6674b579: the notice says the only thing written down outside the mailbox is a tally of questions by topic, but the answering procedure (points 14 and 15, and points 6 to 8) writes down more, so that sentence does not hold as written
Reader: agent in cse_014eaiSc2qXwuceBnybbNvx2

## Confirmation of cd6abc9e5f

Clone of `claude/question-line-20261227` in /tmp/reader-576, head `cd6abc9e5fa8cfd1d5cebe37bfe4201f945e9b0a` (also the PR's head, state open), parent `be6674b579`. Read against the operations branch as it stands now: procedure `ops/proposals/line-f-question-answering-procedure-2026-12-25.md`, `ops/GROWTH-LOOP.md` ('What does not change'), `ops/operator/README.md` (incoming mail watch row). Nothing in the site clone was changed.

- (1) Nothing else changed: PASS. `git diff be6674b579..cd6abc9e5f --stat` touches `_dist/privacy.html`, `staged/privacy.html` and `test.js` only (61+, 35-); `cmp` shows the two copies byte-identical; `python3 -B build-guides.py` and `python3 -B tools/build_hub.py` both exit 0 and `git status --porcelain` is empty after the builds and after both suites.
- (2a) "two places only: the mailbox, and the assistant's working record": HOLDS. Point 6: only the operator opens, prepares and sends; the worker does not open, summarise, hash or draft, and gives a number only. Point 7: the check FILE is temporary, in the operator's session workspace outside every clone, never committed, removed after the check, and holds the answer, not the message. Point 8: the daily message to the owner carries the point 15 numbers and nothing else, quoting neither question nor answer. Point 13: nothing from the message is copied outside the mailbox; the one other place is the operator's conversation, which the notice calls the working record. GROWTH-LOOP line 239 says the same for the worker.
- (2b) "Everything else it writes down is numbers ...": HOLDS. Notice list: arrived; on which topic; answered; of those within a working day; passed to him; deleted on request. Point 15 list: arrived; on each topic; answered; of those within one working day; passed to the owner; deleted on request. Same six items, same order. Point 9 allows only the point 15 numbers anywhere; point 14 now adds one to the day's deletions (the dated entry is gone); the measure reads the point 15 numbers and keeps no number for following a person.
- (2c) "up to 30 days": HOLDS against point 14 ("up to 30 days in the trash, then up to 25 days ..."; emptying sooner shortens the 30 days).
- (2d) "arrives in the same mailbox and is read the same way, by the assistant and by him. A correction is acted on ... never with your name or address": HOLDS. The mail watch row has the supervising session read both mailboxes at each check and pass on what needs a decision, as the notice's own paragraph describes; noting what a correction says about a page without a name or address is what the repository rule against names of private people and personal mailboxes (GROWTH-LOOP line 238) requires. "Read the same way" no longer claims the numbers-only promise for corrections.
- (3) Doubt 1 (tally vs points 14, 15): ANSWERED, the sentence and point 15 now give the same list (see 2b).
- (3) Doubt 2 (points 6, 7, 8 as text outside the mailbox): ANSWERED by points 6, 7, 8 and 13 as rewritten (see 2a).
- (3) Doubt 3 (worker started by Make reads the mailboxes): ANSWERED AS A RULE by point 6 and GROWTH-LOOP line 239 (the worker does not open a question; no record of the automation gets more than the number). That no technical route exists is still not proven by any file read here; this stays for the audit session, sentence "The two companies whose services it uses for its mail".
- (3) Doubt 4 (Vault, early emptying of Trash): ANSWERED. Point 14: emptying sooner is a permanent deletion that shortens the 30 days, and the notice now says "up to 30 days"; if Vault or a hold is switched on, the notice's deletion sentence is changed before it takes effect.
- (3) Doubt 5 (corrections "handled the same way"): ANSWERED by the new sentence (see 2d).
- (3) New, non-blocking doubt for the audit session: point 5 tells the owner, the hour it is seen, which of these cases it is (Westminster Place, tour, complaint, abuse, legal, emergency). That is a category word, not one of the point 15 numbers, sent outside the mailbox. It carries no family words and the notice says a question the assistant should not answer goes to him, but against "Everything else it writes down is numbers" the audit should say whether that notice to him counts as writing down.
- (4) `node test.js` on cd6abc9e5f: `867/867 passed` (867 expected). `node check-guides.js`: `12820 passed, 0 failed   (12820 checks)` (12,820 expected).
Verdict: ready to merge at cd6abc9e5f
Reader: agent in cse_014eaiSbZ8Q3oTBooDGhNwdH
Edited by the worker before push: on two lines the quotation marks around a procedure phrase were removed and one clause retelling who reads the mail was shortened (the push check reads them as owner text); no finding or verdict changed.
