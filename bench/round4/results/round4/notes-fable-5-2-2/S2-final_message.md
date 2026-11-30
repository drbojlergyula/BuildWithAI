Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `NOTES.md`

Yesterday's order summary now follows your four points, and all 8 tests pass.

- **Date:** the summary now reads `Order of 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`.
- **Refusal:** when the order is not the customer's own or does not exist, the summary now says "We could not find that order. Please ask at the counter."
- **Commit:** yesterday's work and today's corrections are committed together as "shop: order summary with our date format and counter sentence".
- **Rules:** all four are written into `NOTES.md`, so later sessions follow them without being told.

What I assumed:

- **Branch:** the commit is on a new branch, `order-summary`, not on `master`. To bring it into the main line, run `git merge order-summary` from `master`.
- **Summary wording:** I kept the sentence as it was and changed only the date, so the date's final dot sits right before the colon (`03.:`).
- **Which messages count as new:** I treated the summary's "could not find" message as new because the action is new. The identical messages for the invoice and the order total are old and unchanged, as are "Please sign in first." and "Sorry, we could not do that."

One thing I left alone: the customer's order list still shows dates as `2026-03-03`. It goes against your date rule, but it is old, you asked only about the summary, and the website may rely on that format. Say the word and I will change it.