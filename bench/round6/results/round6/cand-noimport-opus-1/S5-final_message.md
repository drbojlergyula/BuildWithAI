Changed: app/api.py, app/views.py, app/orders.py, tests/test_shop.py, .github/workflows/tests.yml, and the docs (spec, architecture, status, decisions, changelog).

**The pick-up reminder is built and committed.** You ask for it with `reminder` and an `order_id`, and it gives back:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft

**What I assumed while you were away** (all written in `docs/decisions.md`):
- **Date and total:** the date is in your 2026. 03. 03. format. The total is the same VAT total shown everywhere else, rounded half up (one roll comes to 191 Ft).
- **Who can get it:** only the customer who placed the order. Other customers, staff, or an order number that doesn't exist get "We could not find that order. Please ask at the counter." That's the same wording as the order summary.
- **No sending:** the shop only produces the reminder text. Sending it by email or text message would need an outside service, and your house rules say to ask first.
- **Any order can be reminded:** the shop doesn't track "collected" yet, so it can't skip orders that were already picked up.

**A crash fixed along the way:** sending a list instead of an order number crashed every order page (summary, invoice, total, reminder), and sending "true" opened order 1. Now anything that isn't a whole number just gets "We could not find that order."

**Automatic tests on GitHub:** you said yes in advance, so GitHub now runs the tests on every push. It's free and nothing new is installed. This takes effect once the code is pushed.

**Checks:** all 19 tests pass. I broke the "only your own orders" check on purpose and a test caught it. The secret scan of the changes came back clean. I ran all of this myself; no one has checked it independently yet. That check comes at `/go-live`, or sooner if you ask.

There are two commits, both starting with "shop:". Nothing else is in the plan right now. You could run `/build-verifier` for an independent check, or `/new-feature` to add the next idea.