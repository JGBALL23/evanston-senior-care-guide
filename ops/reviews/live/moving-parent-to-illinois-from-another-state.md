# Accuracy audit: moving-parent-to-illinois-from-another-state (live)

Audited 13 Dec 2026 by the ESCG worker, session cse_014eaiSdEkfgVwPwqnckEARC (task ACQ-1010), on main at d6aa5a0. Quotation checker: 21 quotations, 21 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 9 cited pages, 0 unreadable. Sources re-read this session: Medicare.gov Special Enrollment Periods ("You change where you live"), Compare Original Medicare & Medicare Advantage, change of address, Medigap switch/drop, Medicare Savings Programs; Choosing a Medigap Policy (PDF, Section 3 guaranteed issue table); HFS Intro to Medicaid; HFS LTC FAQ (6 Nov 2014); HFS Long Term Care page.

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Original Medicare: any doctor or hospital that takes Medicare, anywhere in the U.S. | Original Medicare | Original Medicare column (Doctor & hospital choice) | same |
| 2 | May pay more if the doctor doesn't accept assignment | Original Medicare | same column | same |
| 3 | MA: may need network and service-area providers, non-emergency | Medicare Advantage | MA column, "(for non-emergency care)" | same |
| 4 | Address with Medicare is changed through SSA, even without SS benefits | everyone with Medicare | How do I change my address with Medicare? | same |
| 5 | Move out of the plan's area: switch MA or drug plan; MA can return to Original Medicare | MA or drug plan, new address outside area | "I moved to a new address that isn't in my plan's service area" | same |
| 6 | Move within area with new options: switch too | MA or drug plan | "still in my plan's service area, but I have new plan options" | same |
| 7 | "The timing is the same in both cases": begins at the move, 2 full months after; a month earlier if the plan is told before | both move cases | both "When?" answers read today are word for word identical | same |
| 8 | Not joining a new MA plan after moving out of area means Original Medicare | MA, out of area | out-of-area case | same |
| 9 | Institution window: while living there and 2 full months after moving out | a person who lives in or recently left a nursing home or rehab hospital | "I live in, or recently moved out of an institution" | same |
| 10 | 1-800-633-4227, TTY 1-877-486-2048 | contact | printed on the SEP page today | same |
| 11 | Keep a Medigap policy anywhere while on Original Medicare | Original Medicare + Medigap | switch/drop answer | same |
| 12 | Switching Medigap outside OEP may cost more and need medical questions | Medigap switch | same answer | same |
| 13 | Guaranteed issue after leaving MA because of a move, only if switching to Original Medicare; Plans A, B, C, D, F, G of the parent's state ("certain Medigap plans") | MA enrollee who moves out of area | Section 3 table, MA row | same |
| 14 | Timing: 60 days before MA coverage ends if choosing to leave; no more than 63 days after; policy cannot start before MA coverage ends | same | same row ("60 days before ... (if you are choosing to leave the plan)", "No more than 63 days after") | same |
| 15 | Illinois Medicaid for Illinois residents meeting criteria; AABD for 65+ | Illinois Medicaid | Who is Eligible / AABD | same |
| 16 | Screening is not an application; no penalty for applying | Illinois Medicaid | Eligibility Screening Tool / Who is Eligible | same |
| 17 | Residence for a nursing home: resident unless placed by another state's Medicaid; sheet dated 6 Nov 2014 | nursing home only (guide says so, and says no HFS page sets a minimum for other settings) | Q 3.15 | same |
| 18 | DHS can verify Illinois residence electronically for people with SSNs | DHS application | FAQ: "DHS can currently verify ... Illinois residence electronically for individuals who have Social Security numbers" (2014 sheet, dated in the guide) | same |
| 19 | MSPs are applied for through the state | MSP | Medicare Savings Programs | same |
| 20 | State pay for nursing home: apply with DHS and get a needs screening (DoA or DHS) | nursing home, state payment | HFS Long Term Care | same |

Links: every internal /guides/ link resolves in main's _dist (checked today).
Recommended additions: none.

Quotations checked: 21. Claims scope-checked: 20. Scope defects: 0. Corrections required: 0.
Verdict: holds

## Correction 17 Dec 2026 (ACQ-1263)
quotecheck --all on main 4643afd, 17 Dec 2026: the HFS quotation NOT FOUND; HFS now names the group "Aid to the Aged, Blind or Persons with Disabilities". Quotation and name replaced with the current source sentence.
Corrections applied: claude/accuracy-20261216 1b39a677, 17 Dec 2026, cse_014eaiSabMKoPM3UXBJw2uiz

## Reader check 2026-12-17
Independent reader, clone of claude/accuracy-20261216 at 7d72ad29 (commit 1b39a677 checked). quotecheck.py: 21 quotations, 21 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 9 cited pages, 0 unreadable. HFS Intro to Medicaid fetched directly today as well.
- "For an older parent, the HFS coverage group is Aid to the Aged, Blind or Persons with Disabilities: "Aid to the Aged, Blind or Persons with Disabilities (AABD) provides health coverage to people who are aged 65 or older, or are blind, or have a disability."" -- source (hfs.illinois.gov/medicalclients/medicaidguide/introtomedicaid.html, under the heading "Aid to the Aged, Blind or Disabled (AABD)"): "Aid to the Aged, Blind or Persons with Disabilities (AABD) provides health coverage to people who are aged 65 or older, or are blind, or have a disability." FOUND character for character; the name outside the quotation matches the source's body text. Same scope (Illinois Medicaid, the AABD group, people 65+, blind or disabled; the quotation itself states the age-65 condition). No link in the sentence.
- "Last reviewed 17 December 2026." (byline and footer) and JSON-LD dateModified 2026-12-17 -- matches the correction's date (reviewed 2026-12-17, listed 2026-11-28 kept). Same scope.
- "Every figure on this page was read from the source listed above on 17 December 2026." -- the correction ran quotecheck --all on 17 Dec 2026 and this check re-read all 9 cited pages today, 21/21 FOUND (2 full months, month before, 60 and 63 days unchanged). Same scope.
Corrections verified
Reader: agent in cse_014eaiSabMKoPM3UXBJw2uiz
