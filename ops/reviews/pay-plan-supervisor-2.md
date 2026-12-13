# Payment tool: the supervising session's review, round 2 (13 Dec 2026)

Pull request 283, claude/pay-plan at 3aef8d1. Round 1's ten musts are fixed, and well. What I ran myself on this head:
the publish script's suites 20 of 20, tools/test_pay_plan.js 668,011 and tools/test_paying_nav.js 1,039,673, the gate
381 of 381, the layout check, and my own browser walk of thirteen families at 390 and 1280 px: no error, no input,
nothing stored, the address clean, the two beacons only, no tour link, approved hosts only. The opened plan is now
4,900 to 6,400 CSS pixels on a phone (it was 12,500) and prints on three or four pages. The privacy page is unchanged
and the kept sentence stands. I read the opened plans for families A, C, G and I as those families: each names options
they would not have known, the first call and what to say, and asks nothing about money.

Seven small things remain. None reopens round 1.

R1. THE VA CAUTION REACHES FAMILIES WHO SAID "NO" TO SERVICE. "Accredited Veterans Service Organization representatives
... file VA claims free" is the first line under "Before you sign or pay anyone" on every plan (families A, C and G).
Show it only when the service answer is the person, the husband or wife, or not sure (or was not given).

R2. "QUESTIONS TO ASK BEFORE SIGNING" IS NOT SOMETHING THE HELPLINE CAN CHECK. It is listed under the HelpLine call's
"Ask for". It is not a call: take it out of the calls (as with what the person already has).

R3. THE PRINTED PLAN MUST STAND ON ITS OWN. On paper nobody can tap. Today every option after the first prints as a row
with no next step, and the closed lists print as bare headings ("What can be used together (1)"). (a) Every listed
option prints its HOW TO START under its name and gist; the first option prints in full, and so does any option the
visitor had opened. (b) "Also worth asking about", "What can be used together", "What will not pay" and the dispute row
print open. (c) "Set aside for now" is left off the printout. (d) Still four letter pages at most for families A, E
and I (print type may be smaller); the layout check holds it and checks that a printed option row carries its "How to
start".

R4. PLAIN WORDS in Supportive Living's limits: "HFS counts all excess resources toward the cost of care". Say what it
means for a family in ordinary words, keeping HFS's meaning exactly (savings above the uncounted amount are counted
toward the cost of care), or quote HFS and add the plain sentence.

R5. SIMPLE-FIRST.md: put your drafted text for section 7 and line 205 into the file in this pull request, so that one
approval covers the tool and its rules document. Nothing else in that file changes.

R6. EVIDENCE AND THE FIGURES TEST. "$70,244" in the dependent-care row is on the IRS page (I read it: "People who
generally make about $70,244 or less") but not in the evidence file, and the figures test does not read the also rows.
Add the sentence to the evidence file; extend the test so that a dollar figure in an also row must be listed for that
row (its official page and the words, in the data or the evidence table).

R7. 847-864-3721 (North Shore Senior Center's Caregiver Resource Center) could not be re-read on the centre's own site
today. Confirm it on the Department on Aging's own page that lists Caregiver Resource Centers (ilaging.illinois.gov).
If it cannot be read there today, the row says "ask the Senior HelpLine for your Caregiver Resource Center" and prints
no number.

## Done when

R1 to R7 are fixed; an independent reader has checked each changed sentence and read the PRINTED plan for families A
and C as a family holding only the paper; every suite, the gate, the browser walk and the layout check pass on the
final tree; the printed plans for A, C and E are on the state branch under ops/proposals/pay-plan-shots/round-3/; the
pull request's body says what changed; ops/operator/NEXT.md section 5 says "pay plan: round 2 fixed, ready for the
supervising session".
