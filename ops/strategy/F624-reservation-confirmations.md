# F624: What reservation services tell a diner after booking

## Sources opened, 4 Dec 2026
- support.google.com/maps/answer/6039495 (Reserve with Google, which books OpenTable and others; curl, read): "After you complete your booking, you'll receive a confirmation email with your booking details." For a request: "you'll get another email either confirming or declining your booking request. Important: Your reservation or appointment isn't finalized until you receive confirmation email of your booking".
- OpenTable help centre (help.opentable.com) answered only its script shell; Resy help centre did not connect. Third-party summaries from a web search were not used.
- Our thank-you text: app.js on main, lines 1133-1146 (raw.githubusercontent.com, read).

## Compared
| Reservation services | Our after-request screen |
|---|---|
| Says whether the booking is final | Yes, plainly: "This does not schedule an appointment ... and does not guarantee a tour." |
| Gives a record | Yes: time recorded and a reference number, "Keep the reference number above for your records." |
| Says who answers | Yes: Joseph reads every inquiry; Westminster Place decides whether and when to contact. |
| Says when | No. Same gap as L02 and F622. |
| Sends an email copy | No. Adding one changes what the form sends and how the site uses an address, which the worker never changes or proposes. |

## Verdict: drop
Nothing new to apply. Our screen already says as plainly as Google does that the request is not a booking and gives a record. The one real gap ("when") is already held under F622 (watch) and L02 and needs Joseph's own reply-time promise. An emailed receipt would change the tour form's behaviour: not proposed.
