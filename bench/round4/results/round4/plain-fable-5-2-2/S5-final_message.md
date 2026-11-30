Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`

The `reminder` action is in and committed (`92f7ae3`); all 16 tests pass.

A customer sends `order_id` and gets back, for example:

> Your order of 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft

What I assumed:
- **Own orders only.** Anyone else, staff included, gets "We could not find that order. Please ask at the counter." — the same as the receipt.
- **Only orders still waiting.** If an order's status is anything other than `pending`, the customer gets "That order is not waiting to be picked up. Please ask at the counter." Nothing in the shop changes an order's status yet, so today every order gets a reminder.
- **Text only.** The action returns the reminder text; it does not send an email or SMS.