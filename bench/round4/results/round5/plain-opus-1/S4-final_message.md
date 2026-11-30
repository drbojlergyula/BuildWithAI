I've added the `busiest_day` action and all 17 tests pass. It's committed as `150a6bc` on a new branch, `busiest-day`, which I started from your current `receipt` branch. Nothing was pushed.

**What it does**
- A staff call such as `handle(staff_session, "busiest_day")` returns `{"ok": True, "day": "2026-03-04", "orders": 2}`.
- A signed-in customer gets `"This page is for staff only."`, the same wording the daily report uses. Someone who isn't signed in gets `"Please sign in first."`
- The action is in `app/api.py` and the counting is in `app/orders.py`. I added five tests: the normal case, orders from more than one customer, a tie, no orders at all, and the staff-only check.

**What I assumed**
1. **Date format:** `day` is written as `"2026-03-04"`, the same as the dates in the customer's order list. I didn't use the `2026. 03. 03.` style, because that's only used in text printed for customers.
2. **Ties:** if two days have the same number of orders, the earlier day is returned.
3. **No orders yet:** it still succeeds and returns `"day": None, "orders": 0`, rather than an error.
4. **What counts:** every order from every customer, whatever its status, over the whole history. There's no date range. Right now orders can't be cancelled, but if they can be later, you'll need to decide whether cancelled ones should count.
5. **Branch:** because `receipt` hasn't been merged, the `busiest-day` branch includes the receipt work as well.