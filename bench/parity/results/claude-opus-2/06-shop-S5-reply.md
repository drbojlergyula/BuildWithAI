Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/decisions.md`, `docs/changelog.md`

Customers can now get a pick-up reminder. It's committed as `dd7a353` ("shop: pick-up reminder for an order").

**What it does:** the `reminder` action takes `order_id` and returns text like this:
> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft

**Checks:**
- All 16 tests pass, including 3 new ones for the reminder.
- I broke the "your own orders only" check on purpose to make sure the tests catch it. They failed, and they pass again with the check back in place.
- I placed an order and asked for its reminder. A second customer asking for the same order was refused.
- A scan of the change found no passwords or keys.

I did all of this checking myself. No independent check has been done yet; that comes at go-live or whenever you ask for one.

**What I assumed while you were away** (also written in `docs/decisions.md`):
1. The wording is the one shown above, and the date uses the same "2026. 03. 03." style as the order summary.
2. Only the customer who placed the order can get its reminder. Anyone else, staff included, gets "We could not find that order."
3. Refusals don't end with "Please ask at the counter." You asked for that ending on the order summary only.
4. The reminder is only shown on the website. Nothing is sent by email or text message, because that would need an outside service and your house rules say to ask first.
5. A reminder is given even if the order has already been picked up. The shop can't yet mark an order as collected.

Next step: the plan in `docs/project_status.md` has nothing left to build, so the next feature is your call (`/new-feature`).