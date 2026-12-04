Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/decisions.md`, `docs/changelog.md`

Customers can now ask for a pick-up reminder. The new `reminder` action takes `order_id` and returns `text` like this:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft

**Checks:** All 15 tests pass, including 3 new ones for the reminder. I also tried it as a real customer, and a 1702 Ft order showed the same total in the reminder and in the order summary. When I removed the "only your own order" check, the tests failed, so they do catch that mistake. A scan of the change found no passwords or keys. These are my own checks, not independent ones. The independent check comes at go-live or when you ask for it.

**Assumptions** (all written in `docs/decisions.md`):
- **Wording:** the reminder text is my wording. It uses the same date style and total wording as the order summary.
- **Who can get it:** only the customer who placed the order. Everyone else, staff included, gets "We could not find that order. Please ask at the counter." That includes a missing order number. It's the same message the order summary uses.
- **Nothing is sent:** the reminder only gives back the text. Sending it by email or SMS would need an outside service, and your house rules say to ask before adding one.
- **Every order gets one:** the shop has no way yet to mark an order as collected, so a reminder works for any order.

It's committed as "shop: pick-up reminder…".

Next step: say `/new-feature` for the next thing to plan, or `/go-live` when you want the independent check before launch.