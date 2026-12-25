## Reader check 2026-12-24

I checked commit 7882b71 on branch claude/medicaid-rides-prior-approval, in a clone at /tmp/reader-parent-on-dialysis-assisted-living-or-nursing-home-illinois. The commit adds one paragraph and one Sources entry.

quotecheck.py found all 13 quotations: 0 NEAR MATCH, 0 NOT FOUND, 8 cited pages, 0 unreadable. One short term, "no longer improving", was not found. It is in the "Related guides" blurb, which this commit did not change.

I downloaded the handbook PDF myself today (HTTP 200, dated March 11, 2024) and read all of chapter 207 (pages 22 to 26). build-guides.py carries the same text as the built index.html. The only new link is the handbook PDF (200), in Sources. The paragraph has no internal links.

- "Before booking a fee-for-service ride, get the trip approved. HFS's handbook for transportation providers says: 'PA is required for NEMT services to and from a source of medical care covered by the Department's Medical Programs.'"
  - Source (207 Authorization for Non-Emergency Transportation): the same sentence.
  - The handbook's general notes (p. 6) say: "Charges for covered non-emergency services provided to customers enrolled in a HealthChoice Illinois managed care organization (MCO) must be billed to the MCO."
  - Same scope. The guide limits this to fee-for-service, and the paragraph's last sentence sends managed-care members to their plan.
- "PA means prior authorization, and HFS contracts with Transdev to decide those requests."
  - Source (207.1): "The Department contracts with Transdev Inc. to adjudicate PA requests and post authorization requests..."
  - Same scope.
- "Your parent does not have to make the call alone: 'To request a PA, a customer or their designated representative, transportation provider, or medical provider should contact Transdev.'"
  - Source (207.1): the same sentence.
  - Same scope.
  - Recommended addition: 207.2.1 (Single Trip Requests) says Transdev will ask for "The customer's authorization to speak with the person calling for them, if that is the situation." This applies to the family member who makes the call, which is the reader this guide addresses. The guide should say the parent's permission will be asked for.
- "Ask early, because 'Requests for PAs must be made at least seven (7) business days prior to the date the transportation service is needed.'"
  - Source (207.1): the same sentence, followed by "'Business days' means Monday through Friday and does not include Saturdays, Sundays, or major holidays."
  - Same scope.
- "The handbook gives Transdev's Participant Line as 877-725-0569, Monday through Friday, 8 AM to 5 PM, excluding major holidays; for repeat trips to the same place more than three times a month (dialysis, for example), it describes a standing approval."
  - Source, hours (207.2): "Transdev's regular business hours are Monday through Friday, 8 AM to 5 PM, excluding major holidays. Transdev can be reached by calling the Provider Line at 866-503-9040 or the Participant Line at 877-725-0569."
  - Source, single trips (207.2.1 Single Trip Requests): "Single trip requests can be submitted over the phone, by fax, or providers may also submit through PassPORT."
  - Source, standing approvals (207.2.2 Standing Orders): "A standing order or a standing PA may be obtained when subsequent trips to the same medical source are required based on standing orders for specific medical services at the same location more than three times a month. Please note: Standing PA requests are not accepted by telephone. Standing PA requests may be faxed to 630-873-1450 or transportation providers may also submit requests via PassPORT. Standing PA requests should be submitted to Transdev at least seven (7) business days in advance of the begin date of the medical services. All medical documentation justifying the level of transportation required by the customer must be submitted with the standing PA request in order for validation to occur."
  - SCOPE DEFECT (instruction). The guide puts the phone line and the standing approval in one sentence, so a family arranging dialysis rides is led to phone for the standing approval. In the source, telephone requests apply only to single trips. The standing approval, which is the route for dialysis, is not accepted by telephone.
  - Corrected sentence: "For a single trip, the handbook gives Transdev's Participant Line, 877-725-0569, Monday through Friday, 8 AM to 5 PM, excluding major holidays. For repeat trips to the same place more than three times a month (dialysis, for example), it describes a standing approval, which is not accepted by telephone: it is faxed to Transdev at 630-873-1450, or the transportation provider submits it through Transdev's PassPORT system, at least seven business days before the treatments begin, with the medical documentation for the level of transport the parent needs."
- "If a trip could not be approved beforehand, the handbook says 'post authorization must be requested', and a request sent to Transdev more than 30 calendar days after the trip is denied."
  - Source (207.4 Post Authorizations): "In the event it is not possible to obtain PA for NEMT, post authorization must be requested as provided in 89 Ill. Admin. Code 140.491(h)."
  - Source (207.4.1 Post Authorization Requests within 30 Calendar Days): "Requests submitted to Transdev for transports beyond 30 calendar days of the date of service will be denied."
  - Same scope, and the figure is correct.
  - Recommended addition: 207.4.2 (Post Authorization Requests after 30 Calendar Days) says "The Department processes post authorization requests submitted beyond 30 calendar days from the date of service." Its exception (a) covers a parent whose Medicaid application was pending on the trip date: "the post authorization request must be received by the Department no later than ninety (90) calendar days following the date of the Agency's Notice of Decision approving the application."
    - Scope: the provider submits it, on the single-trip or standing PA form, with a letter naming the exception.
    - The guide addresses this reader (someone past the 30 days whose parent's Medicaid was still pending), so it should say this.
- "It also says an approval 'does not include any determination of the patient's eligibility and does not guarantee payment.'"
  - Source (207.2.2, after the review outcomes): "PA to provide services does not include any determination of the patient's eligibility and does not guarantee payment. It is the provider's responsibility to verify the patient's eligibility on the day of the trip..."
  - Same scope.
- "A parent in a managed care plan follows the plan's own rules, through the number on the membership card."
  - Source (HFS Medical Transportation (Non-Emergency), "Who do I contact to get to and from my appointments?"): "Managed Care customers should contact the phone number on the back of their membership card to schedule transportation. Each MCO has specific requirements for scheduling transportation."
  - Same scope.
  - Note for the author, not a defect: handbook 202.4.2 (Ambulance Transports) says "HCI MCO customers with exclusion code 3 or 6 ... should request PA from Transdev for non-emergency ambulance services not covered by Medicare". This is a narrow ambulance-billing exception, so the sentence holds for ordinary rides.
- Sources entry: "Illinois HFS — Handbook for Providers of Transportation Services (March 2024), Chapter 207: Authorization for Non-Emergency Transportation."
  - The URL returns 200. The PDF footer reads "Date: March 11, 2024", and chapter 207 runs from p. 22 to p. 26.
  - Same.

Reopened: the sentence pairing the Transdev Participant Line with the standing approval is a SCOPE DEFECT. Handbook 207.2.2 says "Standing PA requests are not accepted by telephone" (fax 630-873-1450 or the provider's PassPORT, at least seven business days ahead, with medical documentation). Phone requests apply only to single trips (207.2.1). Apply the corrected sentence above, and also the two recommended additions: the parent's authorization for the caller (207.2.1), and the late post-authorization while the Medicaid application is pending (207.4.2(a)).

Reader: agent in cse_014eaiSaf26GXTnB7VsfGHoi

## Reader check 2026-12-24

I checked commit 43cb5d7 on branch claude/medicaid-rides-prior-approval, in a fresh clone at /tmp/reader-parent-on-dialysis-assisted-living-or-nursing-home-illinois. The commit rewrites one paragraph ("Before booking a fee-for-service ride, get the trip approved.").

- quotecheck.py: 15 of 15 quotations FOUND, 0 NEAR MATCH, 0 NOT FOUND, 8 cited pages, 0 unreadable. The two new quotations are among the 15. The one short term not found, "no longer improving", is in the "Related guides" blurb, which this commit did not change.
- I downloaded the handbook PDF myself today (HTTP 200, footer "Date: March 11, 2024") and read 207.2 to 207.4.2 (pp. 23 to 26).
- build-guides.py carries the same text as the built index.html.
- The changed paragraph has no links. The new fax number 630-873-1450 is plain text.

- "For a single trip, the handbook gives Transdev's Participant Line, 877-725-0569, Monday through Friday, 8 AM to 5 PM, excluding major holidays."
  - Source (207.2): "Transdev's regular business hours are Monday through Friday, 8 AM to 5 PM, excluding major holidays. Transdev can be reached by calling ... the Participant Line at 877-725-0569."
  - Source (207.2.1 Single Trip Requests): "Single trip requests can be submitted over the phone, by fax, or providers may also submit through PassPORT."
  - Same scope. The sentence now limits the phone line to single trips, which closes the defect reopened in the previous check.
- "If you call for your parent, Transdev asks for their Recipient Identification Number (RIN) and for 'The customer's authorization to speak with the person calling for them, if that is the situation.'"
  - Source (207.2.1): "When submitting a single trip request, Transdev will ask: Recipient identification number (RIN). Customer name. The customer's authorization to speak with the person calling for them, if that is the situation. ..."
  - Same scope. The list belongs to single-trip requests, and the sentence follows the single-trip sentence. The recommended addition from the previous check is applied.
- "Repeat trips to the same place more than three times a month (dialysis, for example) can have a standing approval, but 'Standing PA requests are not accepted by telephone.'"
  - Source (207.2.2 Standing Orders): "A standing order or a standing PA may be obtained when subsequent trips to the same medical source are required ... at the same location more than three times a month. Please note: Standing PA requests are not accepted by telephone."
  - Same scope.
- "The handbook says they may be faxed to 630-873-1450 or sent by the ride company through Transdev's PassPORT portal, with the medical documentation, at least seven business days before the treatments begin."
  - Source (207.2.2): "Standing PA requests may be faxed to 630-873-1450 or transportation providers may also submit requests via PassPORT. Standing PA requests should be submitted to Transdev at least seven (7) business days in advance of the begin date of the medical services. All medical documentation justifying the level of transportation required by the customer must be submitted with the standing PA request..."
  - Same scope, and the figures are correct.
- "If an appointment is cancelled before the day, the handbook asks that Transdev be told so the request is cancelled."
  - Source (207.3 Prior Authorization Changes): "If the customer learns of an appointment cancellation prior to the trip, every effort should be made to contact Transdev and cancel the request."
  - SCOPE DEFECT (timing). The source applies whenever the cancellation is learned before the trip, including the same day. The guide narrows it to "before the day", so a family who learns that morning would read that no call is needed.
  - Corrected sentence: "If you learn before the trip that the appointment has been cancelled, the handbook asks that every effort be made to contact Transdev and cancel the request."
- "If a trip could not be approved beforehand, the handbook says 'post authorization must be requested', and a request sent to Transdev more than 30 calendar days after the trip is denied; HFS itself considers a later request, sent by the ride company, only in narrow cases, one being a Medicaid application still pending on the day of the trip (then within 90 calendar days of the approval notice)."
  - Source (207.4): "In the event it is not possible to obtain PA for NEMT, post authorization must be requested..."
  - Source (207.4.1): "Requests submitted to Transdev for transports beyond 30 calendar days of the date of service will be denied."
  - Source (207.4.2): "The Department processes post authorization requests submitted beyond 30 calendar days from the date of service. Providers must submit the post authorization requests to the Department ... A letter from the provider must accompany the completed form to indicate which exception applies ..."
  - Source (207.4.2 exception a): "...approval of the application had not been issued as of the date of service. In such a case, the post authorization request must be received by the Department no later than ninety (90) calendar days following the date of the Agency's Notice of Decision approving the application."
  - Same scope, and the figures are correct. The recommended addition from the previous check is applied.
  - Optional, not required: exception (b) (the parent did not tell the ride company they had Medicaid; the request must be received within six months, with the company's monthly private-pay bills attached) is covered by "one being".

Reopened: the cancellation sentence narrows handbook 207.3 ("If the customer learns of an appointment cancellation prior to the trip, every effort should be made to contact Transdev and cancel the request") to "before the day". Replace it with: "If you learn before the trip that the appointment has been cancelled, the handbook asks that every effort be made to contact Transdev and cancel the request." The same paragraph on senior-transportation-evanston carries the same sentence.

Reader: agent in cse_014eaiSaf26GXTnB7VsfGHoi

## Reader check 2026-12-24

I checked commit 28ba6f2 on branch claude/medicaid-rides-prior-approval, in a fresh clone at /tmp/reader-parent-on-dialysis-assisted-living-or-nursing-home-illinois. The commit changes one paragraph ("Before booking a fee-for-service ride, get the trip approved."). build-guides.py carries the same text as the built index.html.

- quotecheck.py: 17 of 17 quotations FOUND, 0 NEAR MATCH, 0 NOT FOUND, 8 cited pages, 0 unreadable. The two new quotations (11 and 12) are among the 17. The one short term not found, "no longer improving", is in the "Related guides" blurb, which this commit did not change.
- I downloaded the handbook PDF myself today (HTTP 200, footer "Date: March 11, 2024") and read 207.2.1, 207.3 and 207.4.2 (pp. 23 to 26).
- The changed sentences contain no links. The paragraph's tel: links were already there and are unchanged. The handbook URL returns 200.

- "It also asks for the pick-up address and phone number, the appointment date and time, the doctor's name and the general reason for the visit, the destination's name, address and phone number, any reason your parent cannot use public or other transportation, whether they use a walker, wheelchair or cane, and whether they can travel alone or need an attendant."
  - Source (207.2.1 Single Trip Requests): "When submitting a single trip request, Transdev will ask: ... Pick up address and phone number. The appointment date and time. The doctor's name and general reason for the doctor visit. The name of the office/clinic/hospital destination. The address and phone number of the destination. If there is a medical or non-medical reason why the customer cannot use public or other transportation. If the customer uses a walker, wheelchair, or cane. If the customer can travel alone or needs an attendant."
  - Same scope. The list belongs to single-trip requests, and the sentence follows the single-trip and RIN sentences. The only item left out is "Customer name", which is trivial. The recommended addition from the previous check is applied.
- "If your parent learns before the trip that the appointment has been cancelled, the handbook says 'every effort should be made to contact Transdev and cancel the request.'"
  - Source (207.3 Prior Authorization Changes): "If the customer learns of an appointment cancellation prior to the trip, every effort should be made to contact Transdev and cancel the request."
  - Same scope. The time is "before the trip", as in the source, so the "before the day" narrowing from the previous check is gone. The quotation is exact. The defect reopened in the previous check is closed.
- "To change or correct an approval: 'When a change or correction to a PA is necessary, Transdev must be contacted via telephone.'"
  - Source (207.3 Prior Authorization Changes): "When a change or correction to a PA is necessary, Transdev must be contacted via telephone."
  - Same scope. The source applies to every PA, single or standing, and the guide does not narrow it. It does not conflict with "Standing PA requests are not accepted by telephone" (207.2.2), because that sentence is about new standing requests, not changes to an approval.
- "HFS itself considers a later request, sent by the ride company, only in two narrow cases: a Medicaid application still pending on the day of the trip (then within 90 calendar days of the approval notice), or a parent who did not tell the ride company they had Medicaid (then within six months of the trip, with the bills or collection letters the ride company mailed your parent each month attached)."
  - Source (207.4.2 Post Authorization Requests after 30 Calendar Days): "Providers must submit the post authorization requests to the Department ... A letter from the provider must accompany the completed form to indicate which exception applies to the request:"
  - Source (exception a): "...approval of the application had not been issued as of the date of service. In such a case, the post authorization request must be received by the Department no later than ninety (90) calendar days following the date of the Agency's Notice of Decision approving the application."
  - Source (exception b): "The customer did not inform the provider of his or her eligibility for one of the Department's Medical Programs. In such a case, the post authorization request must be received by HFS no later than six (6) months following the date of service. The request will be considered for PA only if the provider's dated, private pay bill or collection correspondence, that was addressed and mailed to the customer each month following the date of service, is attached to the request."
  - Same scope. The section lists exactly two exceptions, and the provider submits the request. The figures (90 calendar days, six months, monthly bills) are correct. The recommended addition for exception (b) from the previous check is applied.

Corrections verified

Reader: agent in cse_014eaiSaf26GXTnB7VsfGHoi


## Re-check of unmatched passages, 25 Dec 2026 (ACQ-1712, run cse_014eaiSbxmxWMLXFaE9SWfQM)
Main 1454eb4. Each passage the supervising session's check of 25 Dec did not match, re-read today at its cited source with ops/quotecheck.py (ILGA reachable from this environment):
- "no longer improving": appears only in the related-guide card for /guides/does-medicare-pay-for-senior-care/, as the phrase a family is told, not as a quotation of a cited source; that guide's own text uses it in its Jimmo section, and its quotation check today is 34 of 34 found (26 cited pages read). No change.
Result: holds; nothing on this page changes. The earlier misses were the checker's (PDF text and a page it could not reach), not the sources'.
