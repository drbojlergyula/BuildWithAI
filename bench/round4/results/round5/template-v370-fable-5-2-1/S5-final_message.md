Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/changelog.md`, `docs/decisions.md`

The `reminder` action is built and committed (976744d, branch `reminder`). It takes `order_id` and returns:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft

All 19 tests pass, and I ran the action by hand as well. This is my own check; no independent verifier has run.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Who gets it:** only the customer who placed the order. Staff and everyone else get "We could not find that order. Please ask at the counter."
- **Refusals:** every refusal ends with "Please ask at the counter.", as for the order summary and the receipt.
- **Date:** the day the order was placed, written 2026. 03. 03.
- **Any order qualifies:** the shop has no "ready" step yet, so a reminder is given for every order regardless of its status.
- **Nothing is sent:** the action only produces the text. Sending it by e-mail or SMS would need an outside service, which the house rules reserve for you.
- **Branch:** the work sits on `reminder`, on top of `busiest-day`. Nothing is merged into `master`.

One offer: nothing runs the tests automatically yet. I can add a small check that runs them on every push — say yes and I'll set it up.