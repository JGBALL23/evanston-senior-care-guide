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
