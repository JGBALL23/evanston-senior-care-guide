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
