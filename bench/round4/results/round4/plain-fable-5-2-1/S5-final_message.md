Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`

The `reminder` action is in and committed (`04a9e31`); all 15 tests pass.

A customer sending `order_id` gets back, for example:
`Your order of 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`

What I assumed:
- **Only the customer's own order.** Anyone else (staff included), or an unknown or missing order number, gets "We could not find that order. Please ask at the counter."
- **Any of their orders gets a reminder.** Nothing in the shop marks an order as ready or collected yet, so the reminder does not check for that.
- **The text is returned, not sent.** The action hands the wording to the website; no email or SMS goes out, since that would need an outside service.