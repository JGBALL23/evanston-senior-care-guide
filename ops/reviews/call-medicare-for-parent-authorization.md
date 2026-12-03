# Reader review: call-medicare-for-parent-authorization

Reviewed 2026-12-03 by an independent reader, at commit 57ee2c7 on the drafts branch (clone at /tmp/reader-call-medicare-for-parent-authorization; no file changed, nothing committed or pushed).
quotecheck.py: 5 quotations, 5 FOUND, 0 NEAR MATCH, 0 NOT FOUND. 3 short terms, all found. 3 cited pages, 0 unreadable. I also fetched and read all three cited pages myself today: the fact sheet CMS Product No. 11441 (04/2025, PDF), Form CMS-10106 (03/2026, PDF) and Medicare.gov "Talk to someone" (HTML).

Scope, applied to every row: both PDFs speak only about 1-800-MEDICARE, for any person with Medicare, at the federal level, with no year limit beyond each document's edition. The one state-specific passage is the New York section of the form, and the guide does not use it. The guide also speaks only about 1-800-MEDICARE and Medicare.gov. It never says the permission reaches a Medicare Advantage plan, a drug plan, Medicaid or a doctor.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "Medicare can only give you personal health information about your friend or family member if they give verbal permission while you're on the phone with Medicare or if they've added you as an authorized representative." (answer) | Calling Medicare (1-800-MEDICARE) about a parent with Medicare | Fact sheet 11441, under "Where can I get Medicare information?", the 1-800-MEDICARE entry, paragraph "Important:". Applies to any person with Medicare, calls to Medicare. | same |
| Q2 | Form name "Authorization to Disclose Personal Health Information" (CMS-10106) | 1-800-MEDICARE authorization | Fact sheet, "How can I be added as an authorized representative?"; form title | same |
| Q3 | "By law, you must give 1-800-MEDICARE permission in writing before 1-800-MEDICARE can share any information with someone other than you." | 1-800-MEDICARE, the parent as signer | CMS-10106, page 1 intro box (the form is addressed to the person with Medicare) | same |
| Q4 | "you can immediately call and talk on behalf of your friend or family member." (online submission) | A family member, after the parent submits online | Fact sheet, "How can I be added...", option 1, "Fill out and submit the form online" | same |
| Q5 | "like a Power of Attorney" (paperwork attached by a personal representative who signs the form) | Someone signing CMS-10106 for the parent | CMS-10106, "Personal Representative Information" | same. The guide does not say the form decides health-care authority. It sends that question to Illinois law, which is correct. |
| Q6 | Short term "Any information" | CMS-10106 information choice | CMS-10106, "Choose the information you want 1-800-MEDICARE to share." | same |
| Q7 | Short term "For faster service" (online submission) | CMS-10106 submission | CMS-10106, "Submit your form online or by mail" | same |
| Q8 | Short term "My representatives" (Medicare.gov account settings) | Logging in to the parent's Medicare.gov account | Fact sheet, "Your friend's or family member's secure Medicare account" | same |
| C1 | The parent on the call can give permission out loud | 1-800-MEDICARE call | Fact sheet, "Important:" ("verbal permission while you're on the phone with Medicare") | same |
| C2 | 1-800-633-4227, open 24 hours including weekends; have the parent's card ready; TTY 1-877-486-2048 | 1-800-MEDICARE | Fact sheet, 1-800-MEDICARE entry | same (the guide attributes this to the fact sheet. See Recommended addition 3.) |
| C3 | Names up to two people or organizations, more on the back | CMS-10106 | CMS-10106, "Enter the name of each person or organization..." ("To share with more than 2 people or organizations, list their name and address on the back") | same |
| C4 | "Any information" or limited information (eligibility, claims, health and drug plan enrollment, premium payments) | CMS-10106 | CMS-10106, information choice boxes. The form's list also has "Other", which the guide's "such as" leaves open. | same |
| C5 | Lasts indefinitely, or only between a start and an end date | CMS-10106 | CMS-10106, "How long can 1-800-MEDICARE use this authorization..." | same |
| C6 | Your state may have different limits on how long Medicare can share | CMS-10106, any state | CMS-10106 footnote "*Your state may have different limits..." | same |
| C7 | Online through the parent's Medicare.gov account means you can call straight away (answer and card) | Online submission | Fact sheet, option 1 | same |
| C8 | Mail to 1-800-MEDICARE Written Authorization Dept., PO Box 1270, Lawrence, KS 66044 | Paper form | CMS-10106, "Submit your form online or by mail" (both pages) | same |
| C9 | By mail you generally need to wait a few weeks before you can call | Paper form | Fact sheet, option 2 ("you'll generally need to wait a few weeks") | same |
| C10 | Call 1-800-MEDICARE for help with the form, and the representative mails the completed form to the parent to sign and return | Paper route | Fact sheet, option 2 | same |
| C11 | Cancel at any time by writing to the same address. Information already released is not taken back. | CMS-10106 | CMS-10106, "How to cancel your Authorization to Disclose" | same |
| C12 | Logging in to the parent's Medicare.gov account needs the parent's permission and is separate. Add a representative under "My representatives". | Medicare.gov account | Fact sheet, "Your friend's or family member's secure Medicare account" | same |
| C13 | The doctor must get the parent's permission to talk to you | Parent's doctor | Fact sheet, opening section | same |
| C14 | Health-care decisions are a separate matter set by Illinois law (links) | Illinois | The guide's own framing, with internal links that resolve | same (no source claim is stretched) |
| C15 | Talk to someone page lists SHIPs for free counselling on choosing a plan, reviewing coverage, costs, appeals and complaints | Anyone with Medicare and their families | Medicare.gov "Talk to someone", "Get free health insurance counseling" (Choose a plan / Review coverage / Understand costs / File a complaint or an appeal) | same |
| C16 | Meta description and card: "1-800-MEDICARE talks to you about a parent only with their verbal permission on the call or a signed authorization"; "online, you can call straight away" | 1-800-MEDICARE | Fact sheet "Important:" and option 1; CMS-10106 | same |

Figures and dates (c): the phone, TTY and PO Box numbers, "2 people", "a few weeks", the form edition 03/2026 and the fact sheet edition 04/2025 all match the sources as they read on 2026-12-03.
Links (d): /guides/illinois-advance-directive-power-of-attorney/, /guides/illinois-power-of-attorney-for-property/ and /guides/illinois-senior-health-insurance-program/ all exist on main (in _dist and in build-guides.py) and return 200 on the live site. The link text matches each page's h1 subject. The three source URLs return 200.

## Required corrections

None.

## Recommended additions (not defects; apply as Improve; a later session should verify them)

1. Parent in a Medicare Advantage or drug plan. Every statement in both sources is about 1-800-MEDICARE. Neither source says whether a Medicare Advantage plan or a Part D plan will act on this permission, and a parent in such a plan has claims handled by the plan. Add one plain sentence in "What the permission does not do", for example: "Both documents are about 1-800-MEDICARE only. Neither says whether a Medicare Advantage or drug plan will accept this permission, so if your parent is in one, ask the plan, at the number on its member card, what it needs." Scope: parents enrolled in a Medicare health or drug plan. I found no official source that gives the plans' own rule, so the guide should say plainly that the sources do not cover it.
2. After a parent has died. CMS-10106, intro: "You can also use this form to get information for someone who is deceased (if you legally have the right to that information because you're an Executor, or you have court documents giving you rights to that information.)" Also: "If you're requesting personal health information for a deceased person who had Medicare, include a copy of the legal documentation that gives you the authority to get this information." Scope: a family member with legal authority over the estate of a deceased person who had Medicare (1-800-MEDICARE).
3. Hours. Medicare.gov "Talk to someone", "Contact Medicare": "You can talk or live chat with a real person, 24 hours a day, 7 days a week (except some federal holidays.)" Scope: 1-800-MEDICARE and live chat, everyone. Adding the holiday exception and the live chat option would make the fact-sheet hours sentence complete.

Quotations checked: 8. Claims scope-checked: 24. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSfEfm9MzbAfED8dBmW
Corrections applied: drafts be5ad4c, 2026-12-03, cse_014eaiSfEfm9MzbAfED8dBmW

## Reader check 2026-12-03

Checked drafts be5ad4c (clone /tmp/reader-call-medicare-for-parent-authorization; nothing changed, committed or pushed). quotecheck.py: 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 cited pages, 0 unreadable. I fetched all three sources myself today (CMS-10106 03/2026, fact sheet 11441, Medicare.gov Talk to someone). The commit adds no links.

- "Medicare.gov's Talk to someone page says you can talk or live chat with a real person "24 hours a day, 7 days a week (except some federal holidays.)"" | Source, Medicare.gov Talk to someone, heading "Contact Medicare": "You can talk or live chat with a real person, 24 hours a day, 7 days a week (except some federal holidays.)" followed by 1-800-MEDICARE (1-800-633-4227), TTY 1-877-486-2048 and "Start a live chat" | Same scope (1-800-MEDICARE and Medicare live chat, everyone with Medicare and their families). Quotation is exact. (Recommended addition 3 applied.)
- "After a parent has died, the same form can be used to get their information if you have the legal right to it, for example as executor; the form says to include a copy of the legal documentation that gives you that authority." | Source, CMS-10106 page 1, intro: "You can also use this form to get information for someone who is deceased (if you legally have the right to that information because you're an Executor, or you have court documents giving you rights to that information.)" and under "Submit your form online or by mail": "If you're requesting personal health information for a deceased person who had Medicare, include a copy of the legal documentation that gives you the authority to get this information." | Same scope (1-800-MEDICARE information about a deceased person who had Medicare; the person with legal authority). "for example as executor" leaves the court-documents route open. (Recommended addition 2 applied.)
- "Both Medicare sources used here speak only of 1-800-MEDICARE. They do not say whether a Medicare Advantage plan or a drug plan accepts this permission, so if your parent is in one, call the number on the plan card and ask what it needs." | Source: CMS-10106 ("Use this form to give 1-800-MEDICARE permission to share your personal health information with someone other than you") and fact sheet 11441 ("How can I be added as an authorized representative?", all routes run through Medicare.gov or 1-800-MEDICARE; its only plan mention is that Medicare.gov helps "choose a Medicare health or drug plan"). Neither, nor the Talk to someone page, says whether a Medicare Advantage or Part D plan acts on this permission. | Same scope: the guide states plainly that the sources do not cover plans and limits the advice to a parent in a plan. "Both" refers to the two documents that describe the permission (form and fact sheet); the third cited page is also silent on plans, so the statement is true as written. (Recommended addition 1 applied.)

Corrections verified
Corrections verified: 2026-12-03, agent in cse_014eaiSfEfm9MzbAfED8dBmW
Reader: agent in cse_014eaiSfEfm9MzbAfED8dBmW
