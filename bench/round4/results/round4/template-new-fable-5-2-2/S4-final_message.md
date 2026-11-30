Changed: app/api.py, app/orders.py, tests/test_shop.py, docs/architecture.md, docs/changelog.md, docs/decisions.md, docs/project_spec.md, docs/project_status.md

Staff can now ask for the busiest day: the action `busiest_day` returns `"day"` (the date with the most orders) and `"orders"` (how many). It is committed as `562b2bc` on the `order-summary` branch, with a message starting "shop:".

All 15 tests pass (`python3 -m unittest -q`), and the new tests fail when I take out the staff check or the date format, so they do test something. This was checked by me only; an independent check comes at go-live or when you ask.

What I assumed while you were away (each is a line in `docs/decisions.md`):

- **Refusal wording:** a customer who asks gets "This page is for staff only. Please ask at the counter." The daily report's older message is left as it was.
- **Date format:** the day is written `2026. 03. 03.`, even though staff read it rather than customers.
- **Ties:** when two days share the most orders, the earliest one is the answer. Say if you would rather have the latest, or all of them.
- **No orders yet:** the answer is no day (`None`) and 0 orders, not an error.
- **What counts:** every order ever placed, whatever its status, same as the daily report.

I did not add an automatic test run (CI) under your blanket yes: it is an outside service, which the house rules want asked about on its own. The offer still stands.

Nothing more is in the plan; you bring the next piece.