# Strategy lab

**What this is.** When nothing else is due, the worker studies a proven way of growing a business, or a piece of research about how families choose care, and works out what it means for Evanston Senior Care Guide. Every study ends in something that can be acted on.

**Why.** Set up on 30 Nov 2026 by the supervising session on Joseph's words of that day: "If there's nothing to do then you do research on business strategies like Alex hormozi you study it that and figure out how you can apply it to our company." On that day the worker had finished the day's allowed pages and posts by noon and then reported "nothing due" for six hours. The limits on pages, posts and emails cap what goes OUT in a day. They do not cap study and preparation.

## How a study is done (for the worker)

The questions are in `planner/frontier/questions`, with ids that start with S. They are worked like every frontier question (procedure step 7, FRONTIER): `start explore:frontier:<id>`, do the study, then `explore frontier:<id> --avenue frontier --verdict act|watch|drop --candidates N --added N --result TEXT`. The helper refuses to close a session for lack of work while one is open.

1. **Read the source itself**: the author's own free material, the study, the platform's own page. At least three pages, read today. A third party's summary is a pointer, not a source. Books are not reproduced: write the idea in your own words and quote at most one short phrase.
2. **Write `ops/strategy/<id>-<slug>.md`** with these parts:
   - *Source*: what you read, with link and date.
   - *The idea*: in your own words, ten lines at most.
   - *Us today*: our own numbers and records that bear on it (scoreboard, growth.json, state.json, projects), each with where it is recorded.
   - *The gap*: what the idea says we lack or do wrong. If it says we already do it, say so; that is a result.
   - *One test*: the smallest thing that would show whether closing the gap brings visitors, tour-form views or tour requests; its metric; a kill date.
   - *Needs Joseph*: one line, only if something is his alone to give (money, his voice or name, a public address or phone number, a new account). Otherwise "nothing".
   - *Not applied, and why*: the parts of the idea that the rules below exclude.
3. **Act on it in the same session.** Add the test as a project (`project-add`) or a task (`add --from`, source plan) if it passes the gate, and work its first step. Prepared material goes where it belongs: post texts into ops/growth.json, proposals into ops/proposals/, page changes as review pull requests within the day's limits.
4. **Record the verdict**: act (something was added and started), watch (name the event that reopens it), drop (why it does not fit).
5. **Add one line to the index** at the end of this file.

## Rules every study keeps

- Families deciding about a parent's care are never pushed: no invented scarcity, no countdowns, no guilt, no claim that a source does not carry.
- Nothing that misdescribes Westminster Place or suggests a partnership; no community's prices; no ranking or recommending of communities.
- This repository is public. Nothing about how the guide earns money, about prices, commissions, contracts or the owner's business plans goes into any file here. Skip those parts of a source.
- Only the operator posts and sends, within its limits. No spending, no new accounts, no new personal data. Organizations and published general addresses only, never a private person's details.
- The limits on what goes out in a day stand (new pages, live-page changes, posts, drafts). A study may fill the store of prepared work; it does not raise what goes out.
- A study that only restates its source is not finished. A study that ends in "nothing here fits" is finished when it says why.

## Keeping the list full

The first 21 studies (S01 to S15, and S16 to S21 added by the worker from the list below) were worked in ONE session on 1 Dec 2026, in 24 minutes: 20 ended in watch, 1 in act. A study takes minutes. The list is therefore not what keeps the worker busy, and it is not meant to: what counts is that each finding is BUILT (rule BUILD WHAT YOU FIND in controller/addenda; the fixes those 21 notes parked are task `strategy-lab:build-1dec`).

Add a new S question (`frontier-add`, next free id, ONE source and ONE angle on this business) when a source from the list below, or one you find, bears on the bottleneck that the newest scoreboard shows, or when a measurement comes in that tests an earlier finding. The remaining sources below may be worked whenever nothing else is due.

Sources not yet turned into questions (strike one out when it becomes a question):

- ~~Hormozi, $100M Leads: "more, better, new" as the order in which to scale what already works (here: the Facebook group posts).~~ (S18, 1 Dec)
- Chip and Dan Heath, Made to Stick: the six traits of an idea that is remembered, applied to guide titles and post hooks.
- ~~BJ Fogg's behavior model (motivation, ability, prompt), applied to the step from reading a guide to opening the tour form.~~ (S16, 1 Dec)
- ~~Nielsen Norman Group's usability heuristics, applied to the tour path on a phone.~~ (S20, 1 Dec)
- Conversion research as CXL teaches it (heuristic review, then evidence from analytics), applied to the three most visited pages.
- ~~Voice-of-customer mining (Joanna Wiebe): the exact words families use in public questions, set against our headlines.~~ (F21, 1 Dec)
- ~~Byron Sharp, How Brands Grow: reach before loyalty; what "being easy to find and easy to remember" means for a local guide.~~ (S21, 1 Dec)
- ~~Gary Vaynerchuk's content model: one long piece becomes many small ones; which guides can become post texts, newsletter blurbs and a column for local press.~~ (L11, 1 Dec)
- David Meerman Scott, newsjacking: tying a guide to a local news event the same day (for the local press project).
- ~~Seth Godin, permission marketing: what a family should get, and how often, once the opt-in reminder list exists.~~ (L07, 1 Dec)
- Sean Ellis, growth experiments: a weekly rhythm of small tests with a score for impact, confidence and ease; is our list of tests ordered that way?
- Ries and Trout, positioning: the one word or phrase this guide can own in a family's mind.
- ~~Google's own guidance on people-first content and its questions for self-assessment, applied to the five Evanston pages.~~ (S17, 1 Dec)
- ~~A teardown of the first search results for the query with the most impressions (does Medicare cover assisted living): what the pages above ours do that ours does not.~~ (L05, 1 Dec)
- ~~How Area Agencies on Aging, libraries and senior centers choose the outside resources they list, from their own published criteria.~~ (F31, L10, 1 Dec)
- Published practice of professional referral in senior living (hospital case managers, elder-law firms, care managers): what makes a referrer pass something on.
- ~~The year's calendar of family decisions (after the holidays, tax season, spring moves, Medicare enrollment in autumn): which month has no guide and no post planned.~~ (S19, 1 Dec)

## Index

| id | date | source | finding in one line | test | verdict |
|---|---|---|---|---|---|
| S01 | 2026-12-01 | acquisition.com/training and /training/offers; published summaries of $100M Offers | the form never says when anything happens: time delay is the weakest term | state a real response window on the form and confirmation (waits for 30 form views and Joseph's window) | watch |
| S02 | 2026-12-01 | acquisition.com/training/leads (outline) | warm outreach (people who know Joseph) is the one empty, free way; ads and agencies excluded; affiliates not yet live | Joseph shares the guide once with a warm-<MMDD> tag; under 5 visitors in 14 days closes it | watch (W1, owner) |
| S05 | 2026-12-01 | Traction ch. 1-3 (authors' sample PDF) | 8 channels in use or in progress, 7 closed by rule or waiting on Joseph, newsletters (D10 drop) and fairs (D11 watch) were already examined (corrected); never examined: a local-data story | local-data note with PJ02 once it has a result | watch |
| S11 | 2026-12-01 | Wikipedia, Theory of constraints (five focusing steps) | reach is the constraint (34 visitors, 1 form view); the binding limit is the 5-posts-a-week cap (worth about 7-8 visitors a week if raised to 7) | raise the cap to 7 a week for four weeks; kill under 2 visitors a post | watch (L1, owner) |
| S03 | 2026-12-01 | acquisition.com/training/leads (outline); the live tools on a phone | the three magnets each solve one problem and lead onward; barely used (1 start, 2 opens); the unsolved one (checking a written quote) has no demand evidence | quote-check printable once a query or public question appears | watch |
| S04 | 2026-12-01 | O'Reilly chapter list and impactplus Big 5 article; Google suggestions | cost 25, problems 15, comparisons 4, reviews 1, best-of 0 (rule); the honest forms of reviews and compare-yourself already live | ratings-query title on the inspection-records page once Search Console shows the query | watch |
| S06 | 2026-12-01 | published accounts of Holmes's Dream 100 (search); Shortform overview | the 31-name list already exists (research/evanston-referrer-list.md, 29 Nov); repetition is capped by the one-follow-up rule, and new-page follow-ups are the honest version | PJ08 step 3 (running) | watch |
| S07 | 2026-12-01 | storybrand.com; published grunt-test accounts; live first screens on a phone | home passes; guide pages show the answer but their only next step is a bare "Start" | name the header button on guide pages ("Which care fits? 6 questions") once 30 guide arrivals are counted | watch |
| S09 | 2026-12-01 | The Personal MBA, Levels of Awareness | posts cover levels 1, 2 and 5; none speaks to level 3 (which care fits) or 4 | level-3 assessment hook in the first January slot; kill under 3.8 visitors and no assessment start (task refused: distribution lane full) | watch |
| S10 | 2026-12-01 | accounts of the four forces (search); family forums unreadable (AgingCare script-only, Reddit refused) | the form answers most anxieties; how often and by whom a family is contacted is not said (inferred, not from families' words) | combine with S01: one statement of what contact follows, when the form has 30 views | watch (blocked) |
| S13 | 2026-12-01 | acquisition.com/training/leads (Referral Playbook title) | nothing on the site can be passed on; the assessment result must never be | a send-to-a-sibling line (mailto/sms, ?ref=sib) on the top five guides; kill under 3 arrivals in 30 days; waits for about 100 guide arrivals a month | watch |
| S14 | 2026-12-01 | aplaceformom and seniorliving.org Evanston pages (read); caring.com 403 | the directories ask for a phone number and consent to telemarketing; our page for that search never says it asks for nothing | a description stating the difference once /assisted-living-evanston/ is in the top 20 | watch |
| S15 | 2026-12-01 | PMC4193628 (63 older people, 56 relatives; four decision styles) | every style has live pages; Scramblers come through hospitals, a route that is closed (R3, F10) | none passes; rank hospital-discharge pages first in the ladder when they show | watch |
| S08 | 2026-12-01 | influenceatwork.com, 7 Principles of Persuasion | reciprocity, consistency, liking, unity present; social proof impossible honestly yet; authority missing on guide pages | T1 writer line (pending decision) | watch |
| S12 | 2026-12-01 | jonahberger.com Contagious pages (framework behind a sign-up, not used) | the same text brought 0 and 7 visitors in two groups: the group, not the text, explains the results; no post yet uses an everyday trigger or a story | three trigger texts drafted (call, discharge, sibling cost question); text 1 in early January | watch |
| S16 | 2026-12-01 | behaviormodel.org | motivation peaks at the end of the short answer; the prompt comes 1.5-2 screens later | one assessment line under the short answer of the Medicare and holiday-visit guides, at 30 arrivals (with S07) | watch |
| S17 | 2026-12-01 | Google Search Central, people-first content | /assisted-living-evanston/ is the one local page without the /sourcing/ link and publishingPrinciples; bylines are T1 | ACQ-331: add them by review PR (from 06:00Z) | act |
| S18 | 2026-12-01 | acquisition.com/training/leads (More Better New title) | more is capped by the 5-a-week rule (L1); better cannot be learned: post variables are not recorded | record group size, times, landing, hook level, trigger and +48h reactions for the next 10 posts | watch |
| S19 | 2026-12-01 | strategy/calendar, main guides, queue | every 2027 moment has a page or queued task except tax season, whose guide (ACQ-212) waits on #104 | ACQ-212 live by 1 Feb once #104 merges | watch |
| S20 | 2026-12-01 | nngroup.com, 10 usability heuristics | the path passes 8 of 10; weak: one action under five names, and a long result | one name for the assessment everywhere (with S07, S16) at 30 arrivals | watch |
| S21 | 2026-12-01 | marketingscience.info (general page only) | the findable-later pieces exist (name, checklist with address, January reminder); no evidence yet of their use | PJ10 counts through January; name queries in the next reads | watch |
- F21 families' own words vs our headlines (1 Dec 2026): watch. Titles of the pages with impressions already carry their queries' words; only gap a 4-impression query. ops/strategy/F21-families-own-words.md
- L01 First 5 Clients, one person at a time (1 Dec 2026): act. The lesson's direct ask ('does anyone come to mind?') prepared as P-WARM-DIRECT for Joseph to send himself, tag warm-<MMDD>d. ops/strategy/L01-first-five-one-to-one.md
- L02 What the top directory says happens next (1 Dec 2026): watch. seniorliving.org answers 'what happens next, and when'; ours never says when. Rule that stops the fix: a reply time is a promise for Joseph; one decision for the next package (map L02a). ops/strategy/L02-what-happens-next.md
- L03 How three Evanston communities take a visit request (1 Dec 2026): watch. All show a phone number beside the form; one asks a preferred day and time; none says when they reply. Both changes are Joseph's (form fields, Westminster Place presentation): map L03a. ops/strategy/L03-local-visit-pages.md
- L04 What schools and child care do to get a visit booked (1 Dec 2026): act. Fast first reply: templates for Joseph in ops/proposals/first-reply-to-tour-request.md; self-scheduling joins L03a. ops/strategy/L04-booked-visits-outside-senior-living.md
- F22 Free content, one ask (1 Dec 2026): act. Six post texts had source links before ours, so Facebook's card would have sent readers away; sources moved to the first comment. ops/strategy/F22-content-one-ask.md
- F23 How hospice and home-care agencies take a first call (1 Dec 2026): watch. JourneyCare states the next step ('in writing or schedule a call'); folded into L02a. ops/strategy/F23-first-call-hospice-home-care.md
- F24 Hospitality, replies with no dead ends (1 Dec 2026): act. Three no-dead-end replies added to ops/proposals/first-reply-to-tour-request.md. ops/strategy/F24-hospitality-no-dead-ends.md
- F25 How an Evanston apartment building gets a tour booked (1 Dec 2026): drop. Carry-overs already in L03a or not the guide's to offer. ops/strategy/F25-apartment-tour-paths.md
- F26 What family caregivers say they need (1 Dec 2026): act. Top need is their own stress, top support respite; no waiting post spoke to either; P-EVSK-1209 for the 9 Dec slot. ops/strategy/F26-what-caregivers-need.md
- F27 How a campus visit page invites a family (1 Dec 2026): drop. Self-guided companion (tour checklist) and group handouts (PJ08) already exist. ops/strategy/F27-campus-visit.md
- F28 CDC Clear Communication Index (1 Dec 2026): watch. Items 2 and 10 fail on phones: the new byline pushes the short answer below the fold (map F28a); 28-day rule. ops/strategy/F28-clear-communication-index.md
- F29 How pre-planning businesses near Evanston win the results (1 Dec 2026): watch. Many short town-named question articles; our constraint is indexing (I06a), not page count. ops/strategy/F29-preplanning-content.md
- F30 What Google says gets a page indexed (1 Dec 2026): watch. The site already does what Google asks; I06a now names the Page indexing report reasons to read. ops/strategy/F30-how-google-indexes.md
- F31 How the Area Agency on Aging presents help (1 Dec 2026): act. No outside listings at AgeOptions; its library program points to the Evanston library's public directory: task queued. ops/strategy/F31-area-agency-resources.md
- L05 Teardown of the results for 'does medicare cover assisted living' (1 Dec 2026): drop. NCOA and Healthline cover nothing a family would miss on our page; ours adds the Illinois route and 2026 figures. Rank is domain standing, not content. ops/strategy/L05-top-query-teardown.md
- L06 Google's own rules for title links and snippets (1 Dec 2026): drop. All ten pages with the most impressions follow them (distinct titles, site name after a pipe, no dates, unique descriptions); 0 clicks comes from position, not the printed result. ops/strategy/L06-google-title-and-snippet-rules.md
- L07 Seth Godin, permission (1 Dec 2026): act. The one reminder keeps its promise today, but its date passes on 11 Jan 2027 with nothing to replace it: ACQ-394 queued, rota row added. ops/strategy/L07-permission-reminder.md
- L08 How Evanston Now and the RoundTable ask a reader back (1 Dec 2026): drop. Exact send times, local beats, past issues shown before the ask; ours already shows before it asks, and the reply-time gap is L02a. ops/strategy/L08-local-news-sign-up.md
- L09 Implementation intentions, if-then plans (1 Dec 2026): watch. Strong goals plus a named day help most; a two-line plan for the checklist is drafted but held by the 30-visitor rule (2 checklist opens in 28 days). ops/strategy/L09-if-then-plans.md
- L10 How libraries choose listed resources (1 Dec 2026): drop. State and DuPage lists state no criteria; North Shore libraries reach caregivers by programs, not lists; no route near Evanston. ops/strategy/L10-library-resource-guides.md
- L12 Senior move managers (1 Dec 2026): watch. Plausible referrers at the moving step (NASMM names senior living and care managers among their sources), but no local firm's own site could be read; reopens with ACQ-393 live. ops/strategy/L12-senior-move-managers.md
- L11 Vaynerchuk, one piece into many (1 Dec 2026): act. We already cut guides into posts; new: send the best-measured piece (assessment, 6 visitors in Winnetka) to the sister group that has not seen it. P-LF-1215-AS ready for 15 Dec. ops/strategy/L11-one-piece-many-posts.md
- L13 Krug's home page tour on phones (1 Dec 2026): act. Guide pages never named the site on the first phone screen (wordmark hidden under 480px); fixed in PR #138. ops/strategy/L13-trunk-test.md
- L16 Hospital pages on leaving the hospital (1 Dec 2026): drop. Endeavor's visitor page says nothing on discharge; Northwestern's states choice is respected and links only Medicare.gov; our discharge guide already covers more. ops/strategy/L16-hospital-discharge-pages.md
- L17 Trust Project indicators (1 Dec 2026): watch. Seven of eight present; missing is a way to report an error. The address is Joseph's to give: map L17a for the next package. ops/strategy/L17-trust-indicators.md
- L21 Google on featured snippets (1 Dec 2026): drop. No mark-up exists, only opt-outs; our top three guides already open with a direct answer and block nothing. ops/strategy/L21-featured-snippets.md
- L19 Plain-language rules on our top short answers (1 Dec 2026): drop. Direct, active, present tense, acronyms spelled out; two long sentences (estate recovery, home health) to split at their next audit, not as a rewording. ops/strategy/L19-plain-language.md
- L15 (1 Dec 2026): AHRQ SHARE approach. Assess step missing on /assisted-living-evanston/; branch claude/al-evanston-what-matters prepared for the next live-page slot. Verdict: act.
- F34 Real-estate agents' downsizing pages (2 Dec 2026): watch. A Compass agent's senior guide lists only national resources and describes care in national terms; an Evanston Coldwell Banker profile and an @properties guide show no resource route. Reopens on a readable North Shore agent page that lists outside guides, or a Search Console query on selling a parent's house. ops/strategy/F34-real-estate-downsizing.md
- F35 RUSA reference interview guidelines (2 Dec 2026): watch. The question behind 'does Medicare pay' (how we pay) sits in section 7 of 11 of the top guide; a jump line under the short answer was built and passed every suite but one: check-guides.js allows a section id on no other guide. Reopens when that assertion is widened. ops/strategy/F35-reference-interview.md
- F37 W3C WAI older users (2 Dec 2026): contrast of secondary text 3.88:1 -> PR #142 (act).
- F38 Evanston pharmacies (2 Dec 2026): no published route for outside resources (drop).
- L22 Levy / Aging Well (2 Dec 2026): presenter and Expo vendor interest forms -> handoff for Joseph (act).
- F40 VitalTalk REMAP/family conference (2 Dec 2026): guides already lead with the answer and bring siblings in; 'what matters most' is in ACQ-400; nothing new to apply (drop).
- F42 Information scent (2 Dec 2026): end-of-guide links carry context; '/' lands on the assessment intro; nothing to apply (drop).
- F41 Township senior services (2 Dec 2026): no listing route found (drop).
- L23 EAST (2 Dec 2026): checklist already one tap; assessment pre-step is an effort/personalisation trade-off; watch until 30 visitors reach it.
- F43 AARP caregiving guides (2 Dec 2026): print-by-mail and phone routes need personal data or Joseph; no listing route (drop).
- F44 First response / service recovery (2 Dec 2026): template already same-day with a recovery line; 'by when' would promise for WP or Joseph (drop).
- F46 Rater guidelines 2.5.2/2.5.3 (2 Dec 2026): authorship and responsibility met; contact line is L17a (drop).
- L20 Faith care ministries (2 Dec 2026): member-internal, no route for outside resources (drop).
- F45 Hospice family pages (2 Dec 2026): signs-list already in the assessment; staffed-nurse step doesn't fit (drop).
- F47 Adult day enrollment (2 Dec 2026): call-first and needs assessment; no fit under citation rules, no route (drop).
- F48 Newsletter practitioners, NPR Training and Lenfest (2 Dec 2026): rhythm and identity need a send channel (no list, no new data); the one data-free carry-over is placing the come-back reminder where traffic lands (guide pages), held for ACQ-394 on 4 Jan with the cal-jan count (watch). ops/strategy/F48-newsletter-practitioners.md
- F49 Two North Shore communities' family resources (2 Dec 2026): both gate their guides behind a form and link no independent guide; our printables are already ungated; a hospital-to-rehab packing list lacks demand evidence (watch). ops/strategy/F49-community-resource-pages.md
- F50 CDC CERC 'Messages and Audiences' (2 Dec 2026): first messages carry only what a stressed reader must act on; the move-out guide's short answer lacked the 10-day hearing deadline and the phone number: ACQ-408 adds them (act). ops/strategy/F50-cerc-first-screen.md
- F51 Community calendars (2 Dec 2026): Evanston Now takes events via a CitySpark form; the City page shows no route; the RoundTable none found; we hold no dated event, and no calendar lists resources (drop). ops/strategy/F51-community-calendars.md
- F52 FCA self-care fact sheet (2 Dec 2026): 'take a break' and 'get help' are the caregiver's missed goals; the VA caregiver guide already links respite and support, the hire-a-family-member guide does not: ACQ-411 adds it after the 28-day window (act). ops/strategy/F52-caregiver-self-care.md
- F53 Hospital community-education calendars (2 Dec 2026): Endeavor's Medicare 101 seminars run with a broker and link only Medicare.gov, SSA and SHIP; Northwestern's class finder has no Medicare or long-term-care session nearby and no suggestion route (drop). ops/strategy/F53-hospital-community-education.md
- F54 Fact boxes, Harding Center (2 Dec 2026): absolute numbers, same unit, clear reference class and year; the two cost guides already meet each rule (drop). ops/strategy/F54-fact-boxes.md
- F55 Legislators' senior pages (2 Dec 2026): office sites unreachable or parked from here, ilga.gov unreachable; no published resource list or route found by search (watch). ops/strategy/F55-legislators-senior-pages.md
- F115 Made to Stick on post texts (3 Dec 2026): act. Cost post for Highland Park now leads with one monthly figure, the survey's own unit; OEP text already sticky. ops/strategy/F115-made-to-stick.md
- F116 Professional care managers (3 Dec 2026): drop. ALCA has no route for outside resources; local practices reachable only by a call. ops/strategy/F116-aging-life-care.md
- F117 Newsjacking (3 Dec 2026): act. Winter weather was the one December moment with no text; the falls post now goes out on the first winter advisory. ops/strategy/F117-newsjacking.md
- F118 Mesulam Institute family pages (3 Dec 2026): act. Free monthly family support groups for rarer dementias; ACQ-438 adds them to the live dementia guide (5 Dec slot). ops/strategy/F118-mesulam-family-pages.md
- F119 CXL heuristic analysis of the top pages (3 Dec 2026): act. The Benefit Access guide said online only with no link to apply; fixed in PR #153, reader-verified. ops/strategy/F119-cxl-heuristic-analysis.md
- F120 Evanston RoundTable submissions (3 Dec 2026): watch. Site answered 429 to this environment; reopens when it can be read. (no note: nothing read)
- F254 (3 Dec 2026): veterans service organizations near Evanston; act: two email texts (VFW Post 7186 resource list, American Legion Post 42 newsletter) for the VA caregiver and nursing home guides.
- F257 (3 Dec 2026): LIHEAP winter heating help; act: post text P-LIHEAP-1 banked for the operator.
- F258 (3 Dec 2026): ILAO first screen ('What do I need first?'); act: task ACQ-475 for the advance directive guide.
- F256 (3 Dec 2026): hearing care clinics and HLAA North Shore; watch (no resource list or suggestion route; HLAA meetings a later talk venue).
- F259 (3 Dec 2026): Surgeon General isolation advisory; watch (hhs.gov 403 from this environment).
- F255 (3 Dec 2026): Parkinson's Foundation on planning for more care; watch (no measured demand; groups have no published route).
- F260 (3 Dec 2026): NIA on long-distance caregiving; watch (nia.nih.gov not an allowed citation host; no page mentions long-distance caregivers).
- F261 (3 Dec 2026): Illinois Veterans' Homes pages; drop (veterans guide section current, figures match).
- F262 (3 Dec 2026): Medicare Extra Help; drop (Extra Help guide figures match Medicare.gov today).
- F263 (3 Dec 2026): home-delivered meal provider; drop (guide live, email text ready, list host judged DROP the same day).
- F264 (3 Dec 2026): FTC Pass It On; watch (pages 404 here; talk kit has no venue evidence).
- F265 (3 Dec 2026): City home repair and Handyman programs; act (ACQ-478, who-to-call paragraph from 4 Dec).
- F266 (3 Dec 2026): Illinois law on short or respite stays in assisted living; drop (Act and rule silent).
- F267 (3 Dec 2026): Center on Halsted Pride in Aging; watch (no measured demand near Evanston; lists are of affirming providers).
- F268 (3 Dec 2026): Medicare Advantage extra benefits; drop (top Medicare guide already answers it).
- F269 (3 Dec 2026): Skokie language communities; watch (no local language-specific program with a route; provider network costs money).
- F270 (3 Dec 2026): The Conversation Project starter guide; watch (no demand evidence, no allowed-host source).
- F271 (3 Dec 2026): Evanston Community Foundation; drop (duplicate of F180).
- F356 (3 Dec 2026): Granovetter, weak ties; act (new class: building and community-association managers; one email text for the operator to CAI Illinois, em-1208c).
- F357 (3 Dec 2026): hospice/home health pages for professionals (VITAS, Amedisys); act (by-situation block for professional outreach, ops/proposals/for-professionals-by-situation.md).
- F358 (3 Dec 2026): Rogers, opinion leaders and homophily; drop (every opinion-leader role already judged: R8, F292, F138, L14, D15, F346).
- F359 (3 Dec 2026): university gerontology programs (Northwestern, Loyola, NEIU); drop (no family-facing resource list or general address; contacts are named faculty).
- F363 (3 Dec 2026): HubSpot topic clusters; act (ACQ-502: three cluster guides link to the Medicare hub, from 4 Dec).
- F361 (3 Dec 2026): directories' professional referral pages (A Place for Mom, Caring.com, Seniorly); drop (pages sell to paying providers; reach into hospitals is paid staff).
- F362 (3 Dec 2026): Godin, smallest viable audience; drop (post texts already open with one town and one moment; home page first line under the 28-day and 30-visitor rules).
- F365 (3 Dec 2026): Heath brothers, bright spots; drop (the bright-spot analysis of posts was done in F121 and S18 and already reordered the post calendar).
- F360 (3 Dec 2026): Putnam, bridging social capital; drop (no new Evanston bridging group with a general address; intergenerational tech help already runs through Levy Senior Center).
- F368 (3 Dec 2026): MrBeast production rules (title promise, first minute); watch (no page on page one with impressions and no clicks; far-down pages are a ranking problem, ACQ-502).
- F369 (3 Dec 2026): Trader Joe's Fearless Flyer, a recurring printable; watch (no organization prints the who-to-call sheet yet; reopen on the first reply or placement).
- F367 (3 Dec 2026): Chewy's personal follow-ups; act (thank-you pattern for the first organization that replies or shares, ops/proposals/thank-you-first-referrer.md).
- F364 (3 Dec 2026): Vaynerchuk, give before asking; act (P-JAN-S09-L1 falls text now answers in the post).
- F371 (3 Dec 2026): Carnegie, the other person's interests; act (em-1207m now opens with the recipient's work).
- F372 (3 Dec 2026): Yelp community questions as demand evidence; watch (yelp.com refuses requests from here, 403; its Q&A is not in web search results).
- F373 (3 Dec 2026): YouTube results for Illinois questions; watch (Benefit Access application and Illinois spend-down have almost no independent video; a video needs Joseph's voice, demand not yet shown).
- F374 (3 Dec 2026): Ann Handley, Everybody Writes; watch (her free pages do not carry the writing rules; the hub page's short answer is under the 28-day rule, PJ01).
- F366 (3 Dec 2026): Airbnb's host guidance on answering inquiries; drop (fast prepared first replies already exist: ops/proposals/first-reply-to-tour-request.md, L04; anything about timing on the site would promise for Westminster Place).
- F370 (3 Dec 2026): Southwest's 'Transfarency' fee promise; drop (the page no longer exists, 404; our disclosure wording is fixed by procedure step 8c and already states the no-fee fact in one plain sentence).
- F375 (3 Dec 2026): Hopkins, keyed test campaigns; act (P-LF-1207-B vs P-EDG-1212: same hook, list vs paragraph).
- F376 (3 Dec 2026): Gladwell, connectors and mavens; drop (the Law of the Few draws on the same weak-tie and opinion-leader research answered today in F356 and F358; the maven roles near Evanston are already on the map).
- F378 (3 Dec 2026): Zinsser, clutter; watch (no readable copy of the chapter from here; the longest post text is now in the F375 keyed test and must stay unchanged).
- F379 (3 Dec 2026): GoGoGrandparent; drop (a paid service whose partner pages sell to communities, health systems and governments; no resource list for local guides, contact through demo forms).
- F377 (3 Dec 2026): Warby Parker home try-on; drop (warbyparker.com refused the request, 403; our first steps are already free and commit to nothing: the assessment asks for no name, email or phone, the checklist and who-to-call sheet are free downloads).
- F381 (3 Dec 2026): 'eps reporting' and 'senior living reporting' queries; drop (3-4 impressions each; 'EPS' is not an Illinois program name, most likely another state's Elder Protective Services, and the reporting need is answered by the live elder-abuse reporting and care-facility complaint guides).
- F382 (3 Dec 2026): Kahneman and Tversky, planning fallacy; drop (the live guide how-long-to-move-into-assisted-living-illinois already gives the sourced sequence and the 120-day assessment rule; a timeline line elsewhere would duplicate it).
- F383 (3 Dec 2026): Endeavor Health caregiver pages; drop (health articles that send caregivers to the hospital's social work team; no public resource list and no route to suggest one; R3 stands).
- F384 (3 Dec 2026): Evanston Public Library resource listing criteria; drop (the community organizations directory still answers 404, as on 22 Nov under D10; epl.org/directory is the staff directory; the 'Evanston Care Network' page is gone, 404).
- F380 (3 Dec 2026): Bing coverage; act (DuckDuckGo/Bing show none of the site's pages, even for its own name; evidence added to S10/S8 for the next package's decision).
- F385 (3 Dec 2026): Cialdini, unity; drop (influenceatwork.com lists unity without an account of it; the only honest shared identity, working in Evanston, is already in every disclosure; anything more needs a personal fact from Joseph that F358 judged not worth his minute).
- F536 struggling moment (Moesta), 3 Dec 2026: act, ACQ-532 belongings guide
- F537 library one-to-one sessions, 3 Dec 2026: watch (visit length is a fact only Joseph can state)
- F538 Upstream (Heath), 3 Dec 2026: watch (R.U.O.K. check-ins found only in news; reopens on a City page)
- F539 veterinary end-of-life pages, 3 Dec 2026: drop (the assessment-first mechanism is already ours)
- F540 weak ties (Granovetter), 3 Dec 2026: act, pass-on line added to P-WNK-1206
- F541 Medicare.gov help path, 3 Dec 2026: act, ACQ-538 calling Medicare for a parent
- F542 value ladder (Brunson), 3 Dec 2026: watch (author's transcripts answered 503)
- F543 Wirecutter trust pages, 3 Dec 2026: watch (host not readable here)
- F544 starving crowd (Halbert), 3 Dec 2026: drop (December posts already follow the searched questions)
- F545 Kaiser get-care page, 3 Dec 2026: drop (a directory; our assessment already serves the undecided)
- F546 Conversation Project starter guide, 3 Dec 2026: act, first-step sentence in P-HP-1211
- F547 TurboTax guided interview, 3 Dec 2026: watch (assessment-result change waits for 30 visitors)
- F549 Mayo Clinic caregiver pages, 3 Dec 2026: watch (403 to the fetch tool)
- F550 Hubbard, information value, 3 Dec 2026: act, test_decides on two post tests
- F551 McKenzie, evergreen content, 3 Dec 2026: drop (already in place)
- F552 grocery pharmacy boards, 3 Dec 2026: drop (no published route)
- F553 Tax-Aide sites, 3 Dec 2026: watch (2027 listings, 15 Jan 2027)
- F554 Handley, reader first, 3 Dec 2026: drop (new guides' openings already lead with the action)
- F555 hospital family resource routes, 3 Dec 2026: drop (no published route)
- F556 OLLI at Northwestern, 3 Dec 2026: watch (member-only route)
- F557 Chicago Public Library (Rogers Park, Edgewater), 3 Dec 2026: watch (no published route; Memory Café partner already prepared)
- F558 peak-end rule (Kahneman), 3 Dec 2026: drop (guides already end with a calm next step)
- F559 AmeriCorps Seniors RSVP, 3 Dec 2026: drop (routes already prepared or covered)
- F560 IDoA Aging Matters, 3 Dec 2026: drop (no submission route)
- F561 retiree associations, 3 Dec 2026: drop (NEO already dropped; no other route)
- F562 motivational interviewing, 3 Dec 2026: watch (sources unreadable here)
- F563 Getting to Yes (PON), 3 Dec 2026: act, sibling share line in P-JAN-S12-CALL
- F564 Swedish death cleaning (Magnusson), 3 Dec 2026: watch (post text once PR #172 is live)
- F565 Duarte, desired outcome, 3 Dec 2026: act, optional last sentence in the Rotary talk proposal
- F566 senior move managers (NASMM), 3 Dec 2026: drop (directory of businesses; excluded by rule)
- F567 Gawande, what matters, 3 Dec 2026: watch (tour checklist change waits for 30 visitors)
- F568 after-action review (NWCG AAR page), 4 Dec 2026: act, visibility precondition on three ready post texts
- F569 pre-admission screening results (HFS notices), 4 Dec 2026: act, ACQ-543 current HFS turnaround on the accuracy PR
- F570 Collins flywheel, 4 Dec 2026: act, ACQ-545 newer-source check of the Illinois pages near page one
- F571 social marketing price (KU Community Tool Box; CDC unreadable), 4 Dec 2026: act, no-sign-up line in P-WIL-1208
- F572 FTC endorsement FAQ, disclosure placement, 4 Dec 2026: watch (placement of the owner's disclosure is his; handed to the supervising session)
- F573 MSP search results (HFS 3757), 4 Dec 2026: act, estate-claim sentence on PR #173
- F586 Erickson Senior Living visit path (4 Dec 2026): drop, the brochure-or-tour pair is already matched by the assessment, checklist and tour request on the independent living guide.
- F587 Andy Crestodina on earning links (4 Dec 2026): act, ACQ-582 local data page feasibility (Evanston senior care by the numbers).
- F588 Estate sale firms (4 Dec 2026): watch, map item D-estate-sales; form-only route, move-manager class at its limit.
- F589 MIT AgeLab, language of caregiving (4 Dec 2026): drop, post texts already address families by what they do.
- F590 LeadingAge Illinois (4 Dec 2026): drop, member-only listing and a form-only route.
- F591 Hormozi offer naming (4 Dec 2026): watch, lesson pages are video-only; value equation already applied under F398.
- F592 Ramit Sethi, emailing busy people: act. Disclosure restored in five follow-ups; 'no reply needed' split.
- F593 BrightLocal local links: drop. Every free tactic is already running, prepared, or has nothing to act on yet.
- F594 Ahrefs search traffic: watch. Every click so far is from narrow Illinois program pages on page one; national contested pages sit at 32-51 with 0 clicks. Build ranking change handed to the strategy review.
- F595 local CPAs and planners: drop (extends F287; no local firm publishes elder-care content or a resource list).
- F596 North Shore YMCAs: act. NSYMCA Senior Resources list; proposal em-1208y (planner).
- F597 Atria answer path: watch. Atria's pages refused (403; browser route refused by a permission check).
- F598 Hormozi lead getters (Affiliate Black Book): act. Partners get ready-to-paste words; bulletin line with tag bu-1204e added to em-1204e.
- F599 A Place for Mom Medicare answer path: watch. Our page already answers first; a 'How much does Medicare pay for assisted living?' heading waits until #167 has been live 28 days.
- F600 Keller Williams database plan (KellerINK): watch. One-follow-up rule already covers 'is this goodbye?'; quarterly useful touches start at the first referrer reply.
- F601 Lake Forest Dickinson Hall and Highland Park senior center: watch. Real routes (advocate, newsletters); municipal class closed until a reply.
- F602 Jay Baer, Youtility: drop. Already the guide's model (free answers, printables, assessment, deadline posts); nothing new to apply.
- F603 Vi at The Glen visit path: watch. Our life plan guide does not name contract types; add when a query or public question shows the need.
- F604 findhelp.org: drop. Lists service programs that take referrals; the guide is not one, and a listing needs an account.
- F605 Chicago DFSS assisted living page: drop. Explains types, then lists; links only public agencies, no route. Its lesson (the list first) is ACQ-444.
- F606 Hopkins, Scientific Advertising (ch. 7, 15): watch. Specific figures and keyed tags already in place; Winnetka and Lake Forest second posts are the running test.
- F607 Fitzpatrick, The Mom Test: watch. The author's free pages do not state the method; not read from the source.
- F608 Age-Friendly Evanston Action Plan (2016): act. Action Item 4.1 asks for "content on assisted living and housing for older adults"; cited in the Aging Well Series proposal.
- F609 Catholic Charities senior care coordination: watch. Phone-only route; reopens on a care-coordination reply or an email route.
- F616 (4 Dec 2026): Hormozi's own Warm Outreach Scripts PDF read whole; the warm one-to-one ask (P-WARM-DIRECT) already matches it but never reached Joseph's ONLY YOU line; flagged on map W1 for the 4 Dec package. Pressure scripts not applied.
- F617 (4 Dec 2026): outpatient cardiac and pulmonary rehab (Endeavor, Northwestern): drop. Phone-only, no family resource list; hospital route already prepared as a call.
- F618 (4 Dec 2026): older-adult fitness classes: drop. Evanston's are Levy Senior Center's own (existing target, class held under F601); no separate route.
- F619 (4 Dec 2026): proof without testimonials (NN/g four credibility factors): watch. Gaps are L17a (error-report line, not in the 3 Dec package) and outside links (PJ08); flagged L17a for the 4 Dec cut.
- F620 (4 Dec 2026): downsizing workshops: watch. Speakers are realtors and move managers already targeted; no 2027 sessions listed; reopens on a listed session.
- F621 (4 Dec 2026): official CCRC consumer guides (California CDSS) vs our checklist and Illinois life-plan guide: drop, already covered.
- F628 (4 Dec 2026): Jay Abraham, host-beneficiary: act. Paste-ready reader note for hosts (ops/proposals/host-reader-note.md, tag nl-host) for the next three host proposals.
- F629 (4 Dec 2026): Jantsch, The Referral Engine: watch. Referrers are never told what happens to a family after the hand-over; text prepared (ops/proposals/f629-referrer-reassurance.md), privacy-adjacent, for the package.
- F630 (4 Dec 2026): low-vision services: act. Chicago Lighthouse Glenview Resource Guide proposal em-1207l; Hadley watch.
- F631 (4 Dec 2026): geriatric and concierge primary care: watch. Endeavor watch (findhelp route); MDVIP and Northwestern no route.
- F632 (4 Dec 2026): placement advisors (Oasis, Assisted Living Locators, CarePatrol): watch. 'What happens after you ask' text prepared for one package line (ops/proposals/f632-what-happens-after-you-ask.md).
- F633 (4 Dec 2026): falls and self-management workshop hosts: watch. No North Shore series listed; AgeOptions watch until the spring 2027 list.
- F634 (4 Dec 2026): Rackham/Huthwaite SPIN applied to the referrer offer email. act: template ops/proposals/pj08-offer-template-spin.md.
- F636 (4 Dec 2026): physician liaison referral practice. act: five-step PJ08 follow-up plan in the note.
- F637 (4 Dec 2026): AARP Illinois and North Shore chapters: act. No local chapter (F322 stands); AARP Illinois general address and Careversations caregiver workshops (Morton Grove, Nov 2026) fit; offer ops/proposals/aarp-illinois-who-to-call.md (em-1208x).
- F639 (4 Dec 2026): Evanston Community Media Center / public access TV: watch. The center no longer operates; the City's Channel 6 needs in-person resident membership and bars commercial web addresses; no bulletin or PSA route (Joseph-only steps in the note).
- F635 (4 Dec 2026): Seniorly/CareScout independent living path: watch. Stage-based next steps spec; held by the 30-visitor conversion rule.
- F638 (4 Dec 2026): moves management for referrers: act. Five-referrer cultivation plan in the note.
- F640 link reclamation on local public senior pages: drop (2 dead links of ~170, neither replaceable by a guide). ops/strategy/F640-link-reclamation.md
- F641 Sunrise Senior Living family path: drop (repeats the preferred-day mechanism of F99/L03/L04/F622, Joseph's tour-form decision). ops/strategy/F641-sunrise-path.md
- F643 dental and eye-care offices: drop (no local practice publishes an outside-resource page; CDS resource page gone). ops/strategy/F643-dental-eye-offices.md
- F645 Evanston condo newsletters: drop (resident-only portals, no published route). ops/strategy/F645-condo-newsletters.md
- F642 Sugarman and F644 Caples: watch, source not legitimately readable (ops/strategy/F642-F644-unreadable-copy-teachers.md)
- F671 (4 Dec 2026): Mom's Meals' pages for case managers: act. Six hand-over moments mapped to the who-to-call sheet, and a 149-word email using four (ops/proposals/pj08-hand-over-moments.md); three-version rotation with F634 and F672; an "Is this sheet for you?" box on the page is proposed only.
- F672 (4 Dec 2026): Adam Grant, Give and Take (TED transcript, ch. 1, discussion guide): act. Advice-ask first email (ops/proposals/pj08-advice-ask-grant.md), one five-minute question; group of local helpers on watch until three offices reply.
- F675 Papa health plan and employer route (4 Dec 2026): watch. Plans give no local route; employer copy for staff channels is banked for a reply case (ops/research/evanston-employer-routes-2026-12-04.md); the employer class stays at one email per the Northwestern rule.
- F676 Hormozi, $100M Leads "Affiliates and Partners" (official feed transcript, 4 Dec 2026): act. Integration over a one-time share: desk copy of the who-to-call sheet with a line for the office's name, offered as the one follow-up (ops/proposals/pj08-desk-copy-sheet.md); waits on Joseph's one line and a review PR.
- F673 (4 Dec 2026): Lifeline partner pages: act. New referrer class (state Care Coordination Units, ops/research/care-coordination-units-2026-12-04.md); NSSC intake-team version of the held follow-up em-1130x added to ops/proposals/followup-north-shore-senior-center.md.
- F674 (4 Dec 2026): Steve Blank customer discovery: act. Three written hypotheses and one question about the office's current practice for new first contacts (ops/proposals/pj08-discovery-question.md).
| F677 | 2026-12-04 | close.com Follow-Up Formula ebook and follow-up posts | our one follow-up adds value but never makes a reply or a no effortless | three numbered choices close on em-1130y/z; replies in 14 days vs F592 arms; kill 31 Dec | act |
| F678 | 2026-12-04 | mathnasium.com path to the free assessment | posts name our first step five ways, none matching the button | P-LF-1215-AS names the button and the three steps; read 29 Dec | act |
| F679 | 2026-12-04 | askmethod.com (five pages) | asking first is already done by three PJ08 arms and two posts | none new; fb-wil-1208 vs fb-lf-1215/fb-evsk-1216 to 31 Dec | watch |
| F680 | 2026-12-04 | theadmiral.org visit path | our life plan guide asks nothing but has never been posted | banked post P-LIFEPLAN-PAPERS; kill at 0 visitors in 14 days | act |
| F681 | 2026-12-04 | North Shore fire and police senior program pages; PMC lift-assist papers | no department publishes lift-assist follow-up or TRIAD; only Evanston Fire fits the sheet | one 311 request or letter by Joseph (ONLY YOU) | act |
| F682 | 2026-12-04 | noahkagan.com (five posts) | eight ready first emails ask nothing; no draft turns a no into the next name | yes/no close and ask-a-no for one office; to 15 Jan 2027 | act |
- F683 (4 Dec 2026) Dan Kennedy, message-market-media: act; em-1204e now links the printable PDF directly. ops/strategy/F683-kennedy-message-market-media.md
- F686 (4 Dec 2026) Jill Konrath, SNAP: act; a true holiday-visit opening sentence added to five ready PJ08 emails (Priority test). ops/strategy/F686-konrath-busy-buyers.md
- F684 (4 Dec 2026) Cleveland Clinic article-to-appointment path: watch; out-of-state line for the Medicare guide worded and parked until the page's current test is judged. ops/strategy/F684-cleveland-clinic-article-path.md
- F687 (4 Dec 2026) suburban newspapers' community routes: act; one prepared item np-1209a (Daily Northwestern City desk); Daily Herald and The Record watch, Tribune suburban, Journal & Topics and JWC drop. ops/strategy/F687-suburban-newspapers.md
- F685 (4 Dec 2026) chronic-disease and 60+ class programs: act; Skokie Park District Active Adults offer prepared (em-1209a); hospital and other park programs dropped or watched (no general address). ops/strategy/F685-chronic-disease-programs.md
- F688 (4 Dec 2026) CAPS aging-in-place remodelers: act; Lifeway Mobility Chicagoland offer prepared (em-1209n); 9 other firms watch or drop. ops/strategy/F688-caps-remodelers.md
- F693 (4 Dec 2026) field: caregiver-focused therapists and counseling practices: act; one proposal for Turning Point Skokie's Community Resources page (em-1210t). Family Institute, Unify and Josselyn publish no aging or caregiver focus; the caregiver focus sits with excluded solo clinicians. ops/strategy/F693-caregiver-counseling-practices.md
- F692 (4 Dec 2026) teacher: Ross Simmonds, distribution: act; the who-to-call page has ~20 referrer emails but no family post, so a refreshed post text fb-1210v is banked as the alternative to P-EV-WTC. ops/strategy/F692-simmonds-distribution.md
- F690 (4 Dec 2026) company: The Mather (Evanston) visit path: watch; a contact-free 'ten questions before a life plan tour' printable is prepared and held until the life-plan guide draws a visitor or a Search Console query (ops/proposals/life-plan-questions-printable.md). ops/strategy/F690-mather-evanston-visit-path.md
- F689 (4 Dec 2026) teacher: Marcus Sheridan, Big 5 on buyer pages: act; task ACQ-596 (drawbacks section for independent-living-evanston, after #175); 55-and-older comparison page held until Search Console or public-question evidence. ops/strategy/F689-big-five-buyer-pages.md
- F691 (4 Dec 2026) field: professional organizers (NAPO): act; Parse Home (Evanston) proposal em-1210p offering the independent living guide and the who-to-call PDF (NAPO directory 403; three other firms lacked a general inbox or were out of area). ops/strategy/F691-napo-professional-organizers.md
- F694 (4 Dec 2026) teacher: Perry Marshall, 80/20 disqualify-first: act; PJ08 send order puts North Shore Village, Dwelling Spaces and Family Service of Glencoe ahead of state and chapter inboxes (ops/proposals/F694-80-20-send-order.md). ops/strategy/F694-marshall-80-20.md
- F695 Rachitsky, first 1,000 users: drop. All seven routes are already in use or closed by rule; the source confirms S18 and F694 (focus on Facebook town groups).
- F696 Caring Transitions (Evanston & Skokie, Northern Illinois): watch. Form and phone only, and the partner page asks for clients; both recorded in growth.json orgs as hold.
- F697 Deerfield (Patty Turner Center, West Deerfield Township, Village): act. em-1211d prepared for the Patty Turner Center Social Services desk via the Park District's general inbox; the Township is on hold.
- F698 Misner VCP: watch. PJ08 relationships are at visibility, and every email asks for the referral stage; the remedies are covered (F671, F672, F367) or blocked (one-follow-up rule; dues for networking groups).
- F699 NerdWallet (the not-ready reader): act. The cost calculator is linked only at the bottom of two pages; ACQ-600 (5 Dec) links it at the point of use in the home-care guide.
- F700 New Trier Extension: watch. Its catalog has a downsizing, estate and retirement shelf taught by outside professionals, but no proposal route could be read; recorded in growth.json orgs (retry by 1 Apr 2027).
- F701 Sunstein, sludge: watch. Only the abstracts could be read (the full texts answered 403); 19 of 29 ready emails already link the printable directly.
- F702 HomeLight (selling a parent's house): drop. The tool-at-the-point-of-use mechanism is already queued from F699 (ACQ-600); its other next steps are agent matching, which a guide cannot copy honestly.
- F703 Korean American senior services: drop. No North Shore-based organization was found; Hanul (Mount Prospect, Lincolnshire) is itself a provider and publishes no general email; recorded in growth.json orgs.
- F704 Duolingo reminders: drop. Fresh templates and eligibility rules are already how posts and follow-ups rotate (checked per group in growth.json).
- F705 Jay Abraham, host-beneficiary: watch. Paste-ready host material exists (F628, F676); the missing piece is proof from a first host. Reopens with the first confirmed share.
- F706 Reichheld, Net Promoter: drop. There are no customers to ask, and a survey would change what the site collects.
- F731 Whitespark Local Search Ranking Factors: watch. A dedicated page per service ranks first for local organic; memory care in Evanston is only a section. Rule written into PJ06 for its measurement.
- F732 Lincolnwood Public Library: drop. Its list holds local service providers only; forms, no email; no Lincolnwood demand.
- F733 Nonprofit Marketing Guide (Leroux Miller): drop. Its lessons (share where to get help, no fear copy, per-message metrics) are already applied.
- F734 Main-Dempster Mile: drop. Lists district businesses only; the guide is not one.
- F735 St. Athanasius Parish, Evanston: watch. Its site refuses automated reads; no own page read.
- F736 Eric Ries, Lean Startup: watch. Ready drafts are inventory, not progress; PJ08 reading rule added.
- F737 Bank trust and wealth departments (drop: no community route), F738 Delta Sigma Theta Evanston-North Shore Alumnae (watch: no own site or route), F739 McGovern Top Tasks (watch: needs a task vote; first screen already serves the cost task), F740 SUAA NEIU chapter (act: planner offer em-1210u), F741 Sierra, Badass (drop: offers already speak to the referrer's work), F742 YWCA Evanston/North Shore (drop: crisis resource list, service providers only). 4 Dec 2026, cse_014eaiSbcjSX3eRNbA8Dc6fv.
- F749-F754 (4 Dec 2026): hospice and home care offices as PJ08 referrers: 3 watch, 3 drop, 6 roster entries, no published route. ops/strategy/F749-hospice-homecare-referrers.md
- F755 ABCD associations (watch), F756 HUD housing counselors (watch), F757 Meadows leverage points (act: growth.json ready_stock_hold), F758 Kellogg Cancer Center binder (watch), F759 Shostack blueprint (watch, unreadable), F760 Endeavor memory program pilot (watch, strong fit). 4 Dec 2026.
- F767 (4 Dec 2026): academic detailing (NaRCAD); act: hospital call script opens with one question and one request.
- F768 (4 Dec 2026): Interfaith Action of Evanston; drop (duplicate of F351).
- F771 (4 Dec 2026): Morgan Housel, reasonable choices; act: post P-HOUSEL-1204 banked.
- F772 (4 Dec 2026): Housing Authority of Cook County senior buildings; drop (as R13, F153/F188).
- F769 (4 Dec 2026): Moz link building; watch: four roster entries (Northside Community Resources watch, three drops).
- F770 (4 Dec 2026): orthodontic first visit (AAO); watch: one-name wording for the Westminster paragraph needs the supervising session.
- F779 (4 Dec 2026): Oak Street Health first visit; watch: reply window and in-person talk are Joseph's.
- F780 (4 Dec 2026): Opendoor seller first step; act: ACQ-602 link from the house guide to independent living (after #168).
- F781 (4 Dec 2026): NaCCRA before signing; act: ACQ-603 actuarial-review question on the life plan guide (after #168, quotecheck first).
- F782 (4 Dec 2026): in-service education for case managers; act: team-meeting paragraph in for-professionals-by-situation.
- F783 (4 Dec 2026): Alignable; drop (account-gated, paid reach, no honest reciprocal referral).
- F784 (4 Dec 2026): Chet Holmes stadium pitch; act: em-1208x opening leads with the three-hotlines fact.
- F791 Penelope Burk, donor-centered stewardship (4 Dec 2026): act; Note 1b of the referrer thank-you pattern now reports the count before the ask.
- F792 Northwestern undergraduate visit path (4 Dec 2026): watch; mechanisms fit only the tour section (not ours) or a guide with no impressions.
- F793 AARP 2024 Home and Community Preferences (4 Dec 2026): act; P-HOUSEL-1204 now says staying is the norm and cost the usual reason to move.
- F794 Evanston tax preparers and enrolled agents (4 Dec 2026): drop; no resources page or newsletter found, Northwestern Financial Wellness links government sources only.
- F795 Baymard, unexplained personal-data requests (4 Dec 2026): drop; the tour form already explains and makes the phone optional.
- F796 BNI networking chapters (4 Dec 2026): watch; directories returned a site error, route is paid membership in person.
F797-customer-effort.md
F798-one-medical-path.md
F799-ries-positioning.md
F801-nut-graf.md
F802-home-health-agency-roster.md
F803-probus-clubs.md
F804-girard-law-of-250.md
F805-bridge-clubs.md
F806-fraternal-lodges.md
F807-solis-local-seo.md
F808-senior-rental-buildings.md
F821-northbrook-public-library.md
F822-burt-structural-holes.md
F823-katz-two-step-flow.md
F824-center-for-independent-futures.md
F825-lewin-channels-gatekeepers.md
F826-amazon-working-backwards.md
- F827 WebAIM Million (2026): watch, the rendered accessibility scan of the live site was refused by the session's permission check (4 Dec 2026).
- F828 Google link best practices: drop (clean), 0 empty and 0 generic internal anchors on main 209f38e (4 Dec 2026).
- F829 Luke Wroblewski, first phone screen: watch, not started because its rendered check is the same kind of run that was refused (4 Dec 2026).
- F836 relational organizing (act: P-WARM-PRO), F837 realtor geographic farming (watch), F838 Moore beachhead (watch, unreadable), F839 RoundTable letter (act: ops/proposals/letter-roundtable-holiday-visit.md), F840 Falk facilitators (watch), F841 Godin remarkable (watch). 4 Dec 2026, cse_014eaiScyHFHVd5CZ77YZgaU.
| F843 | five library sites (Glenview, Highland Park, Morton Grove, Deerfield, Park Ridge) | act: HP library social services added to the referrer roster (held by stock rule); Glenview drop (non-profit scope); three unread, watch |
| F844 | Peck Ritchey and Charous sites | drop: form-only intake routes, no general address; two roster records |
| F845 | Christ Church Winnetka care page; Kenilworth Union and Winnetka Congregational unread | act: one roster record held by the stock rule; two watch |
| F846 | Wilmette and Glenview congregations | watch: web search named none in either town; guessed sites unreachable from here |
| F848 | Village of Northbrook Senior Housing Resources directory | act: listings are housing sites and programs only; optional call removed from Joseph's list |
- F852 Ariely, social vs market norms (4 Dec 2026): drop. Referrer emails already offer one free sheet, ask nothing in return and carry no trade wording; the disclosure stays. ops/strategy/F852-ariely-social-norms.md
- F864 (4 Dec 2026): Sethi, customers' exact words -> watch; 'cover' title held for PJ01's ~9 Dec read.
- F900 HLAA Chicago North Shore chapter: drop (hearing-only resource lists; host already on roster).
- F901 National MS Society housing pages: watch (pages render by script, unreadable).
- F902 Stephen Ministry congregations: watch (new referrer class D-stephen-ministry; ready_stock_hold until 11 Dec).
- F903 Guy Kawasaki evangelism: watch (method pages behind bot checks).
- F904 Covey, Speed of Trust: drop (already applied).
- F905 Zola venue path: drop (applied or forbidden).
- F930 Thaler mental accounting (5 Dec 2026): the local page shows the fee alone; link the existing side-by-side of home-running costs. Watch until 26 Dec (28-day rule).
- F931 craigslist community section (5 Dec 2026): no older-parent or caregiving posts on the North Shore pages. Drop.
- F932 Gladwell connectors and mavens (5 Dec 2026): the author's own text unreadable here. Watch.
- F933 Costco member services (5 Dec 2026): only a national magazine route, no local one. Drop.
- F934 GOV.UK start page applied to the tour path (5 Dec 2026): every tour link lands on the form; intro meets the pattern where the rules allow. Nothing to apply.
- F935 Eventbrite senior events (5 Dec 2026): Senior Expo USA's Northbrook expo, 16 Mar 2027, new to our records; terms unpublished. Watch until the email hold lifts.
