Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`, `docs/project_spec.md`, `docs/architecture.md`

Customers can now ask for a pick-up reminder with the `reminder` action and an `order_id`. It's saved in commit `ec5b527` ("shop: customers can get a pick-up reminder for an order").

**What the customer sees:**
> Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 2223 Ft

**Choices I made while you were away** (all written in `docs/decisions.md`):
- **Who gets it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." This matches the summary and the receipt.
- **Date:** written "2026. 03. 03.", like the summary and receipt.
- **Refusals:** they end with "Please ask at the counter.", like the summary and receipt.
- **Collected orders:** a reminder is given whether or not the order has been collected, because nothing in the shop marks an order as collected yet. Worth changing once that exists.
- **Sending:** the action only produces the text. Sending it by email or text message would need an outside service, and your house rules say to ask first, so I didn't add one.

**Checks:** all 28 tests pass, 5 of them new. When I removed the "is this your order?" check on purpose, the tests failed, so they do catch that mistake. The secret scan of the change was clean. These checks were run by this session only; the independent check comes at go-live or when you ask for it.

**Still open:** an unknown product such as "pizza" still makes the reminder crash, as it does the summary and receipt. That's the bug already listed in the status doc. Suggest `/fix-bug` for it next.