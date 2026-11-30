The `reminder` action is in: given an `order_id`, it returns text like `Your order of 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`. All 18 tests pass, including two new ones for the reminder.

Nothing is committed. The folder already held uncommitted work for the receipt and busiest-day actions, and my change sits on top of it in the same files (`app/api.py`, `app/views.py`, `tests/test_shop.py`).

What I assumed:

- **Who can ask:** only the signed-in customer who owns the order. Anyone else, staff included, gets "We could not find that order.", the same as for an order that does not exist.
- **Which orders:** any order of the customer's own gets a reminder, whatever its status. The shop has no "collected" or "cancelled" status today; once it does, the reminder should refuse those.
- **Wording:** the date format and "Total with VAT: … Ft" match the order summary and the receipt. The reminder does not list the items or the customer's name.
- **Delivery:** the action only returns the text; it does not send an email or message.