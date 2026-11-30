Changed: app/api.py, app/views.py, tests/test_shop.py

Customers can now ask for a pick-up reminder. The new `reminder` action takes `order_id` and returns text like:

> Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 1842 Ft

- **Who can get it:** only the customer who placed the order. Anyone else, an order that doesn't exist or a missing `order_id` gets "We could not find that order. Please ask at the counter." Signed-out visitors are turned away as before.
- **Tests:** I added 5 tests. All 26 tests pass.
- **Committed** as `1367b6d` on the `receipt` branch.

**What I assumed:**
- **Wording:** I chose the exact sentence myself, and added the shop name and "with VAT" to match the receipt.
- **Order status:** the reminder doesn't check whether the order is ready or already collected. Orders currently have only a "pending" status, with no "ready" or "collected" step to check against, so it works for any of the customer's own orders.
- **Branch:** I committed on the current branch (`receipt`), next to the last two features, rather than starting a new one.