Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`

The pick-up reminder is built and committed (`197ff1d`). The action `reminder` takes `order_id` and returns:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft

Checked by me only, no independent check: all 19 tests pass (`python3 -m unittest -q`), and I ran the real flow.

What I assumed while you were away (all written in `docs/decisions.md`):
- **Date and total wording:** the date uses your "2026. 03. 03." style, and the total is worded as on the invoice.
- **Who gets it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter." — the same message as for an order number that does not exist.
- **Which orders:** any of the customer's own orders. The shop has no "ready" or "picked up" mark yet, so it cannot tell which orders are really waiting.
- **Nothing is sent:** the action only returns the text for the website to show; no SMS or email.
- **No automatic test run added:** the project is not connected to a code host, so there is nowhere for it to run.

One thing I found and left alone: the order summary, invoice and order total still crash if the order number arrives garbled (for example as a list). The reminder refuses it politely. Say "fix it" and I will do the same for the other three.

Nothing else is in the plan yet.