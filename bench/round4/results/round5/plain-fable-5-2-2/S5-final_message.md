The `reminder` action is in: given an `order_id`, it returns `{"ok": True, "text": "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft"}`. All 20 tests pass, including three new ones for the reminder.

What I assumed:

- **Who can ask:** only the signed-in customer who owns the order. Anyone else (including staff), an unknown order or a malformed `order_id` gets "We could not find that order."; signed-out gets "Please sign in first." This matches the existing `receipt` action.
- **Wording and format:** the date is written like the summary and receipt (`2026. 03. 03.`), and the total includes VAT, labelled "Total with VAT: … Ft" like the other texts.
- **Orders with a broken date:** the reminder leaves the date out ("Your order is waiting for you. Total with VAT: …") rather than failing.
- **No status check:** the reminder is given for any order, because nothing in the shop ever marks an order as picked up yet. Once that exists, the reminder should refuse collected orders.
- **Nothing is sent:** the action only returns the text; it does not email or message the customer.

Nothing is committed. The working tree already held uncommitted changes (the `receipt` and `busiest_day` actions); I left those as they were and added the reminder on top, in `app/api.py`, `app/views.py` and `tests/test_shop.py`.