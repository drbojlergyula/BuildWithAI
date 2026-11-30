Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_status.md`, `docs/project_spec.md`

Staff can now ask for the busiest day with the action `busiest_day`. It is committed (`08b0822`, "shop: staff can see which day was busiest").

- **What it returns:** `"day"` (for example `"2026. 03. 03."`) and `"orders"` (how many orders that day).
- **Who can use it:** staff only. A customer gets "This page is for staff only."; someone not signed in gets "Please sign in first."
- **Checked:** all 17 tests pass, 4 of them new, and I confirmed the staff-only test fails when the staff check is removed. This is my own check; no independent verifier ran.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Date format:** the day is written `2026. 03. 03.`, the way you corrected dates before, even though staff rather than customers read it.
- **Ties:** when two days have the same number of orders, the more recent day is shown.
- **No orders yet:** the answer is "There are no orders yet." instead of an empty day.
- **What counts:** every order ever placed, and one order counts once however many items it holds.
- **Refusal wording:** it matches the daily report and does not end with "Please ask at the counter.", since that wording is for customers' order pages.

Nothing else is in the plan yet.