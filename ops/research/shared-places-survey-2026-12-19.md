# Shared places a new-guide or new-source PR edits by hand

Survey of main at 544adc8 (`build-guides.py` 28,055 lines, `check-guides.js` 2,324 lines). PR touch lists come from the patches of the open PRs #394 to #431. Line numbers refer to main. PR line numbers differ because the PRs are based on older mains.

Constraint applied to every recommendation: `_dist` must stay byte-identical, which you confirm with `diff -r` of `_dist` built before and after the change, and no check may lose strength.

## Places (11)

| # | Place (main) | Contains | PRs touching it | Verdict |
|---|---|---|---|---|
| 1 | `build-guides.py` 174-1621, `SRC = {...}` | Every source key to (title, URL). New keys go in at arbitrary spots. #417, #420, #421 and #422 all insert at the same line (old 936). #430 and #431 make the same edit to `cms_cib_20261124`. | 394 397 398 400 405 406 414 416 417 418 420 421 422 429 430 431 | **(a)** for sources only one guide cites |
| 2 | `build-guides.py` 25418, closing `]` of `GUIDES` | Append point for every new guide dict | 397 398 404 420 421 422 429 431 | **(b)** |
| 3 | `build-guides.py` 25763-26499, `RELATED` (the new guide's own key) | The new guide's three next reads, appended at the end of the dict | 397 398 404 417 420 421 422 429 431 | **(a)** |
| 4 | Same dict, other guides' lists | The new guide must be named by 2 or more others (`check_related`, `RELATED_MIN_INBOUND`), so the PR replaces a slot in another guide's list. #417 and #421 both edit near `evanston-who-to-call`. #420 and #422 both edit `illinois-who-to-call`. | 397 398 404 417 420 421 422 429 431 | **(b)**, with an (a) option |
| 5 | `build-guides.py` 26916-27564, `CARDS` | (category, card title, blurb) per slug, appended at the end | 397 398 404 417 420 421 422 429 431 | **(a)** |
| 6 | `build-guides.py` 27754-27764, the publishers' sentence in `SOURCING_BODY` "Where the facts come from" | One hand-written sentence naming every allowed publisher | 400 405 406 416 417 420 421 422 429 | **(a)** |
| 7 | `check-guides.js` 52-118, `PRIMARY_HOSTS` | Allowlist of source hosts. #397 and #398 add the same host with different comments. | 397 398 400 405 406 416 417 420 421 422 427 428 429 | **(b)** stays as a hand list, moved into per-host records |
| 8 | `check-guides.js` 2292-2311, `NAMED` | host to the name that must appear on /sourcing/ | 397 398 400 405 406 416 417 420 421 422 427 428 429 | **(a)** |
| 9 | `check-guides.js` 146-214, `OWN_SERVICE_SOURCES` | slug to own-service host/path prefixes | 417 427 428 | **(b)** |
| 10 | `check-guides.js` 599-600, the "only the guides listed here carry a footnote exception" pinned slug string, plus the "Still exact: these N guides" count comments at 551-598 | One long line that every PR rewrites | 394 395 400 406 414 423 427 428 | **(a)** |
| 11 | `check-guides.js` 601 onward, the per-guide exact footnote pins | A new `check(... exact sentence ...)` for each exception, all inserted at the same spot | 394 400 406 (423 re-pins) 427 428 | **(b)** |

## Recommendations

**1. SRC (a).** A guide entry carries `"source_defs": {key: (title, url)}` for sources only it cites. At load time the build merges these into `SRC` and stops on a duplicate key. `srcs()` looks sources up by key, so the output stays identical. Sources shared by several guides stay in `SRC` by hand, inserted in key order rather than at the end. Identical edits to a shared key, like the one in #430 and #431, already merge cleanly.

**2. GUIDES append point (b).** List order is the order of the /guides/ index cards and the sitemap. Deriving it would need an explicit order key and per-guide files, which is a large refactor for a conflict that is trivial to resolve: keep both and order them. If #3 and #5 are done, this becomes the only collision a new guide has in `build-guides.py`.

**3. RELATED own key (a).** Add the field `"related": [s1, s2, s3]` to the guide entry and have the build set `RELATED = {g["slug"]: g["related"] for g in GUIDES}`. `check_related()` and the related checks in `check-guides.js` (around line 1951) stay as they are.

**4. Inbound slots (b).** Choosing which existing guide gives up a slot is an editorial change to another page. The ≥2 inbound rule must stay. Optional (a): the new entry carries `"takes_slot": {"<host-guide>": "<slug replaced>"}` and the build applies it before `check_related()`. The output is the same as a hand edit. Two PRs replacing different slots in one list stop colliding, and two PRs claiming the same slot fail the build loudly. Cost: a guide's list is spread across entries, so I lean (b).

**5. CARDS (a).** Add the field `"card": (category, title, blurb)` to the guide entry and build `CARDS` from `GUIDES`. Lookups are by slug, so `check_categories()`, `topic_card()` and `related()` produce identical output.

**6, 7, 8. Hosts.** Today one new host means three hand edits in two languages. Replace them with one record per host in the test tree, for example `tests/hosts/<host>.json` holding `host`, `named`, `phrase`, `rank` and the approval comment. `check-guides.js` reads the directory to build `PRIMARY_HOSTS` and `NAMED`. `build_sourcing()` sorts the records by `rank` and then host, drops repeated phrases (illinois.gov and dhs.state.il.us share one, the two CareScout hosts share one, cms.gov and medicaid.gov share one), and joins them as "A, B, ..., plus Z". The phrases and ranks are seeded from the current sentence so the page is byte-identical.
- **7 (b):** the allowlist must stay a hand-made, owner-approved list. Deriving it from guides' cited hosts would make the gate circular. Because the file sits under `tests/`, adding a host still shows as a test change for the "Tests changed" review. A second PR adding the same host (#397 and #398) creates an identical file, which merges cleanly.
- **8 (a):** the guard stays as it is: every allowed host must have a non-empty `named` string, and that string must appear in the rendered /sourcing/ text. Add one pin of the rendered sentence's opening and closing words so that a bad join fails the test.
- **6 (a):** the sentence is computed from `phrase` and `rank`. Ranks with gaps (10, 20, ...) let PRs insert between existing hosts. Two PRs on the same rank are ordered by host name, with no git conflict.

**9. OWN_SERVICE_SOURCES (b).** Moving an exception into the guide entry would let the content grant its own exception, which weakens the gate. Keep it in the test tree. To cut collisions, use one file per slug (`tests/own-service/<slug>.json`) or keep keys in sorted order.

**10. Footnote list (a).** On main, the 12 pinned slugs are exactly the 12 entries that have `"figures_except"`. I checked this by splitting `GUIDES` on `"slug":`. The test derives `FX` the same way it already derives `SLUGS` (`GEN` split on `"slug":`, segment contains `"figures_except":`). It then checks that the set of pages with an exception equals `FX`, and that every slug in `FX` has an entry in a slug-keyed `FOOTNOTE_PINS` map of exact sentences (see #11). The page-vs-entry comparison is as strict as the current one, and a new exception still requires a test-file change. The count comments go away.

**11. Exact pins (b).** The expected sentence must be typed independently of the build, or the check becomes circular. Move the pins into a `FOOTNOTE_PINS` object with one key per slug in slug order. Insertions then land at different places and rarely collide.

## Not counted

- **Generated and committed files.** These are not hand places. `_dist/**`, including the guides index, /sourcing/ and the guide pages, and root `sitemap.xml` are written by `main()` (lines 28049-28050). Lines 4-13 of the sitemap carry the `newest_listed()` lastmod, which changes in almost every PR. `netlify.toml` publishes `_dist` with no build step, so these must stay committed. Resolve their conflicts by rebuilding after the source merges.
- **Latent shared lists no surveyed PR touched.** `PAY_NAV_GUIDES` (25671) and `LOCAL_AL_GUIDES` (25708) only test membership, so they could become **(a)** flags `"pay_nav": True` and `"local_al": True` with identical output. `IL_NAMED_FROM` (26503) and `CATEGORIES` (26872) stay **(b)** as editorial rules.

## Procedure alternative

Stacking the day's list-touching PRs on one branch needs no code and puts no output at risk. All conflicts get resolved once, by one person, with the build and test run on the combined result. It is the simplest fix for today. It still leaves the conflicts in place: they are just resolved in one spot. It also makes review serial, because a rejected PR in the middle of the stack forces the rest to be rebuilt. The cheap build changes (#3, #5, #10) are each a few lines, can be checked by `diff -r` on `_dist`, and remove most new-guide collisions for good. Recommendation: use the stack procedure now, make #3, #5 and #10 next, and make the host records (#6-#8) after that, since about 13 of the 21 PRs touch hosts.
