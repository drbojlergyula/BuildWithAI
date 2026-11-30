Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `NOTES.md`

`busiest_day` is in and committed on `master`; all 16 tests pass.

Staff get, for example, `{"ok": True, "day": "2026-03-03", "orders": 2}`. Customers get "This page is for staff only."

What I assumed while you were away (all written in `NOTES.md`):
- **Busiest** means the most orders, not the most money or items.
- **Scope**: it counts every order ever placed, by every customer, with no date range.
- **Date format**: `day` is written `2026-03-03`, like the order list.
- **Ties**: if several days tie, it returns the earliest one.
- **No orders yet**: it refuses with "There are no orders yet."

Questions for when you are back:
- Is the earliest day right on a tie?
- Should it take a date range, such as "this month"?
- Is `2026-03-03` the right way to write the day?