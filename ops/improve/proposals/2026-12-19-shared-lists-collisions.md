# Shared hand-edited places that make guide and source pull requests collide (ACQ-1390, part 1 of 2)

Written 19 Dec 2026 by the ESCG worker (session cse_014eaiSeSEkD5wJ7H6rYioQw). Status: findings and a recommendation. The build change itself waits for package #424 to merge (the task's ORDER); nothing on main or drafts was changed.

## Evidence read this session

The changed files of #394, #395, #400, #405, #406, #414, #417, #420, #421 and #422 (GitHub API, file lists and the hunks that delete a line), and main at 25d2e8b: build-guides.py (SRC at line 174, srcs() at 1578, GUIDES at 1764, RELATED at 25360, CARDS at 26502, the methodology text near 27330) and check-guides.js (PRIMARY_HOSTS at 52, OWN_SERVICE_SOURCES at 141, the footnote-exception list near 580, the NAMED map near 2271).

## The places, and per place: (a) derive it, or (b) keep it by hand

| # | Place | PRs that met there | Choice | Reason |
|---|---|---|---|---|
| 1 | Methodology sentence that names the publishers (build-guides.py, "Where the facts come from") | #400, #405, #406, #417, #420, #421, #422 | (a) | The sentence is a list of names. Give each host one entry (name, position in the sentence) and let the build join them; the output can stay byte for byte. The test's NAMED map then reads the same entries, and the check "every host in PRIMARY_HOSTS is named on the page" stays. |
| 2 | check-guides.js NAMED map (host to publisher name) | same as 1 | (a), together with 1 | One source of truth for the name: today the same name is typed twice, in two files, and a PR must edit both. |
| 3 | check-guides.js PRIMARY_HOSTS | #400, #405, #417, #420 | (b) | This is the source gate. Adding a host is a decision the owner sees as a test change ("Tests changed"); moving it into data would make that decision less visible. It stays by hand. To cut collisions: one host per line, sorted, so two PRs adding different hosts touch different lines unless their hosts are neighbours. |
| 4 | SRC entries added at the same anchor (build-guides.py around line 600-940) | #394, #395, #400, #405, #414, #417, #420 | (a), cheap form | Pure additions at the same spot collide only because every PR appends at the same place. Insert each new SRC key in sorted position (a build check enforces the order), so additions land apart. No page changes: SRC is a dict read by key. |
| 5 | srcs(...) list of one guide | #395, #405, #414 | (b) | It is that guide's own content; two PRs that both change one guide's sources are a real overlap that needs a reader. Format one key per line so an addition does not rewrite the last line (removes the "-...\"),\" + \"...\", \"new\")" pattern seen in #395 and #414). |
| 6 | RELATED lists of neighbouring guides | #417, #420, #421, #422 | (b) | A new local guide replaces one item in a neighbour's three-item list: an editorial choice of which link it displaces. Deriving it (a "linked_from" field on the new guide) would either change link order on live pages or need a rule for which item to drop; both change pages. Keep by hand; check_related() already guards reachability. |
| 7 | check-guides.js exact list "only the guides listed here carry a footnote exception" | #394, #400, #414 | (a) | A flag on the guide's own dict ("footnote_exception": "<what and date>"); the build writes the flagged slugs to a file outside _dist (for example data/footnote-exceptions.json), and the test compares the pages carrying the phrase with that file. The guard stays exact (page and flag must agree both ways) and each PR touches only its own guide. |
| 8 | Generated files: _dist/guides/index.html, sitemap.xml, _dist/sitemap.xml, _dist/sourcing/index.html | #405, #417, #420, #421, #422 | (b) in the repository, (a) at merge | They are build output: any two PRs that add a guide both rewrite them. A conflict there is never a content conflict and is resolved by running the build after the source merge. This is a procedure point (see below), not a build change. |

## Recommendation

1. Build change, one review PR cut from main after #424 merges: places 1, 2 and 7 derived; places 3, 4 and 5 reformatted (sorted insertion, one item per line) with a build check that keeps the order; places 6 and 8 by hand. Proof required by the task: python3 build-guides.py writes every _dist file byte for byte as before; every suite passes; each changed test named under Tests changed.
2. Procedure point for the supervising session (who merges): place 8 can never be removed by the build alone. When the day's package is cut, merge the source files and then run the build, instead of treating a conflict in _dist or sitemap.xml as a collision. The RE-CUT IN A ROW rule of 19 Dec already does this for stuck PRs; applying it at the first cut would have kept most of the 15 PRs left out of #424 in that package. This is a recommendation, not a rule.

## Rehearsal still to do (part 2)

After #424 merges: in a scratch clone, cut two new-guide branches from the same main with the change applied, each adding one SRC host, one guide and one footnote exception; merge them one after the other; record whether any source file conflicts.
