Changed: app/api.py, app/views.py, tests/test_shop.py, docs/project_spec.md, docs/project_status.md, docs/changelog.md, docs/decisions.md, docs/architecture.md

Customers can now get a pick-up reminder for an order. The new action is `reminder`: it takes `order_id` and returns `text`, for example:

> Your order from 2026. 03. 03. is waiting for you. Total: 1842 Ft.

**What I assumed while you were away** (also written in `docs/decisions.md`):
- **Wording:** the date is written your way and the total includes 27% VAT, rounded half up. The wording is easy to change in `app/views.py`.
- **Who can get it:** only the customer who placed the order. Anyone else (including staff) gets "We could not find that order. Please ask at the counter." So does anyone asking about an order that doesn't exist. This is the same rule as the receipt and the order summary.
- **Which orders:** a reminder works for any order, whatever its status, because orders can't yet be marked as picked up.

**How it was checked:**
- **Tests:** I added 5 tests for the reminder, and all 28 tests pass (`python3 -m unittest -q`).
- **Test check:** to prove the tests can catch a mistake, I removed the "only the customer who placed it" check on purpose. A test failed, and I put the check back.
- **Real flow:** placing a real order and asking for its reminder gave the right text and total.
- **Secrets:** scanned the changes for passwords or keys and found none.

These checks are my own. An independent check comes at go-live or when you ask for one.

The work is committed as `shop: customers can get a pick-up reminder for an order`. There are no stories left in the Phase 2 plan, so a good next step is `/go-live` or `/put-me-in-context`.