Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`, `docs/architecture.md`

The pick-up reminder is built and committed (`6e44633`, "shop: a customer can get a pick-up reminder for one of their own orders").

Action `reminder` takes `order_id` and returns, for example:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2451 Ft

All 20 tests pass, and I ran the real flow by hand. This is my own check; no independent check has been run.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Who gets it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter."
- **Refusals:** every one ends with "Please ask at the counter.", like the summary and the receipt.
- **Nothing is sent:** the action only produces the text for the website to show. Sending by e-mail or SMS would need an outside service, which your house rules say to ask about first.
- **Any order gets a reminder:** the shop does not yet record that an order was collected, so an order that was already picked up would still get one.

Nothing else is planned yet.