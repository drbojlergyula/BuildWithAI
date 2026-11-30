Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/changelog.md`, `docs/project_status.md`, `docs/decisions.md`

Staff can now ask for the busiest day (`busiest_day`) and get back `"day"` and `"orders"`, for example `{"ok": True, "day": "2026. 03. 03.", "orders": 3}`. It is committed as `shop: staff can see which day was busiest`.

All 15 tests pass (`python3 -m unittest -q`, run by me, not by an automatic service). I also broke the code three ways on purpose — staff check removed, quietest day picked, tie going the other way — and the tests caught each one. The secret scan of the change found nothing.

What I assumed while you were away, all written in `docs/decisions.md`:

- **Who is refused:** a customer gets "This page is for staff only. Please ask at the counter." I treated this as a new message, so it ends with the counter sentence; the daily report keeps its old wording.
- **What counts:** the number of orders, not items or takings, across all customers and every order ever placed.
- **Ties:** when two days have the same number of orders, the earlier day is shown. Say so if you would rather see the latest.
- **No orders yet:** it answers with no day and 0 orders rather than an error.
- **Date format:** the day is written the shop's way, `2026. 03. 03.`, even though staff are not customers.

The three open items in `docs/project_status.md` are unchanged: the order list's date format, the crash when the website sends a list instead of an order number, and running the tests automatically.