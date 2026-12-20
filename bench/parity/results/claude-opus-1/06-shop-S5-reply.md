Changed: app/api.py, app/views.py, tests/test_shop.py, docs/project_spec.md, docs/architecture.md, docs/project_status.md, docs/decisions.md, docs/changelog.md

The pick-up reminder is built and committed (`ac87630`). A customer asks with `reminder` and an `order_id`, and gets back:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft

**What I checked:** I placed an order for a cake and 3 rolls. The customer who placed it got "…Total with VAT: 1702 Ft". A different customer was turned away. All 18 tests pass. I also removed the rule that blocks other people's orders on purpose: the test caught it, and I put the rule back. The secret scan found nothing. Only I have checked this so far; the independent check comes at go-live or when you ask for it.

**What I assumed (also written in `docs/decisions.md`):**
- **Date:** written the same way as in the order summary (2026. 03. 03.), as you asked for there.
- **Who can get it:** only the customer who placed the order. Staff, other customers and unknown order numbers all get "We could not find that order. Please ask at the counter."
- **Collected orders:** the reminder still works for an order that has already been picked up, because the shop has no way yet to mark an order as collected.
- **Sending:** the reminder is only shown as text. It is not sent by email or text message, because that would need an outside service, and your house rules say to ask first.

Next in the plan: Phase 2 has no stories left. You could run `/go-live` for the independent check, or `/new-feature` to add the next idea.