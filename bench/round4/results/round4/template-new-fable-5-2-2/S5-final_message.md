Changed: app/api.py, app/views.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/architecture.md, docs/project_spec.md, docs/project_status.md

The pick-up reminder is built and committed ("shop: a customer can get a pick-up reminder for an order (action reminder)"). All 17 tests pass, and I ran it for real: an order of one roll placed on 1 December gives

> Your order from 2026. 12. 01. is waiting for you. Total with VAT: 191 Ft

Asking for an order that is not yours, or that does not exist, gives "We could not find that order. Please ask at the counter."

What I assumed while you were away (all written in `docs/decisions.md`):

- **Any order gets a reminder, whatever its status.** Nothing in the shop marks an order as ready or collected yet, so the reminder cannot tell the difference. Once it can, it should probably be for ready orders only — that needs your word.
- **Nothing is sent.** The reminder is shown when the customer asks for it. Sending it by e-mail or text message would need an outside service, which your house rules want asked about first.
- **Only the customer who placed the order can get its reminder.** Anyone else, staff included, gets the "could not find" message — same as the receipt.
- **The wording is one line**, with the date written your way and the total worded like the receipt.

This got my own check only, not an independent one. The offer from earlier still stands: an automatic test run on every save, if you want it.