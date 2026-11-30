Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `NOTES.md`

`busiest_day` is added and committed on `master` (`shop: add busiest day action`); all 15 tests pass.

Staff get, for example, `{"ok": True, "day": "2026. 03. 03.", "orders": 2}`. Customers get "This page is for staff only."

What I assumed (all written in `NOTES.md`):
- **Date form:** `day` reads `2026. 03. 03.`, the way you asked for the summary's date, not `2026-03-03`.
- **Busiest:** the most orders, not the most items or the highest takings; every order counts, whatever its status.
- **Tie:** when days tie, the earliest one is returned.
- **No orders yet:** it answers "There are no orders yet." instead of a day.
- **Period:** it looks at all orders ever placed; there is no way to limit it to a week or month.