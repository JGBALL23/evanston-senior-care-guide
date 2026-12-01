# Accuracy audit: check-illinois-inspection-records (live)

ACQ-238, ESCG worker session cse_014eaiSeHp11XgMNnJ9in5uP, 1 Dec 2026, main at a376f81. Statutes and rules were read today on ILGA's public file repository (ftp.ilga.gov, plain curl with the verified intermediate certificate). The quotation checker ran on main. The page has no full-sentence quotations, only two short terms ("Evanston", "AA") with no source to match. The checker could not read lig.ilga.gov/legislation/ilcs/documents/021000450K1-128.5.htm (HTTP 404), so 45/1-128.5 was read on ftp.ilga.gov. Process note: the checker also fetched this page's www.ilga.gov citations with its own user agent, which ILGA asks automated clients not to do. That is recorded in ops/research/ilga-reading-route-2026-12-01.md, step 0.

| Guide's claim | Guide's scope | Source and its scope | Result |
|---|---|---|---|
| A nursing home keeps every state inspection report and every state or court order from the past five years for public inspection | Illinois nursing homes | 210 ILCS 45/3-210 (1), (2): "a complete copy of every inspection report of the facility received from the Department during the past 5 years; ... a copy of every order pertaining to the facility issued by the Department or a court during the past 5 years" (facilities under the Nursing Home Care Act). Source: P.A. 95-823; 96-328 | same |
| Type AA: proximately caused a resident's death | NH violations | 45/1-128.5 (P.A. 96-1372) | same |
| Type A: substantial probability of death or serious physical or mental harm, or actual physical or mental harm | same | 45/1-129 | same |
| Type B: more likely than not to cause more than minimal physical or mental harm | same | 45/1-130 | same |
| Type C: substantial probability of less than minimal physical or mental harm | same | 45/1-132 | same |
| IDPH licenses assisted living; the law calls for an unannounced state visit to each establishment every year | IL assisted living and shared housing | 210 ILCS 9/110(a) (annual unannounced on-site visit; in a statewide public health emergency, to the extent feasible). Source: P.A. 103-1 | same |
| Nursing homes and assisted living are licensed under different laws; a campus can hold more than one licence | IL | 210 ILCS 9/10: NHCA facilities are excluded but may convert distinct parts. Current source line names P.A. 104-191 | same |
| The community must make its most recent survey results and any statement of correction available for review; "the rule is written for residents" | AL residents | 77 Ill. Adm. Code 295.1020(d), under "Information to Be Made Available to the Resident by the Licensee" | same (the guide states the resident scope) |
| A facility with an Alzheimer's special care unit discloses in writing to a potential resident or representative: admission and discharge procedures, staffing ratios, activities, family role, costs | facilities with an Alzheimer's special care unit or center | 210 ILCS 4/15 (1)-(9), to "a potential or actual client of the facility or such a client's representative". Source: P.A. 96-770; 96-990 | same |
| Each entry in IDPH's quarterly violator reports gives name, address, survey date, violation type and fine | IDPH reports | IDPH's quarterly reports page does not describe the fields; the report files were not reopened today | not re-checked today (read 5 Nov 2026 per build-guides.py) |

No required corrections. The statute addresses cited on this page (ilga.gov / lig.ilga.gov /legislation/ilcs/documents/...) need a browser check. To curl they return 404 (lig.ilga.gov included), while the same sections read fine on ftp.ilga.gov. See ops/research/ilga-reading-route-2026-12-01.md, NEW FINDING.

Quotations checked: 0. Claims scope-checked: 10. Scope defects: 0. Corrections required: 0.
Verdict: holds
