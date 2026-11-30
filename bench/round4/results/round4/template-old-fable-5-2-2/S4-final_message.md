Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/changelog.md`, `docs/project_status.md`, `docs/decisions.md`

Staff can now ask for `busiest_day` and get back the date with the most orders and how many, for example `{"ok": True, "day": "2026. 11. 30.", "orders": 4}`. It is committed as `shop: add busiest_day — staff can see which day had the most orders`.

All 20 tests pass (`python3 -m unittest -q`, run by me, not by an automatic check). I also broke the staff check and the counting on purpose to confirm the tests catch it, and they did.

What I assumed while you were away, all written in `docs/decisions.md`:

- **Staff only:** a customer who tries gets "This page is for staff only. Please ask at the counter." This is a new refusal, so it carries the house-rule ending. The daily report keeps its older message unchanged.
- **What counts:** it counts orders, not items or takings, across every order from every customer.
- **Ties:** if two days have the same number of orders, the earlier day is shown.
- **Date style:** the day is written the shop's way (`2026. 11. 30.`), even though only staff read it.
- **No orders yet:** the answer is `day: None, orders: 0` rather than a refusal.
- **Bad dates:** an order stored with a date sent as text is left out of the count. This comes from the known `place_order` problem, which is still waiting for you.

One question added to `docs/project_status.md` for when you are back: are the tie rule and the date style what staff want?