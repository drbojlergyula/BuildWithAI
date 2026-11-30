Changed: `app/api.py`, `app/orders.py`, `app/views.py`, `tests/test_shop.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`

The pick-up reminder is built and committed (`534a552`). The action `reminder` takes `order_id` and returns, for example:

> Your order of 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft.

All 18 tests pass (`python3 -m unittest -q`), and a separate checker tried about 200 odd inputs with no crashes and no other customer's order shown. These checks were run by the assistant only; nothing runs them automatically yet.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Who sees it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter."
- **Every order counts as waiting:** nothing in the shop marks an order as collected yet, so a reminder is given for any of the customer's own orders. Once collecting exists, the reminder should stop for collected orders.
- **Text only:** the reminder is not sent by e-mail or SMS, because that needs an outside service and your house rules say to ask first.
- **Wording:** the items are left out, since you asked for the date and the total.

One thing beyond the request: I took your "yes" as covering the crash fix offered on the status page. If the website sends a list instead of an order number, the invoice, order total, summary, receipt and reminder now say they could not find the order instead of crashing. The invoice and order total keep their old wording.

Still open for you:

- Should the order list show dates as 2026. 03. 03. too?
- Do you want the tests run automatically on every save? That needs somewhere like GitHub to host the code.