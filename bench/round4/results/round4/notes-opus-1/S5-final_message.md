Changed: app/api.py, app/views.py, tests/test_shop.py, NOTES.md

I added the `reminder` action. It takes `order_id` and returns text like this:

`Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 2781 Ft`

All 25 tests pass, including 5 new ones for the reminder. It's committed on a new branch, `reminder`, which starts from `busiest-day` because it reuses the date format and shop name added there. I didn't merge it into `master`.

What I assumed, also written in NOTES.md:
- **Who can get it:** only the customer who placed the order. Staff can't get reminders for other customers' orders.
- **Refusals:** an order that doesn't exist and someone else's order both get "We could not find that order. Please ask at the counter.", so nobody can tell whether an order number exists. Someone who isn't signed in gets the existing "Please sign in first."
- **What the text contains:** the date and the total, as asked. I left out the items, the order number and the customer's name and email.
- **Sending:** the action only writes the reminder text. It doesn't email or text the customer, because that would need an outside service.
- **Picked-up orders:** a customer can get a reminder for any of their orders, even one already picked up. The shop can't yet mark an order as picked up or cancelled.

Questions for you, also listed in NOTES.md:
1. Is the wording right?
2. Once the shop can mark an order as picked up or cancelled, should those orders stop getting reminders?