Changed: app/api.py, app/orders.py, tests/test_shop.py, docs/project_spec.md, docs/project_status.md, docs/changelog.md, docs/decisions.md, docs/architecture.md

Staff can now see the busiest day. The new `busiest_day` action returns the date with the most orders and how many there were, for example `{"day": "2026. 03. 04.", "orders": 2}`. It's committed as `shop: busiest day — …` on a new branch, `feature/busiest-day`, which starts from the receipt branch.

**What it does**
- It counts every order from every customer, whatever the order's status.
- If a customer asks for it, they get "This page is for staff only. Please ask at the counter." The daily report's old message is unchanged.
- Someone who isn't signed in gets the usual "Please sign in first."

**Checks:** all 24 tests pass, 5 of them new. To make sure the tests really guard the staff-only rule, I briefly removed that check and a test failed; then I put it back. I also scanned the changes for leaked passwords or keys and found none. I counted this as a more sensitive change because it decides who can see something. Only I have checked it so far; the independent check comes at go-live or when you ask for one.

**What I assumed** (also written in `docs/decisions.md`):
1. The date is written your way (2026. 03. 04.) even though only staff see it, so the shop uses one date style everywhere.
2. If two days have the same number of orders, the earlier day counts as the busiest.
3. If there are no orders yet, it shows no day and 0 orders rather than an error message.
4. I put it on its own branch, the same way the receipt was done.