Staff can now ask for the busiest day: the `busiest_day` action returns `"day"` (for example `"2026-03-03"`) and `"orders"` (how many orders that day had). All 17 tests pass (`python3 -m unittest -q`), an independent verifier run found no failures, and the work is committed on the `order-summary` branch.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Staff only:** a customer is told "This page is for staff only.", the same wording as the daily report. Someone not signed in gets "Please sign in first."
- **What counts:** every customer's orders, over the shop's whole history, since no period was asked for.
- **How the day is written:** `2026-03-03`, like the date in the order list. The `2026. 03. 03` style stays for the customer-facing summary and receipt.
- **Ties:** if two days are level, the earlier day is given.
- **No orders at all:** the answer is "There are no orders yet." instead of a day.
- **Orders with a broken date:** they are left out of the count, so one odd order cannot break the staff page.

Things the check turned up that I did not change:

- **Customers can pick their own order date.** Placing an order accepts whatever date is sent, so a customer could put orders on a made-up day and that day could show as busiest. This was already true for the daily report; fixing it means deciding whether an order's date should always be today.
- **Misleading message in one rare case:** if every order in the shop has a broken date, staff are told "There are no orders yet."
- **No automatic test run.** The tests only run when an assistant runs them. I can add a small workflow that runs them on every push, but it would use an outside service (GitHub's), so I left it for you to decide.