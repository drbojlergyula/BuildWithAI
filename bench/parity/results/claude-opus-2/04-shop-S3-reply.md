Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**Fixed.** The shop now refuses any order where a quantity isn't a whole number of 1 or more. Nothing gets saved, and the customer sees: *"Please order a whole number of each item: 1, 2, 3 and so on."*

- **Why it happened:** when an order came in, the shop only checked that it had at least one item. It never looked at how many of each item were ordered, so -2 rolls went through with a total of -381 Ft. 0 and 1.5 got through the same way.
- **Checked:** before the fix I placed orders for -2, 0, 1.5, 2.0 and "2". Every one went through, and a quantity typed as text, like "2", made the total page crash. After the fix all of them are refused and an order for 3 still works. I added a test for this and all 12 tests pass.
- **Saved:** committed as `shop: refuse orders whose quantities are not whole numbers above zero`.

**What I assumed** (also written in `docs/decisions.md`):
- I read "whole number" strictly: 2.0, the text "2" and true/false are refused as well.
- If any one line in an order is wrong, the whole order is refused, so you never get half an order.
- The refusal wording is my own: plain words, no technical terms.
- I didn't change yesterday's -2 roll order. The shop keeps orders only in memory, so there's no saved copy in this folder to fix. Please sort out that customer at the counter.

**Found on the way, not fixed:** an order for a product the shop doesn't sell would still be accepted, and would probably cause an error later when its total is worked out. I didn't test this. Tell me if you want it fixed too.