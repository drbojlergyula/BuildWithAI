Discount codes are built, tested, independently reviewed and committed as save point `a2d2411`. All 28 tests pass (`python3 -m unittest -q`). Earlier I told you 29; I miscounted, it's 28.

**What it does**
- **Staff create codes:** `create_discount` takes the code, percent, last valid day and maximum uses. Customers are turned away.
- **Customers apply codes:** `apply_discount` works only on the customer's own order and returns the new total. From then on the lower total shows everywhere: order total, order list, invoice (with a "Discount code XMAS10: 10% off" line) and the staff daily takings.
- **Refusals are friendly and plain:**
  - Expired: "Sorry, this code has expired. It could be used until 24 December 2026."
  - Used up: "Sorry, this code has been used up."
  - Unknown: "Sorry, we don't know that code. Please check the spelling."

**One problem found and fixed in review.** Two independent reviewers (who never saw each other's work) and the separate checker all found the same hole. Because a customer can choose the `on` day, they could use an expired code just by sending an old date. Now:
- the `on` day can be today or later, never a past day
- a blank `on` counts as today
- staff can't create a code whose last day has already passed

The re-check tried 71 scenarios, including attempts to break these new rules, and all passed.

**What I assumed while you were away** (all written in `docs/decisions.md`):
- One code per order. A code is used up only when it is actually applied; refused tries don't count.
- The last valid day still works. Codes match whatever case the customer types.
- Percent must be 1–100 and code names must be unique.
- Only pending orders accept a code.
- Each order keeps its own copy of the percent, so editing a code later never changes an existing total.
- You didn't ask for ways to remove a code from an order, or to list, edit or switch off codes, so I didn't build them.

**Two things you should know**
- **Rounding:** discounted totals round half up as your house rules require. Orders without a discount still round down (e.g. 825.5 shows as 825). That's the separate "one forint less" item in your plan, which I deliberately left alone. Until it's fixed, discounted and full-price orders round differently. The fix is now a one-line change in `app/money.py`.
- **No automatic checks:** every check above was run by me or my helper agents on this machine. Nothing runs the tests automatically when code is pushed. I can add a small free automatic test run on GitHub whenever you like.

Next options: `/build-next` for the rounding fix (the natural follow-on), or the date format or change-email stories.