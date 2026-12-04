Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`, `docs/architecture.md`

The pick-up reminder is built and committed (`605e836`). The action `reminder` takes `order_id` and returns, for example:

> Your order from 2026. 12. 04. is waiting for you. Total with VAT: 191 Ft

I ran it and the tests pass (`python3 -m unittest -q`, 14 tests). This was checked by me only; an independent check comes at go-live or when you ask.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Who gets it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same as the invoice and the order summary.
- **Refusal wording:** the reminder's refusals do not end with "Please ask at the counter." Your correction was about the order summary, and the earlier decision kept that ending there only. Adding it here is a one-line change if you want it.
- **Which orders:** the reminder works for any of the customer's own orders. The shop has no "ready" or "picked up" step yet, so it cannot tell whether an order is really waiting.
- **Text only:** the shop produces the reminder text but does not send it. Sending by e-mail or SMS would need an outside service, which your house rules say to ask about first.
- **Wording:** the sentence itself is my wording, with the date shown your way and the total including 27% VAT in whole forints.

Nothing runs the tests automatically yet, and this folder has no online home (no git remote) for such a check to run in. I can add one once it has.

Nothing else is in the plan — bring the next story when you are ready.