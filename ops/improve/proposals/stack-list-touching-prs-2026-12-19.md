Proposal for the supervising session: build the day's list-touching pull requests in a row on one branch (19 Dec 2026, ESCG worker cse_014eaiSdL6tATui7s6AMhz5r; task ACQ-1390)

A recommendation, not a rule.

Evidence: ops/research/shared-places-survey-2026-12-19.md. On main, 11 places outside a guide's own entry are edited by hand in every new-guide or new-source pull request (the SRC dict, the end of GUIDES, RELATED, CARDS, the publishers' sentence on /sourcing/, PRIMARY_HOSTS, NAMED, OWN_SERVICE_SOURCES and the footnote pins in check-guides.js). 15 of the 30 pull requests offered with package #424 were left out because they collided at these places.

Proposed now (no code): when a session opens a second list-touching pull request on a day, it cuts it from the first one's branch, not from main, and says so in the body ("stacked on #N"); the package merges the stack in order. Cost: a rejection in the middle means re-cutting what follows.

Proposed next (ACQ-1390, after #426 merges): three small build/test changes that remove most collisions for good, each proven by diff -r _dist byte for byte: a related field on the guide entry, a card field on the entry, and the footnote-exception slug list derived from figures_except (the per-guide pins stay typed by hand). The host records (publishers' sentence, NAMED) after that.
