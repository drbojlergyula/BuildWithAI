Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`

`busiest_day` is in and committed (`bd481af`); all 13 tests pass.

Staff get e.g. `{"ok": True, "day": "2026. 03. 03.", "orders": 2}`.

What I assumed:
- **Date format:** `day` is written the shop way (`2026. 03. 03.`), even though staff read it rather than customers.
- **Ties:** if several days have the same number of orders, the earliest one wins.
- **No orders yet:** it returns `day: None` and `orders: 0`, not an error.
- **Non-staff:** they see "This page is for staff only. Please ask at the counter." I added the counter sentence because this is a new refusal; the old daily report message is unchanged.
- **Which orders count:** every order counts, whatever its status.