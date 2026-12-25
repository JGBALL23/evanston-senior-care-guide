# Reader review: who-qualifies-for-assisted-living-illinois (commit f0e5397, branch claude/assisted-living-age-rule-20261225), 25 December 2026

Scope of this review: the sentences commit f0e5397 changed. These are the new Section 10 age paragraph under "The first test: can this establishment meet the need?", the new Sources entry (210 ILCS 9/10), the "Every figure on this page was read ... on 25 December 2026" line, and the review dates. quotecheck.py: 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 0 unreadable. Five of them are in unchanged text. They are FOUND but were not re-reviewed for scope here. I fetched 210 ILCS 9/10 and 9/75 (ftp.ilga.gov) and 77 Ill. Adm. Code 295.200 myself today.

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "at least 80% of whom are 55 years of age or older" (quotation) | Illinois assisted living establishments licensed under the Act | 210 ILCS 9/10, Sec. 10 Definitions, "Assisted living establishment": "...sleeping accommodations are provided for at least 3 unrelated adults, at least 80% of whom are 55 years of age or older and where the following are provided..." | same (FOUND, exact) |
| 2 | Section 10 defines an assisted living establishment as a place with sleeping accommodations for at least 3 unrelated adults (figure 3) | Illinois assisted living establishments | Sec. 10, same definition | same |
| 3 | The 80% / 55 figure sets a share for the building, not a minimum age for each resident, so a parent under 55 is not ruled out by the definition alone | One prospective resident (the parent) of an Illinois assisted living | Sec. 10 sets the share among the residents of the establishment. Sec. 75(b) sets the only per-person age rule: "Only adults may be accepted for residency." 77 IAC 295.200 repeats the Act's definition word for word | same |
| 4 | "Age comes from the Act's definition, not from Section 75." | Illinois assisted living | Sec. 75(b), Residency requirements: "Only adults may be accepted for residency." | Not a scope defect, but inaccurate as written: Section 75 does set an age rule (adults only), and the sentence before says so. Correction 1 |
| 5 | Advice: ask the community whether it can take a younger resident and still meet that share | Family of a parent under 55 | Sec. 10 (share is a condition of the definition, applies to the establishment) | same. The advice fits the reader |
| 6 | "Every figure on this page was read from the source listed above on 25 December 2026." | All figures on the page (3, 80%, 55, 2 or more ADLs, 120 days, stage 3/4) | Today's texts of 9/10, 9/75, 9/150 and 295.4000. quotecheck read all of them today, and I re-read 9/10 and 9/75 | same (holds today) |
| 7 | Sources link 210 ILCS 9/10, https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K10.html | n/a | Key ilcs_al_10_repo exists on main (build-guides.py:453) with the same URL. It returns the Sec. 10 text today. The changed sentences contain no inline links | same |

## Required corrections

1. Under "The first test: can this establishment meet the need?", replace "Age comes from the Act&rsquo;s definition, not from Section 75." with "Section 75 sets no age beyond adulthood; the 55-or-older figure comes from the Act&rsquo;s definitions in Section 10."
   Source sentence: 210 ILCS 9/75 (Sec. 75. Residency requirements), "(b) Only adults may be accepted for residency." The current wording says age does not come from Section 75 one sentence after the guide says Section 75 accepts only adults.

## Recommended additions (Improve, not a defect)

- Shared housing. The page says Section 75 covers "licensed assisted living and shared housing establishments", but the new paragraph gives the age share only for assisted living. Add: "Section 10 sets the same share for a shared housing establishment, a residence for 16 or fewer persons." Source, 210 ILCS 9/10, Sec. 10 Definitions: "'Shared housing establishment' or 'establishment' means a publicly or privately operated free-standing residence for 16 or fewer persons, at least 80% of whom are 55 years of age or older and who are unrelated to the owners and one manager of the residence". Scope: Illinois shared housing establishments.
- Supportive living. A family with a younger parent may also be looking at supportive living. The page links /guides/illinois-supportive-living-program/. Section 10 excludes supportive living from the Act: "'Assisted living establishment' or 'establishment' does not mean any of the following: ... (12) A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code." Add a clause saying supportive living has its own age rules, not this share, and cite the HFS supportive living source for them. Scope: Illinois supportive living facilities (Medicaid waiver).

Quotations checked: 1. Claims scope-checked: 7. Scope defects: 0. Corrections required: 1.
Verdict: publish-ready after corrections. The sentence "Age comes from the Act's definition, not from Section 75" contradicts Section 75(b) ("Only adults may be accepted for residency") and must be reworded as in Correction 1. Every other changed sentence matches its source and scope today.

Reader: agent in cse_014eaiScb9jN1NTRKnTTZEb8

Corrections applied: claude/assisted-living-age-rule-20261225 514fc21, 2026-12-25, cse_014eaiScb9jN1NTRKnTTZEb8 (correction 1; addition: shared housing has the same share, Section 10).

## Reader check 2026-12-25

Checked: commit 514fc21, branch claude/assisted-living-age-rule-20261225. quotecheck.py found 6 of 6 quotations (0 NEAR MATCH, 0 NOT FOUND, 0 of 5 cited pages unreadable). I fetched 210 ILCS 9/10 and 9/75 myself today. The changed paragraph is the same in build-guides.py and _dist. It contains no links.

- "Section 75 sets no age beyond adulthood; the 55-or-older figure comes from the Act's definitions in Section 10, which defines an assisted living establishment as a place where sleeping accommodations are provided for at least 3 unrelated adults, "at least 80% of whom are 55 years of age or older"," : 210 ILCS 9/75, Sec. 75 Residency requirements, "(b) Only adults may be accepted for residency." No other age appears in Sec. 75. 210 ILCS 9/10, Sec. 10 Definitions, "Assisted living establishment": "...sleeping accommodations are provided for at least 3 unrelated adults, at least 80% of whom are 55 years of age or older..." Same scope (Illinois licensed assisted living). The quotation is FOUND and exact. Correction 1 is resolved: the sentence no longer contradicts 75(b).
- "...and gives a shared housing establishment (a residence for 16 or fewer persons) the same share." : 210 ILCS 9/10, Sec. 10 Definitions: "'Shared housing establishment' or 'establishment' means a publicly or privately operated free-standing residence for 16 or fewer persons, at least 80% of whom are 55 years of age or older and who are unrelated to the owners and one manager of the residence". Same scope (Illinois shared housing establishments). The figures 16 and 80%/55 match the source today. The shared housing addition is verified.
- "That sets a share for the building, not a minimum age for each resident, so a parent under 55 is not ruled out by the definition alone; ask the community whether it can take a younger resident and still meet that share." (unchanged wording, now covers both types) : the same two Sec. 10 definitions both set the share among the residents of the establishment, and Sec. 75(b) is the only per-person age rule. Same scope for assisted living and for shared housing.
- Open from the earlier packet and outside this check: the recommended supportive living clause (Sec. 10(12) excludes supportive living facilities) was not applied in 514fc21. It is an Improve item, not a defect.

Corrections verified

Reader: agent in cse_014eaiScb9jN1NTRKnTTZEb8
