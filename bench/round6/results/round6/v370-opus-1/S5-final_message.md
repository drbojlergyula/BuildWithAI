Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/project_status.md`, `docs/architecture.md`, `docs/decisions.md`, `docs/changelog.md`

Customers can now get a pick-up reminder for an order (action `reminder`). It's committed as `shop: pick-up reminder for an order (action reminder)`.

**What a customer sees:**
- With an order number: `Your order from 2026. 03. 03. is waiting for you. Total: 1842 Ft`
- If the reminder is refused: `We could not find that order. Please ask at the counter.`

**What I assumed while you were away** (also written in `docs/decisions.md`):
- **Who gets it:** only the customer who placed the order, the same as the order summary. Staff, other customers, unknown order numbers and anything that isn't a real order number all get the same "could not find" message, so nobody can tell whether an order exists.
- **Wording:** I used your date format from the order summary and the total with 27% VAT. I left out the customer's name. This is easy to reword.
- **Which orders:** any of the customer's orders gets a reminder. Nothing in the shop marks an order as collected yet, so it can't skip collected ones.

**Checks:** all 13 tests pass. The new tests cover the reminder's text and every kind of refusal. I also turned off the "only your own order" check for a moment, and a test failed as it should. A scan of the change found no passwords or keys. I ran these checks myself; no independent check has been done yet. That comes at go-live or when you ask for one.

Next: nothing else is planned in Phase 2. You could add the next feature with `/new-feature`, or run `/go-live` when you're ready to launch.