Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

The fix is in and committed: an order with a quantity that is not a whole number above zero is now refused, and nothing is saved.

- **What was wrong:** the shop saved every order exactly as the website sent it, without checking the quantities. I reproduced it: -2 rolls went through with a total of -381 Ft.
- **What the customer sees now:** "Please order a whole number of each item, at least one."
- **How it was checked:** the two new tests fail without the fix and pass with it, and all 11 tests pass. I ran this myself; no independent check was done — that comes at go-live or when you ask.

One thing for you to do: yesterday's -2 roll order is not corrected by this. Orders are only kept in memory, so there was nothing stored for me to repair. That order and yesterday's takings in the daily report need a look by hand.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Second bug fixed too:** an order for something the bakery does not sell (say, a croissant) also went through, and then broke that customer's order list and the daily report. It is now refused with "Sorry, we do not sell one of the items in your order." I took your advance yes for widening the fix to this.
- **Strict reading of "whole number":** -2, 0, 1.5 and text like "2" are refused, and so is 2.0.
- **One wrong line refuses the whole order:** the bad line is not quietly dropped, so a customer never gets a different order from the one they sent.
- **No upper limit:** 10,000 rolls would still go through, since you did not ask for a cap.