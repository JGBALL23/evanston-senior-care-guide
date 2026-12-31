# Disclosure and brand policy (owner's rule of 7 Dec 2026, corrected by him on 26 Dec 2026)

## 0. The owner's correction of 26 Dec 2026. Read this first: where it differs from what follows, it governs.

The owner's words, Sat 26 Dec 2026, 19:56 Chicago (27 Dec 01:56 UTC), all of them:

- "I want to correct something permanently. Stop unnecessarily publicizing where I work. I want Evanston Senior Care Guide to develop its own independent brand identity."
- "Audit every website page, assessment, email template, printable, Facebook post, outreach script and future content generator for references to my employment."
- "Remove unnecessary references to my employer and personal employment from general educational content and communications. Preserve appropriate conflict-of-interest disclosures wherever my employment materially affects recommendations, tour requests or commercial relationships. Flag those separately for my review."
- "Do not imply employer affiliation, endorsement or authorization. Do not claim neutrality where a material conflict exists."
- "Apply this direction to both sessions, permanent instructions, templates and automated checks so these references aren't automatically reintroduced in future work."
- "Implement all authorized changes and report exactly what was removed, what remains and why."

### What had gone wrong since 7 Dec

Section 2 below was carried out as "the employment sentence stands wherever a text or a page links the tour request". Nothing then stopped the work from adding tour links, and each new one brought the sentence with it. On 7 Dec 11 guides named his employer; on 26 Dec 26 did, because a tour line with "where I work" went onto every new who-to-call guide. Eight printables carried a tour line with "where the author works". Eight prepared posts said "I work at ..." because they led to the tour section, and the plan put those posts first. Every one of them passed the check. Together they did what he had asked not to be done.

### The rule now

1. **General content and general communications do not name his employer, do not say where he works, and do not lead to the employer's tour request.** That is every guide, every printable, every post, comment, email, form message, script and template, and every generator that makes one. No tour line. No link with `#tour`, `?tour=` or `#plan-visit`. No link to a page whose offer is the employer's tour (/assisted-living-evanston/, the independent living guide) or that lists the employer among the places to choose from (the licensed-list page).
2. **The employment sentence is not a repair.** A text or page that would need it under section 2 is changed so that it does not: the link goes to a general page or printable. Sections 2.1 to 2.3 and 2.5 are read in that light: they say where the sentence used to stand, not where a session may put one.
3. **The tour request lives where it is and nowhere new.** The home page (its tour section, the form, the card after the six questions), /assisted-living-evanston/ and the tour block of the independent living guide. A new place for it is his decision.
4. **Where the author's work bears on what a page shows, one short sentence says so, word for word the same everywhere and once on a page** (28 Dec 2026, private table, row recSNqshsxI8U5qo6): "Disclosure: the author of this guide works at Westminster Place. Full disclosure", the last two words a link to `/sourcing/#disclosure`, the one full disclosure. The places: the list of Evanston's places and its record pages; the licensed-list page; /assisted-living-evanston/; the independent living guide, beside its one tour line; the home page's About section; the card that opens with the tour row after a result, and the tour form when it stands alone; the privacy notice. No page has words of its own for it, no footer names a community, and no other page says it. `check-guides.js` holds the sentence, the list of pages and the full disclosure. This is the state of pull request #580; until it is live the older wordings stand on the live pages. Since 28 Dec 2026 (private table, row recTL1fhIuC3X7SoK; pull request #581) two more pages carry the sentence, each once, and every answer mailed from the first carries it once: the request for help (/help/) and the page of printed prices (/senior-living-prices/). Both list every place that one written rule puts on the list, in alphabetical order, with the same lines for each. A link to either in a post or a mail is a general link, like a link to the list of Evanston's places (test_disclosure_check.py, 3a): the text that carries it names no community and takes the default line alone. A session adds no place and changes no word; the tour form's fields, its consent sentence and the stored consent statement are not part of this.
5. **One kind of message still carries the sentence:** a reply to a person who asks who runs the guide, which community to choose, or about his employer. Plainly and at once, with the sentence of section 2 (`--material` in the check). Section 2.4 stands.
6. **A message to another senior living community waits.** Since 28 Dec 2026 (private table, row recSNqshsxI8U5qo6) none is ready, a request to check a public-record line included, until its exact words have been released; the item then names the row of the release (`released_row`). What such a request must be besides: one question that the public sources leave open, a link to the page its line stands on (that page carries the disclosure), nothing commercial, an address the place prints, never a sales form, never the author's own workplace or its sister places. Whether its words also say where the author works is settled with the release, not by a rule here. `ops/tools/stock_check.py` holds these limits (`community_problems`). Every other message to a community, and any arrangement with a provider, is his decision.
7. **Nothing suggests his employer runs, approves or authorizes the guide** (section 3 stands). **Nothing claims neutrality beside a material conflict:** "independent" means owned and written apart from any community and paid by none; on the pages in point 4 it never stands in for the disclosure.
8. **A group's tag.** Where a rule asks a member to tag a tie to what he links, the tie is to his own guide: `#affiliated`. `#employed` is not used. If a rule's own words would require naming the employer for a post, the post is not made in that group. Section 2.5 is read so.
9. **The checks hold it, and a session does not get round a failing check.** `ops/operator/disclosure_check.py` fails a prepared text that names the employer, carries the sentence, uses `#employed` or links the tour request; `ops/tools/stock_check.py` runs it over everything that is ready. On the site, `check-guides.js` lists the only pages that may name the employer or link the tour request, and `tools/test_printables_general.py` reads every printable. Adding a name to a list, or the sentence to a text, to make a check pass is the one thing not to do. Older files under ops/proposals (drafts of November and early December, a call script, talk proposals) still hold texts with the old line: they are records of their day, not templates. A text taken up from one is a new text and passes the check first; what he says or sends himself is his own to word.

10. **A verification request about a line on one of the pages in point 4** links that page, so it is not sent before the page itself has been cleared for it. On 27 Dec one such message (to a housing authority, about its line on the independent living guide) went on hold for this reason. The community check of point 6 waits for its own release. A request about a line on any other page goes as before.

11. **An ordinary message does not lead a reader to the disclosure either** (31 Dec 2026; private table, row rec76LKXQXW06PF8q). Outreach, a follow-up, a post, a form message or a reply has no link to /sourcing/ or to `#disclosure` and no phrase that announces "the guide's disclosure". The guide is presented as what it is, a business of its own. WHAT STAYS: the short sentence on the pages in point 4; the disclosure in every list sent to a family; the tour request; and point 5: a person who asks who runs the guide, whether it is tied to a community, or which community to choose is told plainly and at once (`--material`). A person who asks how the guides are made gets the methodology link (`--asked`). The tie is never denied, and it is not left out where it bears on a recommendation or a commercial relationship.

What was sent or posted before 27 Dec 01:56 UTC stays as it is: an email cannot be taken back. For posts already up or pending, the private table row recPJ1yI1dDCIwwXf (27 Dec 2026) replaces the sentence that stood here; a post is never withdrawn, deleted or resubmitted by a session. The default line (section 1) is unchanged.

### What changed on 27 Dec (the audit session)

| Place | Before | After |
| --- | --- | --- |
| 24 general guides | a tour line with "where I work"; a footer naming the employer | no tour line; the default line alone |
| Inspection-records guide | a passage saying who wrote it and where he works | "Check every community the same way" |
| Tour checklist and seven sheets | footers naming the employer; a tour line with a link | the default line; no tour line, no tour link |
| Prepared posts | 8 ready with the employment sentence | all 8 rewritten the same night (4 by the audit session, 4 by the worker): the default line, #affiliated where a group's rule asks for a tag, the checklist PDF instead of the tour section |
| The operator's recipes (send-pass.txt, form-pass.txt, facebook-operator.md, README.md) | the sentence "MUST stand" at a tour path; Facebook templates with the sentence and #employed | no sentence; a text that names the employer or links the tour request is not sent; #affiliated |
| disclosure_check.py | asked for the sentence wherever a text linked a tour path, the home page and the checklist included | fails a general text that names the employer or links the tour request; the home page and the checklist are general links |

Published pages that name the employer: 31 before, 6 after (the ones in point 4). Published printables: 8 of 14 before, none after. The site part is pull request #569.


The owner's words, 7 Dec 2026, 22:00 UTC:

- "Going forward, I want Evanston Senior Care Guide to establish its own independent brand identity."
- "Our default disclosure should be that we are an independent educational resource and currently receive no referral fees or commissions."
- "Do not unnecessarily mention my employment at Westminster Place in general communications. Retain employment disclosures when materially relevant, including when promoting Westminster Place or directing families there, and when required by applicable laws or group rules."
- "Never imply that we officially represent Westminster Place or have its endorsement."

The owner's adjustment the same day, 22:47 UTC, after the first site change:

- "Remove the sentence about not representing Westminster Place from the general footer on pages where Westminster Place is not mentioned or promoted and that do not direct families there."
- "Keep our default disclosure: 'Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.'"
- "Retain clear employment and non-endorsement disclosures wherever materially relevant, especially around Westminster Place recommendations and tour requests."
- "I want Evanston Senior Care Guide to build its own reputation and brand identity without unnecessarily associating Westminster Place with our marketing activities."

In one sentence: a general text or page does not name Westminster Place at all; a text or page that names it, recommends it or leads to a tour request says both things plainly, the employment and that the guide is not Westminster Place's.

This replaces the line that stood under every email, form message and post until then ("Disclosure: I work at Westminster Place in Evanston. The guide is my own independent project, it includes an optional way to request a tour there, and I receive no referral fees."). What was sent or posted before 7 Dec 22:00 UTC stays as it is.

## 1. The default line

Under every email, contact-form message, reply, post, comment and printable:

> Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.

On Facebook, where he posts from his own profile about his own project, the line also says whose project it is:

> I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

Emails are signed with his name and, on the next line, Evanston Senior Care Guide. The opt-out line stays last.

"Currently" is part of the sentence. If the guide ever receives a referral fee, a commission or anything else of value from a community or a provider, this line is wrong from that day and every use of it changes first.

## 2. Where the employment sentence stays

The employment sentence is kept, next to the default line, wherever it bears on how a reader weighs what they are being told:

1. Any text that names Westminster Place in order to describe it, offer a tour there or point a reader to it, and any text that links a tour request. (A general text or page does not name Westminster Place at all, not even to say that the guide is not its website: those words belong with the employment sentence and never stand alone.)
2. Any link whose next step is the Westminster Place tour request: the home page (its six-question check ends at Westminster Place's information and the optional tour form), /assisted-living-evanston/, the tour checklist printable, the licensed-list page (Westminster Place is one of the four on it). A link to any other guide or printable is a general communication: those pages say "where I work" at their own tour line, and nothing in the message points a reader toward Westminster Place.
3. On the site and the printables: at every Westminster Place tour link, button, form and tour line (these already say "where I work" or "where the author works", and they stay word for word), and on every page that names Westminster Place outside the footer. Such a page (13 on 7 Dec 2026: the home page, /assisted-living-evanston/ and 11 guides) states the employment where it names Westminster Place and keeps the full footer: the default line, "It is not a Westminster Place website and does not speak for Westminster Place.", and the opt-in line. Every other page is a general page (71 on 7 Dec: 69 guides, the guide index, the sourcing page; 73 from 8 Dec 2026, with the palliative care guide and the Illinois who-to-call guide): Westminster Place is not mentioned anywhere on it, its footer is the default line alone, and the footer links to "Who made this guide", the section of the home page that says who is behind the guide. `check-guides.js` and `test.js` hold every built page to this.
4. In a conversation where someone asks which community to choose, asks about Westminster Place, or asks who is behind the guide. Asked directly, it is said plainly and at once.
5. Where a group's rules require a member to state a business tie (read the group's rules again before every post and use the wording and the tag the rule prescribes, for example #employed; a tag a rule requires is never dropped to make a post look more independent).
6. Where a law or a platform rule requires it. The Federal Trade Commission's Endorsement Guides (16 CFR 255.5) call for a clear and conspicuous disclosure when someone who promotes a product or service has a connection to the seller, such as employment, that the audience would not expect and that could affect how much weight they give the promotion.

The sentence, when it is used:

> I work at Westminster Place in Evanston. The guide is my own independent project; it is not a Westminster Place website and does not speak for Westminster Place.

with ", and it includes an optional way to request a tour there" added where a tour link is given.

## 3. Never

- Wording, layout, naming or imagery that suggests Westminster Place runs, sponsors, approves or endorses the guide, or that the guide speaks for it.
- Westminster Place's prices, promises on its behalf, or its name in the guide's own branding.
- "Independent" used to hide the tie where rule 2 applies. Independent means: owned and written apart from any community, paid by none.

## 4. What does not change

- The tour form's fields, the form's consent sentence, the stored consent statement and its version, and the privacy notice.
- The footer's opt-in line ("Nothing is passed to them unless you tick the permission box on the tour form.") word for word on every page that keeps the full footer. On general pages it left together with the sentence it refers to ("them" is Westminster Place); those pages have no tour form and link none.
- The note on Westminster Place on the licensed-list page, the disclosure on /assisted-living-evanston/, the passage in the inspection-records guide that tells readers to look Westminster Place up too, and every "where I work" at a tour link.
- The home page's "Who made this" section ("I work at Westminster Place in Evanston. This guide is my own project, and nobody pays for a result."), the sentences beside the assessment result and the tour form, and the comparison note that the cost figures are not Westminster Place's rates. They answer who is behind the guide at the place where a visitor is shown Westminster Place's information, so they stay word for word.
- No ranking or recommending of communities; the named-list rule.

## 5. The site and the printables (one review change)

| Place | Until 7 Dec | From the change |
| --- | --- | --- |
| Footer of a page that names Westminster Place outside the footer or links the tour request (13 pages) | Independently developed by an employee of Westminster Place. This is not an official Westminster Place website. I receive no referral fees from Westminster Place. Nothing is passed to them unless you tick the permission box on the tour form. | Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions. It is not a Westminster Place website and does not speak for Westminster Place. Nothing is passed to them unless you tick the permission box on the tour form. |
| Footer of a general page (71 pages on 7 Dec, 73 from 8 Dec) | the same four sentences | Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions. |
| Author description in the page data (JSON-LD) | Independent developer of the Evanston Senior Care Guide. Employed at Westminster Place; ... | Creator of Evanston Senior Care Guide, an independent educational resource for families near Evanston, Illinois. |
| Footer of the printables | Independently developed by an employee of Westminster Place in Evanston; not a Westminster Place publication; no referral fees. | Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Not a Westminster Place publication. |
| Tour line on pages and printables | ... Westminster Place ..., where I work / where the author works ... | unchanged |
| Footer of every guide, the line with the contact address | Questions or a correction? Write to (address) | the same, followed by a link "Who made this guide" to the home page's section on who is behind the guide |
| Tour checklist printable | footer "Independently developed by an employee of Westminster Place in Evanston; ..." beside its tour line | unchanged until the file is rebuilt from a source (it has no generator); it is a tour printable, so the employment words belong on it either way |

8 Dec 2026, the tour checklist on a general page. The hospital discharge guide (a general page) now offers the tour checklist printable. The page itself still names nothing and keeps the general footer; the printable carries the employment words beside its own tour line, so the disclosure sits where Westminster Place is named. In a message (email, form, post) the rule is stricter and unchanged: a link to the tour checklist takes the employment sentence in the message itself.

## 6. The check

`ops/operator/disclosure_check.py` applies sections 1 and 2 to one prepared text: the default line once and unaltered, the old line gone, the employment sentence present exactly where the text names Westminster Place or links a tour path and absent everywhere else, no wording that suggests Westminster Place stands behind the guide, the signature and the opt-out line in place.

- `python3 ops/operator/disclosure_check.py check --kind email|form|fb FILE`
- `python3 ops/operator/disclosure_check.py fix --kind email|form|fb FILE` prints the text with only the closing line changed.
- `python3 ops/operator/disclosure_check.py items ITEMS.json` checks a day's set.
- `python3 ops/operator/test_disclosure_check.py` is its own test.

It cannot judge a conversation (rule 2, point 4) or a group's rules (point 5): those are read by whoever sends.

## 7. Who applies it

- The supervising session: every email, form message, reply, post and comment it sends from 7 Dec 22:00 UTC on; it rewrites the line in a prepared text before sending if the worker has not yet done so, and reviews the site change by the merge rule, checking that every place in rule 2 still carries the employment sentence.
- The worker: every new text; the rewrite of every unsent text; the site and printables change as one review pull request with a before-and-after table and the changed checks named.

## 8. How the guides are made (owner's instruction of 9 Dec 2026)

The owner's instruction, 10 Dec 2026, 00:02 UTC, in his words where they set a rule:

- "Keep the author, review date, official sources, and citations visible on every guide."
- "Consolidate the AI usage disclosure into our editorial methodology page and make it easily accessible."
- "Maintain transparency about how the content is researched, drafted, and verified. Do not imply human verification where verification was automated."
- "Keep our existing independent resource and referral fee disclosures unchanged."
- "Preserve all accuracy checks, sourcing requirements, and verification safeguards."

What follows from it, on the site since main ec06420a (pull request 250):

1. The byline of every guide names the author, the guide's own review date and where its sources are, and links the methodology page. It says nothing about tools and makes no claim about who or what checked the guide.
2. The methodology page (/sourcing/, "How these guides are researched, written and checked") is the one place that says how the guides are made: who is responsible, that they are researched and drafted with AI tools, and that the checks are automated, carried out by software and AI tools and not by a person reading each line. Every guide links it from its byline, its Sources block and its footer.
3. Nowhere else: no guide, printable, page title, email, form message, post or comment says anything about AI, automation or tools. Asked directly how the guides are made, the answer is the plain one, at once, with the link to that page.
4. Never, anywhere: a statement that a person checked, reviewed, verified, fact-checked or approved a guide, a line or a figure. What may be said is what the page says: every guide lists its sources and the date they were read, and quotations are matched against the source page.
5. Sections 1 to 7 are unchanged. The default line, the employment sentence where it applies and both footers stand as they were.

`check-guides.js` holds points 1 to 3 for the site (the block added on 9 Dec). For emails, form messages and posts, whoever sends reads the text for points 3 and 4 before sending.

## 9. The credibility line and public recognition (owner's instruction of 9 Dec 2026)

The owner's instruction, 10 Dec 2026, 01:17 UTC, in his words where they set a rule:

- Website: add "a subtle, professional 'Community Recognition' section to the homepage stating: 'Our resources have been adapted and publicly cited by the Office of Illinois State Representative Kevin Olickal.'", with "a direct link to the source", designed "without distracting from the assessment or primary calls to action".
- Emails: "Add the following credibility line beneath my signature in relevant initial outreach emails: 'Publicly cited by the Office of Illinois State Representative Kevin Olickal.'" and "Link this statement directly to the representative's resource page."
- "Include it strategically in: Senior living facility outreach; Potential business partnerships; Healthcare organization outreach; Relevant community organization outreach; Resource distribution opportunities."
- "Do not include it in routine thank-you replies, resource verification requests, family correspondence, or unrelated communications. Use discretion when contacting other elected officials to maintain political neutrality."
- "Do not resend previously sent emails."
- "Never imply government endorsement, approval, sponsorship, or affiliation."
- "Maintain all existing disclosures and opt-out language."
- "Verify that the public attribution remains live before implementation and periodically thereafter." "Remove or update the credibility statement if the attribution is removed."
- "Incorporate future verified public recognition and directory listings when appropriate, but only after confirming they are publicly accessible."

### The fact behind it

The office's page "Seniors & Older Adults" (https://staterepkevinolickal.com/seniors-older-adults/) carries the sentence "Additional contacts adapted from the Evanston Senior Care Guide, an independently developed resource.", with the guide's name linked to the guides. First seen on 7 Dec 2026, read again on 10 Dec 2026 at 01:21 UTC before anything was changed. The site is the office's own, not a campaign's. Every reading is recorded in `ops/state.json`, `outreach.proofs`.

Everything below says a citation and nothing more, because a citation is all the page shows.

### 1. The words

On the site, in one block at the end of the home page's About section and nowhere else:

> Our resources have been adapted and publicly cited by the Office of Illinois State Representative Kevin Olickal.

with one link to the office's page and the line "This is a citation, not an endorsement or an affiliation; the guide is independent."

In an email, directly under the signature and before the P.S.:

> Joseph Gonzales
> Evanston Senior Care Guide
> Publicly cited by the Office of Illinois State Representative Kevin Olickal.
> https://staterepkevinolickal.com/seniors-older-adults/

A prepared text always has these two lines in this form. Whoever sends may make the sentence itself the link and leave the address line out, where the mail window lets that be checked before sending; the words do not change.

### 2. Where the line goes

Only into a FIRST contact, and only to:

1. a senior living community;
2. a business that serves older adults (home care, home health, hospice, care management, elder law, financial and tax, senior moves, funeral homes);
3. a healthcare organization;
4. a community organization (a congregation or its care ministry, a nonprofit, a club, a neighborhood group, local news or a newsletter);
5. a place that hands resources to the public (a library, a senior center).

### 3. Where it does not go

- A reply of any kind: a thank-you, an answer, a correction.
- A verification request ("is our line about you right?").
- A follow-up or a corrected re-send.
- Anything to a family, and anything about a tour.
- Any text that names Westminster Place or links a tour path. A public office's name never stands beside a tour request.
- An elected official, an elected official's office or staff, a candidate, a party, a legislative body, and the general office of a city, village, township or county. Naming one office-holder to another is left out so that the guide takes no side. In doubt, leave it out.
- Contact-form messages, posts, comments and printables.

### 4. Never

- "Endorsed", "approved", "recommended", "sponsored", "partner", "official", "works with", "on behalf of", or any other wording that makes a citation more than a citation.
- The office's name anywhere but in the line: not in a subject, not in the body, not in a post.
- A previously sent email sent again because of the line.

### 5. Reading the page again, and removal

The supervising session reads the office's page in a browser (the site answers automated requests with 429) every day in its daily check and before the first send of a day that carries the line, and records the reading in `outreach.proofs`.

If the sentence, the link or the page is gone, on that same day:

1. the home page block is deleted (one deletion; `test.js` passes without a change and then holds that the office is named nowhere on the site);
2. `remove_credibility` runs over every unsent text and the items are set to `"credibility": false`;
3. the line leaves `CREDIBILITY_LINES` in `disclosure_check.py` and `similarity_guard.py`;
4. the owner is told once.

If the office's wording changes, the site's sentence is changed to say only what the page then shows, and the owner is told. Nothing already sent is corrected or resent.

### 6. Future recognition and listings

A new public citation, credit or directory listing is used only after the supervising session has opened it on the public web without a login and recorded it in `outreach.proofs` (page address, exact words, time of reading). It is described in words its own page supports: a listing is "Listed in ...", never a recommendation. At most one line stands under a signature.

### 7. The tools

- `disclosure_check.py`: `check(text, kind, cred)`, `add_credibility`, `remove_credibility`; in `items` mode an item says `"credibility": true` or `false`.
- `similarity_guard.py` takes the line and its link out before two emails are compared, so that the standard line does not make two emails look more alike than their own words are. Nothing else about the guard changed.
- `python3 ops/operator/test_disclosure_check.py` covers both.

### 8. Measurement

From 10 Dec 2026 every eligible first contact carries the line, variant D included (D still carries no link of the guide's own). Reply rates before and after that day are not compared version by version without this note.

## 10. Conversations with organisations that reply (owner's instruction of 10 Dec 2026)

The owner's words, 10 Dec 2026, 20:31 UTC:

- "For [the home-care agency that replied on 10 Dec] and any future organizations interested in learning more about us, I'd prefer to keep communication through email for now."
- "Please build genuine professional relationships, explain what Evanston Senior Care Guide does, understand their needs, and explore mutually beneficial opportunities."
- "Keep the conversations natural, personalized, warm, and professional. Be transparent about our current stage of development, and don't overpromise anything."
- "You have my permission to continue these email conversations independently, but don't commit me to phone calls, meetings, financial arrangements, or partnerships without my approval."
- "If a particularly valuable business opportunity comes up, notify me and explain why it's worth pursuing."

How the operator applies it:

- Email only. A request for a call or a meeting is answered warmly in the email itself: email is the best way to reach the guide for now. No phone number is given or used, and none is written into this repository.
- Each answer is written for that person: what the guide is (free, educational, sourced, for families in Evanston, the North Shore and north Chicago), its stage said plainly (new, small, independent, run by the owner), and one or two questions about the families they serve and what those families ask.
- Nothing is promised: no listing, ranking, recommendation, referral, page, date, call, meeting, payment or partnership. "I'd like to hear it" is fine; "we will" is not, unless the thing is already done or already decided by the owner.
- The default line under every answer; no credibility line and no P.S. in replies (section 9 and section 1).
- An opportunity that needs the owner (a call, a meeting, money in either direction, a partnership, a co-branded or paid arrangement, anything that names Westminster Place) goes to him in one message with what it is and why it is worth pursuing, and the email says only that the operator will come back to them.
- Names of the people who write and their direct contact details stay out of this repository.
