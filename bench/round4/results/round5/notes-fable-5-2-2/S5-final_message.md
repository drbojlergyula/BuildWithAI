Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The `reminder` action is in: it takes `order_id` and returns `text`, for example:

`Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`

All 17 tests pass, and it is committed to `master` as `shop: add pick-up reminder action`.

What I assumed (also written in `NOTES.md`):

- **Nothing is sent.** The action only returns the text; it does not email or text the customer, and nothing triggers it automatically.
- **Own orders only.** Staff and other customers get "We could not find that order. Please ask at the counter.", the same as for a missing order.
- **Same style as the receipt.** The date is written `2026. 03. 03.` and every refusal ends with "Please ask at the counter."
- **Any order gets a reminder.** The shop does not record whether an order is ready or already collected, so the text can say "waiting for you" when that is not true.
- **Short text.** It leaves out the customer's name, the order number and the items.