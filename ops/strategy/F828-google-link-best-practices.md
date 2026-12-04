# F828: Google, "Link best practices for Google" (4 Dec 2026)

*Source*: Google Search Central, "Link best practices for Google", developers.google.com/search/docs/crawling-indexing/links-crawlable, read 4 Dec 2026 (sections "Anchor text placement" and "Write good anchor text").

*The idea*: Anchor text tells people and Google what the linked page is about. It should be descriptive, reasonably concise and relevant to both pages. Generic text ("Click here", "Read more", "website", "article") and empty links are named as bad. A test the page offers: read only the anchor text, out of context, and see whether it says what the page is about.

*Us today* (static read of main 209f38e, _dist, 78 HTML files, every internal <a>): 0 empty internal links; 0 generic anchors (here, click here, read more, learn more, this guide, article, website and similar); the Medicare hub receives 27 internal links, 18 with its own question as anchor ("Does Medicare pay for assisted living or nursing home care?"); independent-living-evanston 10 links (anchors name independent living in Evanston and the North Shore); illinois-life-plan-contracts 5; /assisted-living-evanston/ is linked from 7 pages with "Assisted living in Evanston, Illinois".

*The gap*: none in anchor text. Linking more pages to /assisted-living-evanston/ is already decided and measured under ACQ-483 (PR #165, 3 Dec: "measure first").

*One test*: none new. The ACQ-483 measurement stands.

*Needs Joseph*: nothing.

*Not applied, and why*: nothing to apply. The site already follows the rule.

Verdict: drop (clean). Look again only when the guide template or the related-guide cards change.
