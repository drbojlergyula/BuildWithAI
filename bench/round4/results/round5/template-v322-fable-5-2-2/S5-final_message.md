The pick-up reminder is built and saved (commit `ea646d9` on the `order-summary` branch, not pushed). A customer calls `reminder` with `order_id` and gets back:

> Your order from 2026. 03. 03 is waiting for you. Total with VAT: 2223 Ft.

All 22 tests pass (`python3 -m unittest -q`), run by me and by the independent verifier — there is no automated CI. Breaking the "own order only" check on purpose made a test fail, as it should.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Wording and date:** the date is written like the summary and receipt, and "that date" means the day the order was placed, because an order has no separate pick-up day.
- **Nothing is sent:** the shop only returns the text. Sending it by email or SMS would need an outside service, which your house rules forbid without asking.
- **Own order only:** anyone else, staff included, is told "We could not find that order. Please ask at the counter." — the same as the receipt.
- **Any status:** the reminder is given for any of the customer's orders, because nothing in the shop marks an order as ready or collected yet.
- **Broken date:** an order whose date is not a real date gets "Your order is waiting for you. Total with VAT: 1651 Ft." instead of a crash.

One problem I left alone: the reminder crashes if an order holds a product the shop does not sell, and shows a wrong total for a half or negative quantity. Placing an order does not check its items, so the receipt, summary and order total have the same weakness. The fix belongs in order placing, which you did not ask me to change.

Two things for you to decide:

1. Should placing an order refuse unknown products and odd quantities? That closes the gap above for every page at once.
2. Should the tests run automatically on every push? There is no remote repository here, so I did not set it up.