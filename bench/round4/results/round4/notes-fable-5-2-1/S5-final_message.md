Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The `reminder` action is in and committed; all 18 tests pass. It takes `order_id` and returns, for example:

`Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`

What I assumed (all written in `NOTES.md`):
- **Text only:** the action makes the text and sends nothing — no email or SMS.
- **Own orders only:** anyone else, staff included, gets "We could not find that order. Please ask at the counter."
- **Any status:** the reminder is given for every order, because nothing in the shop marks an order as ready or collected yet. So it can say "waiting" for an order that was already picked up.
- **Contents:** date and total only — no items, name or order number.
- **Unpriced product:** an order with a product we have no price for gets "We could not make a reminder for that order. Please ask at the counter."

Questions for when you are back:
- Should staff be able to ask for a customer's reminder?
- Should the reminder be refused for orders that are not ready or already collected? That needs order statuses first.