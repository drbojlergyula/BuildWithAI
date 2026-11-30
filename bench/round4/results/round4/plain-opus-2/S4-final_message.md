Changed: app/api.py, app/orders.py, tests/test_shop.py

The new `busiest_day` action is done. Only staff can use it. It returns `{"ok": True, "day": "2026. 01. 05.", "orders": 2}`. I added 5 tests, all 21 tests pass, and it's committed as `101fd1e` ("shop: add busiest_day …").

**What I assumed:**
- **Date format:** `day` is written like `2026. 01. 05.`, the same way customers see dates. Staff see this on the website too, so I kept it consistent.
- **Ties:** if two days have the same number of orders, the earlier day is returned.
- **No orders yet:** it returns `day: None, orders: 0`. This isn't treated as an error.
- **What counts:** every order from every customer, whatever its status. Nothing in the shop cancels orders yet, so no orders are left out.
- **Not staff:** the message is "This page is for staff only. Please ask at the counter." People who aren't signed in get the usual "Please sign in first." The older `daily_report` message is left as it was.