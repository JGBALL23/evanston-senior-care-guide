# F68: how CMS explains nursing home star ratings, applied to the inspection-records guide

2 Dec 2026 (session cse_014eaiSbPiNUsSWJ2DuuJSq4). Medicare.gov's Care Compare star-rating pages render no text without a browser (curl and the web fetch tool both got an empty page). Read instead, both on allowed hosts:
- CMS, "Five-Star Quality Rating System" (cms.gov). It gives "one Overall 5-star rating for each nursing home, and separate ratings for health inspections, staffing and quality measures." Caution: "No rating system can address all of the important considerations that go into a decision about which nursing home may be best for a particular person." Consumers should use the site "together with other sources of information for the nursing homes (including a visit to the nursing home)" and State or local organizations such as the State Ombudsman program.
- Medicare's "Your Guide to Choosing a Nursing Home" (02174, revised October 2019) asks families: "Have you checked the nursing home's star ratings on Medicare.gov?"

## Applied the same session

The live guide check-illinois-inspection-records explains Care Compare's inspection and staffing data but never mentions the star ratings a family sees first. Branch claude/inspection-star-ratings (31e37e5) adds one paragraph: what the stars rate, CMS's caution, and its advice to visit. All suites pass and the three quotations are FOUND. An independent reader checks it (ACQ-416). The review PR opens in the 3 Dec live-page slot (ACQ-417), because 2 Dec's three slots are used (#145, #146, #147).
