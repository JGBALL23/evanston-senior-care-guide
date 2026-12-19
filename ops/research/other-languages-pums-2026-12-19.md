# Which languages older residents near Evanston speak: ACS PUMS read of 19 Dec 2026

Task: experiment OTHER-LANGUAGES, next step named in the ledger on 18 Dec ("name the top languages ... or ACS PUMS for the Skokie area"). Run cse_014eaiSdsP58kRHKS8BQwg5E. Figures computed by the worker today from the Census Bureau's public file, not from a summary.

## Source and method

- File: ACS 2019-2023 5-year PUMS, Illinois person records, `csv_pil.zip` from www2.census.gov/programs-surveys/acs/data/pums/2023/5-Year/ (downloaded 19 Dec 2026). Codes from PUMS_Data_Dictionary_2019-2023.txt (LANP).
- Areas: 2020 PUMA 17-03107 "Cook County (Northeast)--Evanston & Niles (East) Townships" (Evanston, east Skokie, Lincolnwood; population 156,623) and 17-03108 "Cook County (North)--Maine & Niles (West) Townships" (west Skokie, Morton Grove, Niles, Park Ridge, Des Plaines; 170,140). Names from Census Reporter; tract assignment from the Census 2020 tract-to-PUMA file.
- Records: persons aged 65+ (AGEP), survey years 2022 and 2023 only (the years coded to 2020 PUMAs), weighted by PWGTP. Because the 5-year weights spread the population over five years, the weighted sums below are multiplied by 2.5 to approximate one year. "Limited English" = ENG 3 or 4 (speaks English "not well" or "not at all").
- The Census Data API now asks for a key; none was requested (no accounts). Sample sizes are small (n below): treat every figure as an estimate with a wide margin, good for ranking, not for quoting on a page.

## Residents aged 65+ in the two areas (estimate, one year)

About 67,500 aged 65+; about 63% (03107: 73%, 03108: 57%) speak only English at home.

| Language at home (65+) | Speakers | Limited English | Sample n | Where |
|---|---|---|---|---|
| Polish | ~2,380 | ~710 (30%) | 56 | almost all Maine & Niles West |
| Urdu | ~1,370 | ~585 (43%) | 18 | both areas |
| Spanish | ~2,820 | ~540 (19%) | 56 | both, more in the west |
| Tagalog / Filipino | ~4,540 | ~430 (9%) | 66 | mostly Maine & Niles West |
| Korean | ~1,335 | ~405 (30%) | 34 | both |
| Assyrian Neo-Aramaic | ~1,015 | ~370 (36%) | 20 | both |
| Greek | ~780 | ~350 (45%) | 19 | mostly west |
| Vietnamese | ~435 | ~330 (76%) | 9 | mostly Evanston / Niles East |

## Reading

- The largest group of older speakers of another language is Tagalog/Filipino, but nine in ten of them speak English well: an English page already serves them.
- By limited-English older residents, Polish leads (about 700, concentrated in Niles, Morton Grove and Park Ridge, which the Morton Grove who-to-call page covers), then Urdu and Spanish (each about 550), then Korean and Assyrian (about 400 each). No language dominates.
- The 18 Dec searches found no who-to-call page for a parent near Evanston/Skokie in Polish, Spanish or Russian (absence not proven).

## Verdict

BUILD-CANDIDATE: Polish (largest limited-English group, geographically concentrated where we already have a town page). Second: Spanish (similar count, and a Spanish page is also findable statewide). WATCH: Urdu, Korean, Assyrian. Each page needs a reader of that language (reviewer agent) and the owner's view on serving families in a language whose tour conversation the community may not hold; no page is built in this task.
