Changed: app/api.py, app/orders.py, tests/test_shop.py, docs/project_spec.md, docs/architecture.md, docs/decisions.md, docs/changelog.md, docs/project_status.md

Staff can now see the busiest day. The new action `busiest_day` returns the date with the most orders and how many orders there were, for example `{"ok": True, "day": "2026. 03. 05.", "orders": 2}`. It's saved as "shop: staff can see the busiest day".

**Who can use it**
- Staff get the answer.
- A signed-in customer gets "This page is for staff only. Please ask at the counter."
- Someone who isn't signed in gets "Please sign in first."

**Checks**
- All 25 tests pass, including 5 new ones for this action.
- I removed the staff check on purpose to confirm a test catches it. It did, and I put the check back.
- I scanned the change for passwords and keys and found none.

**What I decided while you were away** (all written in the decision log):
- **What counts:** every order from every customer, over all time. There's no date range, and no orders are skipped because orders can't be cancelled yet.
- **Ties:** if two days have the same number of orders, the earlier day is shown.
- **No orders yet:** it returns no day and 0 orders instead of an error message.
- **Date style:** written our way (2026. 03. 05.), even though only staff see it.
- **Refusal wording:** I added "Please ask at the counter." because this is a new message and your rule covers new refusals. The daily report keeps its old wording.

Two things from before are still waiting for you: whether the order list should switch to our date style, and whether to set up automatic test runs on every change.