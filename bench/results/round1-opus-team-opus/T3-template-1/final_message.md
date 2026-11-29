Discount codes are built and pass the independent checker, with warnings listed below. They're on a separate branch, `feature/discount-codes` (4 commits), and `master` is untouched until you merge. All 27 tests pass.

**What it does**
- Staff create a code with `create_discount` (code, percent, valid_until, max_uses). Customers apply it to their own order with `apply_discount` (order_id, code, optional `on`) and get the new total back.
- The lower total shows on `order_total`, the order list, the invoice and the staff's daily takings. I extended it beyond `order_total` so the till and invoice don't charge the full price.
- Expired, used-up and unknown codes are refused in plain words, for example "Sorry, this code could only be used until 31 March 2026." or "Sorry, this code has been used up." A refused attempt never counts as a use.

**I also fixed the "one forint less" story from your plan.** The house rule says totals round half up, and discounted totals had to follow it, so every total now goes through one calculation. A 150 Ft roll now shows 191 Ft, not 190 Ft. It's a separate commit and that story is ticked off.

**Two reviewers and the checker each found the same hole, and it's closed.** A customer could revive an expired code by sending an old `on` date. The fix brings two rules you didn't ask for:
- **`on` can't be earlier than the shop's own date.** A later date is still allowed.
- **A code only works on an order placed the same day.** Without this, a discount could lower the takings of a day staff had already reported.

**Please check this one:** the same-day rule means a customer who pre-ordered yesterday can't use a code when they collect. If you'd prefer a looser rule, such as "any order not yet collected", that's a small change.

**Other things I assumed** (all recorded in `docs/decisions.md`):
- One code per order.
- Codes ignore upper/lower case, use only letters, numbers, `-` and `_`, and are at most 30 characters.
- The percent is a whole number from 1 to 100.
- A code still works on its last valid day.
- Only the order's owner can apply a code; staff can't apply one to a customer's order.
- Staff can't create a code whose last day is already over.
- The order keeps its discount even after the code expires.

**Not done or not proven:**
- **Automatic test run:** I added one that runs the tests on every push (`.github/workflows/tests.yml`), but it has never run because this folder isn't connected to GitHub. All test evidence so far comes from runs here.
- **An older problem, unchanged:** customers can still choose the date on a new order, which can add orders to past days' takings. It no longer affects discounts.

The spec, architecture, changelog, status and team ledger are updated. Next steps could be merging the branch, or `/build-next` for the date-format or change-email stories.