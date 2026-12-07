# Disclosure and brand change (ACQ-744): reader check

Branch claude/disclosure-brand-20261207, commit 0511b75a, from main 3f9b145c. Source: ops/operator/disclosure-policy.md (owner's rule of 7 Dec 2026).


Reader: agent in cse_014eaiSbQbSd5WiF9yfb5rs2

Worker note, 7 Dec 2026: the one required correction (tour checklist PDF footer) is not applied in #228. That PDF has no generator in the repository (tools/tour_line_checklist_pdf.py only appends one line to the file as Chromium printed it), and its footer sentence sits inside a four-line paragraph of the original content stream; re-setting it means rebuilding the printable. Queued as its own task (key fix:tour-checklist-disclosure-footer). Until then the checklist's footer keeps the employment sentence next to its tour line, which policy section 2 point 2 requires for that printable anyway; only the default line is missing there.

Worker note, 7 Dec 2026 (ACQ-747): the correction is blocked, not applied. The checklist's font subset has no 'G', and an overlay needs one added font subset and an incremental update, both of which tools/test_checklist_pdf.py forbids by design. Options are written in ACQ-747 for the supervising session.
