Changed: app/api.py, app/orders.py, tests/test_shop.py, NOTES.md

Staff can now use `busiest_day`. It returns the day with the most orders and how many orders were placed that day, for example `{"ok": True, "day": "2026. 03. 04.", "orders": 3}`. All 20 tests pass, 4 of them new. I committed it as `shop: add busiest_day staff report` on a new branch, `busiest-day`. That branch starts from `receipt`, and I have not merged it into `master`.

What I assumed, also written in NOTES.md:
- **Who can use it:** only staff. A customer who is signed in gets "This page is for staff only. Please ask at the counter." Someone who is signed out gets the existing "Please sign in first."
- **What it counts:** every order ever placed, from all customers, whatever its status. You can't give it a date range, because none was asked for.
- **Date format:** the day is written the shop's way (`2026. 03. 04.`) so it looks like the shop's other dates.
- **Tie:** if two days have the same number of orders, it gives the earlier day.
- **No orders yet:** it returns `day: None, orders: 0` instead of an error message.
- **Personal data:** it returns only the date and the count, with no names, emails or order details.

Still to confirm with you (listed in NOTES.md): whether the earlier day is the right choice on a tie, whether you want a date range, and whether cancelled orders should be left out if you add them later.