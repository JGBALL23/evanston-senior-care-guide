# Disclosure and brand policy (owner's rule of 7 Dec 2026)

The owner's words, 7 Dec 2026, 22:00 UTC:

- "Going forward, I want Evanston Senior Care Guide to establish its own independent brand identity."
- "Our default disclosure should be that we are an independent educational resource and currently receive no referral fees or commissions."
- "Do not unnecessarily mention my employment at Westminster Place in general communications. Retain employment disclosures when materially relevant, including when promoting Westminster Place or directing families there, and when required by applicable laws or group rules."
- "Never imply that we officially represent Westminster Place or have its endorsement."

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

1. Any text that names Westminster Place in order to describe it, offer a tour there or point a reader to it, and any text that links a tour request. (The site's footer names Westminster Place only to say that the guide is not its website, which also gives "them" in the consent sentence its meaning. That standing sentence is not such a text: the footer carries no employment sentence.)
2. Any link whose next step is the Westminster Place tour request: the home page (its six-question check ends at Westminster Place's information and the optional tour form), /assisted-living-evanston/, the tour checklist printable, the licensed-list page (Westminster Place is one of the four on it). A link to any other guide or printable is a general communication: those pages say "where I work" at their own tour line, and nothing in the message points a reader toward Westminster Place.
3. On the site and the printables: at every Westminster Place tour link, button, form and tour line (these already say "where I work" or "where the author works", and they stay word for word), and on every page that names Westminster Place outside the footer. A page that does not name it outside the footer is a general page and carries no employment sentence; its footer links to "Who made this guide", the section of the home page that says who is behind the guide. `check-guides.js` holds every built guide to both halves.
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

- The tour form's fields, the consent wording and the privacy notice. The footer's consent sentence ("Nothing is passed to them unless you tick the ...") stays word for word.
- The note on Westminster Place on the licensed-list page, the disclosure on /assisted-living-evanston/, the passage in the inspection-records guide that tells readers to look Westminster Place up too, and every "where I work" at a tour link.
- The home page's "Who made this" section ("I work at Westminster Place in Evanston. This guide is my own project, and nobody pays for a result."), the sentences beside the assessment result and the tour form, and the comparison note that the cost figures are not Westminster Place's rates. They answer who is behind the guide at the place where a visitor is shown Westminster Place's information, so they stay word for word.
- No ranking or recommending of communities; the named-list rule.

## 5. The site and the printables (one review change)

| Place | Until 7 Dec | From the change |
| --- | --- | --- |
| Footer of every page, the sentences before the consent sentence (the home page joins the last two with "and") | Independently developed by an employee of Westminster Place. This is not an official Westminster Place website. I receive no referral fees from Westminster Place. | Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions. It is not a Westminster Place website and does not speak for Westminster Place. |
| Footer, consent sentence | Nothing is passed to them unless you tick the ... | unchanged, word for word |
| Author description in the page data (JSON-LD) | Independent developer of the Evanston Senior Care Guide. Employed at Westminster Place; ... | Creator of Evanston Senior Care Guide, an independent educational resource for families near Evanston, Illinois. |
| Footer of the printables | Independently developed by an employee of Westminster Place in Evanston; not a Westminster Place publication; no referral fees. | Evanston Senior Care Guide is an independent educational resource; it currently receives no referral fees or commissions. Not a Westminster Place publication. |
| Tour line on pages and printables | ... Westminster Place ..., where I work / where the author works ... | unchanged |
| Footer of every guide, the line with the contact address | Questions or a correction? Write to (address) | the same, followed by a link "Who made this guide" to the home page's section on who is behind the guide |
| Tour checklist printable | footer "Independently developed by an employee of Westminster Place in Evanston; ..." beside its tour line | unchanged until the file is rebuilt from a source (it has no generator); it is a tour printable, so the employment words belong on it either way |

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
