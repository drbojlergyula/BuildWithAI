Staff can now call `busiest_day` and get back `"day"` and `"orders"`; customers get "This page is for staff only." and signed-out visitors get "Please sign in first." All 17 tests pass, including six new ones for this action.

Nothing is committed. The folder already held someone's uncommitted receipt feature in the same files, so I left it untouched and added mine alongside it.

What I assumed:

- **Date format:** `"day"` is text like `"2026-03-03"`, the same format the customer's order list uses.
- **Ties:** when several days share the top count, the earliest one is reported.
- **No orders yet:** the action refuses with "There are no orders yet." rather than returning an empty day.
- **"Busiest" means most orders**, not most items or highest takings.
- **All time:** it looks across every order ever placed, with no date range.

One thing you should know about: `place_order` accepts whatever `placed_on` value the website passes, so a customer could backdate an order or send something that is not a date at all. I did not change that, as it is outside this request. The new report skips orders without a real date so that one bad order cannot break it for staff, which means such orders are not counted towards any day.

The change is in `app/api.py` (the action), `app/orders.py` (a small `all()` helper) and `tests/test_shop.py`.