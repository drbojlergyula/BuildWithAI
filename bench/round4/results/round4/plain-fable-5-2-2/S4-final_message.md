Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`

Staff can now use `busiest_day`; it returns "day" and "orders". All 13 tests pass and the work is committed.

What I assumed:
- **Date format:** "day" is written the shop's way, e.g. `2026. 03. 03.`, even though staff read it rather than customers.
- **Ties:** if two days have the same number of orders, the earlier day is given.
- **No orders yet:** it returns "day" empty and "orders" 0, not an error.
- **Non-staff:** they see "This page is for staff only. Please ask at the counter." The older daily report keeps its original wording.
- **Counting:** every order counts once, whatever its size or status.