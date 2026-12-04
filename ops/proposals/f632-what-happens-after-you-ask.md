# Proposal for the supervising session: 'what happens after you ask' on /assisted-living-evanston/ (from F632)

Prepared by the ESCG worker, 4 Dec 2026 (cse_014eaiSaW2LqzV31H1P9GL7T). Not applied: it describes what happens to a family's request and how Westminster Place may follow up, which the worker may not change or propose on its own (ROLE AND LIMITS: tour form, privacy, how Westminster Place is presented). One yes/no line for the package.

# F632 apply: "What happens after you ask" (copy only, outside the form)

## Where
File: assisted-living-evanston/index.html (and its _dist copy via the normal build), inside `<div class="tour-cta">`, directly AFTER the existing `<p class="tour-cta__note">...Read the disclosure</a>.</p>` (line 93 on main 8bf3790) and BEFORE the closing `</div>`.
Not inside the form (the form lives in app.js planFormBlock on the home page and is not touched). Consent text, privacy text and form fields are unchanged.

## Proposed HTML
```html
      <p class="tour-cta__steps-h"><strong>What happens after you ask</strong></p>
      <ol class="tour-cta__steps">
        <li>You give your name, a phone number or email, and the kind of care you are looking at. Nothing about health.</li>
        <li>The person who runs this guide reads it himself.</li>
        <li>Only if you tick the permission box may he pass it to Westminster Place. They decide whether and when to get in touch.</li>
      </ol>
      <p class="tour-cta__note">Asking costs nothing and does not book anything.</p>
```

## Optional, only if Joseph commits to a time for his own step
Step 2 becomes: "The person who runs this guide reads it himself, usually within one working day."
(Use only the time he actually commits to. Say nothing about when Westminster Place responds.)

## CSS (styles.css, next to the existing .tour-cta rule near line 2719)
```css
.tour-cta__steps { margin: .25rem 0 .5rem 1.25rem; padding: 0; }
.tour-cta__steps li { margin: .15rem 0; }
```

## Check before shipping
- Wording matches the form and confirmation text in app.js (name, one way to reach you, interest; author reads it; passed on only with the tick; Westminster Place decides whether and when). It does.
- Runs under the conversion gate (PJ05) and the usual claim/citation checks; no new claims needing sources.
- Measure: plan-visit-form-view arrivals with ?tour=assisted per assisted-living page view; kill 4 Feb 2027 or 60 genuine page views, whichever is later.
