# F610 Glencoe: who meets a family at a care decision

**Source** (read 4 Dec 2026, curl): familyserviceofglencoe.org /services/senior-services, /services/dementia, /services/information-and-referrals, /resources, /contact. villageofglencoe.org answered 403 (a browser check page) to curl and to a web fetch; glencoepubliclibrary.org did not connect from this session. One web search for Glencoe senior services (results pages only, not used as sources).

**The idea.** In Glencoe the village does not run its own senior office that this session could read; Family Service of Glencoe (FSG) does the work: a Senior Housing Program with case management and family consultations for North Shore seniors, including "transitioning to alternative housing if/when needed"; free memory screening and a dementia caregiver support group; and an Information and Referrals service reached by phone or its general address. It publishes no list of outside websites.

**Us today.** FSG got one email on 18 Nov from the other identity with a broken link (ops/research/outreach-email-audit-2026-12-01.md, row em-fsg-1118). A corrected re-send offering the Medicare GUIDE explainer was written to ops/proposals/followup-family-service-of-glencoe.md on 30 Nov and rewritten on 1 Dec, but it was never added to ops/growth.json ready (grep 4 Dec: no em-1130y anywhere in growth.json, state.json or cloud.json). The operator works only from that list, so the proposal never reached a sender.

**The gap.** Not a missing referrer: a prepared one that fell between two files. FSG is the Glencoe office that meets families at a move decision, and the only thing standing between it and a correct email was a missing list entry.

**One test.** The re-send goes out through the operator (tag em-1130y). Metric: a reply, or a genuine visitor with ref=em-1130y. Kill: no reply and no tagged visitor by 31 Dec 2026 (PJ08's kill date).

**Applied this session.** growth.json ready gains the item (status ready, not before 4 Dec 15:00Z, compose in Gmail's own window); ops/research/resource-lists-2026-12-03.md gains FSG's row (no list; referrer).

**Needs Joseph.** Nothing.

**Not applied, and why.** The Village of Glencoe's own senior and Dementia Friendly Glencoe pages could not be read here (403); the library did not connect. Reopens when either answers.

Verdict: act.

**Addendum, same session: the same gap elsewhere.** A check of every file in ops/proposals/ against growth.json and state.json (4 Dec 2026) found three more corrected re-sends of the defective 18 Nov emails that never entered the list: North Shore Village (em-1130z, added ready), City of Highland Park Senior Services (em-1130u) and City of Lake Forest Dickinson Hall (em-1130v), both added on hold because F601 counts the municipal class at about eight sends with no reply; whether defective sends count toward that limit is for the supervising session (FOR THE OPERATOR). The other unlisted files are not emails for the operator (page proposals, call scripts, forms or talks for Joseph, the tour-reply templates, a contact-form route). St. Philip Lutheran (em-1129e) and Chicago Jewish Funerals (em-1203j, form-only route) were left as they are: their files name routes that are not the operator's email.
