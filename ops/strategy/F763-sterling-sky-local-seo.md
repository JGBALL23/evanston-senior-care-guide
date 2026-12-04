# F763 Sterling Sky (Joy Hawkins and team) on local organic rankings, against our Evanston pages (4 Dec 2026)

## Source
Read in full 4 Dec 2026 by a reader agent inside session cse_014eaiSan4WE9RXMDciSXgqz (downloaded with curl; the fetch tool returned empty pages): sterlingsky.ca "You're not using enough internal links" (Joy Hawkins, Sep 2025); "How long title tags help with ranking on Google" (Joy Hawkins, Sep 2026); "How to create unique and helpful service area pages for local businesses" (Elizabeth Rule, Jan 2024); "Address on website: impact on Google ranking" (Colan Nielsen, Aug 2024). No article on information sites specifically.

## The idea
For "service + town" organic results: link to the local page from the site's strongest pages with descriptive anchors that carry the town; put the town in the title; give each local page content that is truly local; a street address helps a business with an office (not us: we have none).

## Us today (main 8bf3790, grep over _dist)
| Factor | assisted-living-evanston | nursing-homes-evanston | independent-living-evanston | assisted-living-cost-illinois |
|---|---|---|---|---|
| Title and H1 with town + service | yes | yes | yes | yes |
| Linked from the home page | yes, "Assisted living in Evanston" | NO link at all | yes, anchor without the town | yes, anchors say "Illinois" |
| Inbound links with town anchors | 7 pages | 5 pages | 8 pages | 3 of 19 links say Evanston |
The home page is the site's strongest page and links to nine guides, but not to the Evanston nursing homes and short-term rehab guide.

## The gap
The one Evanston care-type page with no link from the home page.

## Applied the same session
Review PR #181 against main (branch claude/home-nursing-homes-evanston-link, commit cb1ce57): one link, "Nursing homes and short-term rehab in Evanston", in the home page's Skilled Nursing card next to the inspection-record link, the same pattern the Independent Living card uses. Build and every suite pass. Before-number: the guide had no Search Console row in the Make read of 2 Dec (fewer than the listed pages' impressions); measure its impressions and position in the first read 7+ days after the merge.

## One test
Metric: the nursing-homes-evanston guide's impressions and average position for queries with "evanston" (Make weekly read). Kill date: 8 Jan 2027; if nothing moved, no more home-page links on this basis.

## Next candidate (not applied today)
The cost guide's anchors and opening sentence say Illinois; 'assisted living cost evanston il' shows at position 74. That page is in the package (#168 corrections) and inside the 28-day rule; reopen after that package's first read.

## Needs Joseph
Nothing.
