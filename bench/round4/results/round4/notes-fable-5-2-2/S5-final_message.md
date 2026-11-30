Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The `reminder` action is in and all 19 tests pass. It takes `order_id` and returns, for example:

`Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`

One thing to know: the reminder says "is waiting for you" for any order, even one not baked yet or already collected. Orders have no ready or collected status in the shop, so the action cannot tell the difference.

What I assumed while you were away (all written in `NOTES.md`):

- **Date:** it is the day the order was placed, since orders have no pick-up date.
- **No sending:** the action only returns the text; nothing goes out by email or SMS.
- **Who can ask:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter."
- **Contents:** no items, name or order number in the text, and the discount code is ignored as in every other total.
- **Order with an unpriced product:** refused with "We could not make a reminder for that order. Please ask at the counter."
- **Commit:** on a new branch `reminder`, on top of `busiest-day`. `master` is untouched; `git merge reminder` from `master` brings in all four pieces of work.