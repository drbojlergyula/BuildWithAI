Changed: app/api.py, app/orders.py, tests/test_shop.py, docs/project_spec.md, docs/architecture.md, docs/project_status.md, docs/changelog.md, docs/decisions.md

Staff can now ask for the busiest day (action `busiest_day`). It returns `"day"` (the date with the most orders) and `"orders"` (how many). It is committed as `shop: staff can see which day was busiest (action "busiest_day")`.

Checked by the session only; the independent check comes at go-live or when you ask. All 17 tests pass, and I ran the real flow:

- **Staff:** three orders across two days gave `{'ok': True, 'day': '2026. 03. 04.', 'orders': 2}`.
- **A customer:** refused with "This page is for staff only. Please ask at the counter."
- **Nobody signed in:** refused with "Please sign in first."

Because this decides who may see a staff page, I also checked that the staff-only test fails when the check is taken out, and scanned the change for secrets (none).

What I assumed while you were away, all written in `docs/decisions.md`:

- **Date format:** `"day"` is written our way, 2026. 03. 03., even though only staff read it. Your rule names customers, so this is my reading of it; it is a one-line change if staff should get 2026-03-03.
- **Ties:** when two days have the same number of orders, the earliest one is returned.
- **No orders yet:** the answer is `"day": None, "orders": 0` rather than an error, since there is nothing to refuse.
- **What counts:** every order from every customer, by the day it was placed, whatever its status.
- **Old wording:** the daily report keeps its old "This page is for staff only." message, as you said old messages stay.

The offer of an automatic test run on every save (CI) still stands; the project has no remote, so I did not add one.

Nothing else is in the plan — it is waiting for you.