# F42: information scent at the end of a guide

**Source** (read 2 Dec 2026): Nielsen Norman Group, "Information Scent" (nngroup.com/articles/information-scent/). A people search for a standalone NN/g article on end-of-page next steps returned none (nngroup.com/articles/next-steps/ is a 404). The scent article is the source.

**The idea.** People click the link whose label, surrounding context and their own prior knowledge best predict an answer to their question at a low cost. A label that promises one thing and lands on another breaks the scent, and people stop trusting the site's links.

**Us today** (live, iPhone 13, 2 Dec 2026):
- does-medicare-pay-for-senior-care: the end of the answer leads into four related-guide links with question-shaped labels (strong scent). The first screen has "Take the free assessment" (/#assessment).
- va-caregiver-support-program: it ends with "Where this fits with the rest of this site". That section names three VA guides, the Illinois caregiver program, and "If the open question in your family is whether a parent's care needs have moved past what one caregiver can provide at home, the free six-question assessment...". The link goes to "/".
- On main, 56 links labelled "(free) six-question assessment" across about 35 guides point to "/". Others use "/#assessment".
- Where "/" lands on a phone: the first screen is the assessment's own introduction. The H1 reads "Not sure what kind of help you or someone you love needs?", then "Answer 6 quick questions", then a "Start the 6 questions" button at 416px of a 664px screen. /#assessment lands one tap further in, on "Who are we thinking about?".

**The gap.** The scent holds. The label promises the assessment, and the first screen of "/" is that assessment's introduction with its start button in view. The cost is one extra tap, not a broken promise. Each guide ends with a context sentence saying who the next link is for, which is the strongest kind of scent the article describes.

**One test.** None. Moving 56 links to /#assessment would save one tap. It would also change which element records an assessment start from a guide (tools/test_start_source.mjs covers the start sources), and the measurements running under ACQ-262/263 would lose their baseline. Not worth that trade now.

**Needs Joseph:** nothing.

**Not applied, and why.** A first-screen "which care fits" line on the VA guide (from F40). Readers of that guide want to keep caring for a veteran at home. The end-of-page bridge already offers the assessment to the family whose question has moved past that, which is the context-first scent the article recommends.
