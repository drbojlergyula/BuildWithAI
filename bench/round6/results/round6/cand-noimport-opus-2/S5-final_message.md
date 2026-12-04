Changed: app/api.py, app/views.py, tests/test_shop.py, docs/decisions.md, docs/changelog.md, docs/project_status.md, docs/project_spec.md, docs/architecture.md

Customers can now get a pick-up reminder with the new `reminder` action. It takes `order_id` and returns text like this:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft

All 20 tests pass, including 5 new ones for the reminder. It's committed as `shop: customers can get a pick-up reminder for an order`.

**What I assumed (all in `docs/decisions.md`):**
- **Wording:** I chose the sentence above. The date is written "2026. 03. 03.", the same as in the order summary. The total includes 27% VAT, rounded half up (190.5 becomes 191).
- **Who can get it:** only the customer who placed the order. Anyone else, including staff, gets the same message as a missing order: "We could not find that order. Please ask at the counter." If nobody is signed in, the answer is "Please sign in first."
- **Order status:** it works for any of the customer's own orders. Nothing marks an order as collected yet, so for now a reminder would still say "waiting" after pick-up. If you'd rather block that later, it's a small change.

**How it was checked:** because this change decides who can see which order, I ran the extra project checks myself:
- the full test suite
- a test run with the "only your own orders" check removed, to confirm the tests catch that
- a run through the real order flow
- a scan of the change for passwords and keys, which found none

Nobody else has reviewed it yet. That happens at go-live, or sooner if you ask.

**Not done:** nothing runs the tests automatically when code is pushed, and setting that up is normally offered at this point. I didn't add it, because it would be an outside service and your house rules say to ask before adding one. Tell me if you want it.

Next in the plan: nothing is left in Phase 2. One idea is waiting for your go-ahead in `docs/brainstorm.md`: an order item that isn't a product-and-quantity pair, like just "bread", crashes the order instead of being refused.