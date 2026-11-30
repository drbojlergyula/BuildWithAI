Changed: app/api.py, app/views.py, tests/test_shop.py, NOTES.md

I added the `reminder` action and committed it as `de9b46c`. All 27 tests pass, including 6 new ones.

- **What it does:** it takes `order_id` and returns `{"ok": True, "text": "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft"}`. The date is in your format and the total includes VAT, rounded half up.
- **Who can see it:** only the customer who placed the order. If the order is someone else's, or the id is wrong or missing, they get "We could not find that order. Please ask at the counter." Anyone signed out gets "Please sign in first."

What I assumed (also written in NOTES.md):
- **No name or email in the text**, because it wasn't needed.
- **Status is not checked.** Nothing in the shop marks an order as collected yet, so a reminder works for any order. Once a "collected" or "cancelled" status exists, the reminder should probably refuse those orders.
- **It only returns the text.** It doesn't send an email or anything else, since outside services aren't allowed.
- **Staff get no special access**, because none was asked for.
- **The total uses today's prices**, like every other total in the shop. If a price changes, old orders' totals change too.

Questions for you, also added to the open questions in NOTES.md:
- Once orders can be marked collected or cancelled, should the reminder refuse those?
- Should staff be able to send a reminder for a customer's order?