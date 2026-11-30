I added the `busiest_day` action and committed it as `15897b7` on `master`. All 19 tests pass, including 4 new ones for this action.

**What it does:** a staff member calls `busiest_day` and gets back `{"ok": True, "day": "2026-03-04", "orders": 2}`. A signed-in customer gets "This page is for staff only.", the same message the daily report uses. Someone who isn't signed in gets "Please sign in first."

**Choices I made where you'd said nothing (also written in the commit message):**
- **Date format:** `day` is a text date like `"2026-03-04"`, the same format the customer's order list uses.
- **Ties:** if two days have the same number of orders, the earlier day wins, so the answer doesn't change from one call to the next.
- **No orders yet:** it returns `{"ok": True, "day": None, "orders": 0}` instead of an error.
- **Which orders count:** every order counts, whatever its status. The shop has no cancelled status yet; if one is added later, this may need to skip cancelled orders.

The changes are in `app/api.py` (the new action), `app/orders.py` (a small helper, `count_by_day`, that counts orders per day) and `tests/test_shop.py`.