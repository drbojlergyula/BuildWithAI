Changed: `app/api.py`, `app/views.py`, `app/orders.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/decisions.md`, `docs/changelog.md`

The pick-up reminder is built and committed (`f1fc3ec`). The action `reminder` takes `order_id` and returns, for example:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft

All 14 tests pass and I tried the real flow by hand. This was checked by me only; the independent check comes at go-live or when you ask.

What I assumed while you were away (all written down in `docs/decisions.md`):

- **Who gets it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same rule as the invoice and the summary.
- **Date and refusals follow your earlier corrections:** the date reads "2026. 03. 03." and every refusal ends with "Please ask at the counter." You said both about the order summary only; I applied them to the reminder as well.
- **Nothing is sent:** the reminder only returns the text for the website to show. Email or SMS would need an outside service, which your house rules say to ask about first.
- **Any of the customer's orders gets a reminder:** nothing in the shop marks an order as ready or collected yet, so a reminder can also be shown for an order already picked up.

One thing beyond what you asked: while trying the reminder I found that an unreadable order number (a list, say, instead of a whole number) crashed the reminder, summary, invoice and order total. All four now answer "We could not find that order." instead. I took your advance yes for that.

Nothing further is in the plan.