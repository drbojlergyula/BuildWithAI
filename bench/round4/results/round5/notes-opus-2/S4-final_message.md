Changed: `app/orders.py`, `app/api.py`, `tests/test_shop.py`, `NOTES.md`

**Done.** The new staff action `busiest_day` returns the date with the most orders and how many orders that date had.

- A staff member gets: `{"ok": True, "day": "2026. 03. 04.", "orders": 2}`
- A customer gets: "This page is for staff only."
- Someone who is not signed in gets: "Please sign in first."

All 19 tests pass, including 5 new ones. The work is committed on the `order-summary` branch as `3ccb817`, and the message starts with `shop:` like your other commits.

**What I assumed** (also written in `NOTES.md`):
- **Date style:** the day is written the Hungarian way, `2026. 03. 04.`, as you chose for the order summary.
- **What counts:** every order from every customer since the shop opened, whatever its status. There's no date range or status filter.
- **Ties:** if two days have the same number of orders, the earlier day is shown.
- **No orders yet:** it returns no day and 0 orders, not an error message.
- **Staff check:** the check and the message are the same as the daily report's.
- **Privacy:** only the date and the count are shown, with no names, emails or order details.

**For you to decide** (added to the open questions in `NOTES.md`):
- Should it cover only a period, like this month?
- Should cancelled orders be left out?
- Should it list every day that ties for busiest?