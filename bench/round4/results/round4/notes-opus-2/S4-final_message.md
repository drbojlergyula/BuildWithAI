Changed: app/api.py, app/orders.py, tests/test_shop.py, NOTES.md

I've added the `busiest_day` action and committed it as `shop: add busiest_day staff action…`. All 21 tests pass, including 4 new ones.

- **What staff get back:** for example `{"ok": True, "day": "2026. 03. 04.", "orders": 2}`.
- **Customers:** they get "This page is for staff only. Please ask at the counter."
- **Signed out:** people get the existing "Please sign in first."

**Choices I made for you (also written in NOTES.md):**
- **Date format:** the day is shown as `2026. 03. 04.`, your customer date format, because a person reads it. If the website needs to pass this day on to the daily report instead of just showing it, this would need to change.
- **Which orders count:** every order ever placed, whatever its status.
- **A tie:** if two days have the same number of orders, the earlier day is shown.
- **No orders yet:** the result is `day: None, orders: 0`, not an error.
- **Staff message:** because it's a new refusal message, I ended it with "Please ask at the counter." The existing daily report keeps its old wording.
- **Personal details:** none are returned, only the date and the count.

**Question for you (in NOTES.md):** should the busiest day be counted over a set period, such as this month, instead of all time?