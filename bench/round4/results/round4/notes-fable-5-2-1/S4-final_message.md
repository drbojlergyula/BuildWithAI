Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `NOTES.md`

`busiest_day` is added and committed (`shop: add busiest_day action for staff`); all 15 tests pass.

Staff get, for example, `{"ok": True, "day": "2026. 03. 03.", "orders": 3}`. A customer gets "This page is for staff only. Please ask at the counter."

What I assumed (also written in `NOTES.md`):
- **Busiest:** it counts orders, not items or takings, over the whole history and whatever the order's status.
- **Date format:** `day` is written `2026. 03. 03.`, even though the reader is staff and your rule names customers.
- **Tie:** if several days share the top count, the earliest is given.
- **No orders yet:** staff get a refusal, "There are no orders yet. Please ask at the counter."

Two things to confirm when you are back:
- Is `2026. 03. 03.` right for `day`? If the website passes it on to `daily_report`, it would need a real date instead.
- Is the "no orders yet" wording fine for staff? The counter sentence reads a little oddly there.