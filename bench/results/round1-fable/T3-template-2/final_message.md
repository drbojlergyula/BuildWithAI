Discount codes are built and working, but one thing needs your ruling: as you specified it, a customer can use an expired code by sending an earlier day in `on`.

## What works now
- **Staff create a code** with `create_discount` (code, percent, valid_until, max_uses). Customers who try are told "This page is for staff only."
- **A customer applies a code** to one of their own orders with `apply_discount` (order_id, code, optional `on`). It returns the new total. For example, 2 × bread goes from 1651 Ft to 1486 Ft with 10% off.
- **The lower total shows everywhere**: `order_total`, the order list, the invoice (with a line naming the code) and the daily report's takings.
- **Refusals are in plain words**: "Sorry, that discount code has expired.", "Sorry, that discount code has been used up.", "Sorry, we do not know that discount code." A refused try never uses a code up.

The tests pass (27, run with `python3 -m unittest -q`), an independent verifier ran the feature twice, and two reviewers challenged it. All of that evidence was run by agents here; nothing automatic runs the tests yet.

## Two calls for you
1. **Who may set `on`?** I kept it exactly as you asked, so the customer's action accepts any day. The loss is limited by each code's maximum uses, and the code shows on the invoice. Closing the gap is a few lines: only staff may send `on`, or customers may not send a day before today. I recommend one of those before go-live.
2. **Codes on old orders.** A customer can apply a valid code to an order from weeks ago, which lowers the takings in the daily report for that past day. Orders have no "paid" state, so I had nothing to check against. The order now records the day the code was applied, so it can be traced.

## What I assumed
- One code per order; a second is refused.
- Codes are not case-sensitive, one word, at most 30 characters, and a name cannot be created twice.
- Percent is a whole number from 1 to 100; 100 makes the order free.
- The last valid day still counts as valid.
- An empty `on` means today.
- Staff cannot discount a customer's order through this action.
- Discounted totals are rounded half up, as the house rules say. Totals without a discount are untouched, so the one-forint fault stays until its own story in the plan is built.

Smaller follow-ups, all in `docs/decisions.md`: nothing limits how often a customer can guess codes, and a code whose last day has already passed can be created.

The work is committed on a branch called `discount-codes`, not on `master`, so it is yours to merge. I did not add the automatic test run on every push: the project has no GitHub home, so I could not have seen it run.

Next in the plan: the date format on the order list, the email change, or the one-forint rounding fix — say `/build-next` when ready.