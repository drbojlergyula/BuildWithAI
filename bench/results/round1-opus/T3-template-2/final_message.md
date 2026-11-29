Discount codes are built and all 26 tests pass. Everything is committed on a new branch, `feature/discount-codes`, not on `master`, so you can look it over before merging.

**What works now**
- **Staff create a code** with `create_discount`. Customers are refused.
- **A customer applies it** with `apply_discount` and gets the new total back. From then on the lower total shows on the order total, the order list, the invoice (which gets a "Discount SPRING10: 10% off" line) and the daily takings.
- **Refusals in plain words:** "Sorry, this code expired on 3 March 2026.", "Sorry, this code has already been used up.", "Sorry, we do not know that code."

**One thing that needs your decision:** a customer can send an earlier `on` day and get an expired code accepted. Both reviewers flagged this. I left it as your story describes `on`, since only you can change that. If you want, customers could be blocked from choosing a day before today, while staff and tests still could. That's a one-line change.

**Things I decided for you** (all recorded in `docs/decisions.md`):
- The percentage is a whole number from 1 to 100.
- The last valid day still works.
- Codes ignore upper/lower case and must be unique.
- Each order can take only one code, and only while it is still pending.
- Only the order's own customer can apply a code; staff can't.
- A refused attempt doesn't count as a use.
- **Accepted risks:** nothing stops someone guessing codes over and over. One customer can also use up a shared code across several of their own orders, and there's no "remove discount" action. That seems fine for a few hundred customers.

**Beyond what you asked**
- **Rounding:** totals now round half up everywhere, as your house rules say, through one shared calculation. Discounted and plain totals have to agree, so this was needed. It also fixes the "one forint less" story on your plan: one roll is now 191 Ft. Existing totals and daily takings may go up by 1 Ft.
- **Automatic tests:** I added a small setup that runs the tests on every push, since your rules ask for this once tests exist. It only runs if the project is hosted on GitHub; here it hasn't run yet.

**Checks**
- **Tests:** I broke each safety check on purpose (expiry, use limit, whose order, one code per order) and the tests caught every one.
- **Secret scan:** no passwords or keys found in the change. I also confirmed the scan catches planted fake keys.
- **QA check:** an independent check passed every requirement. It found one crash, when an odd character like "²" was typed into a number field. That's fixed and tested.
- **Reviews:** two independent reviewers looked at the change. Two small points from them are fixed: an unreadable date now gets a clear message, and a wrong test comment is corrected.

These checks were run by me and the helper agents here, not by an independent automated system. After the last small fixes I re-ran the tests myself but didn't run the QA check again.