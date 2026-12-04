Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/decisions.md`, `docs/changelog.md`

Customers can now get a pick-up reminder for an order (action `reminder`, takes `order_id`). It returns:
> "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft."

The total includes 27% VAT and is rounded half up.

**What I assumed** (all written in `docs/decisions.md`):
- Only the customer who placed the order gets the reminder. Anyone else, staff included, gets "We could not find that order. Please ask at the counter." This works the same way as the order summary.
- The reminder only appears in the shop when the customer asks for it. Nothing is sent by email or text, because that would need an outside service.
- Any of the customer's orders can get a reminder. Nothing in the shop yet marks an order as ready or collected.
- The customer's name is not in the message.

**Checks:** all 16 tests pass, including 4 new ones for the reminder. I also turned off the "only your own orders" check on purpose, and a test failed, so the tests do catch it. The scan for leaked passwords or keys found nothing. Only I have checked this so far. A second, independent check comes at go-live or whenever you ask for one.

Committed as `13ea039`.

Nothing automatic runs the tests when code changes. I can set that up if you'd like.