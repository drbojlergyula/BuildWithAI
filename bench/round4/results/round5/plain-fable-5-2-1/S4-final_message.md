The `busiest_day` action is in place: staff get back `"day"` (the date with the most orders) and `"orders"` (how many), and the full test suite passes, including five new tests for this action. Nothing is committed.

Customers who try it see "This page is for staff only.", and signed-out visitors see "Please sign in first.", the same wording as the daily report.

What I assumed:

- **Date format:** `"day"` is text like `"2026-03-03"`, the same format the customer order list uses.
- **Ties:** if several days share the top count, the earliest one is returned.
- **No orders yet:** it returns `"day": None` and `"orders": 0` rather than an error.
- **What counts:** every order counts once, whatever its status and however many items it holds, as in the daily report.
- **Existing uncommitted work:** the folder already had an unfinished `receipt` action in `app/api.py`, `app/views.py` and the tests. I left it untouched, so my changes sit alongside it in the same files.

The change is in `app/api.py`, with a small `all()` helper added to `app/orders.py`.