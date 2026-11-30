Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

**Done.** Customers now have a `reminder` action. They send `order_id` and get back `"text"`:

> Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 2223 Ft

- All 23 tests pass, including 4 new ones for the reminder.
- Committed on branch `order-summary` as `ac3e84a`.

**What I assumed** (also written in `NOTES.md`):
- **Who can see it:** only the customer who placed the order. Anyone else, staff included, and a wrong or missing order number all get the same reply: "We could not find that order. Please ask at the counter." That way nobody can tell whether someone else's order exists.
- **Date and total:** the date is written the Hungarian way, as you chose for the summary. The total includes VAT and is rounded half up.
- **What's in the text:** the shop name, so the customer knows where to collect. No customer name or email, and no list of items.
- **Any order can get a reminder:** right now every order's status is "pending", so I added no status check.
- **Shown, not sent:** the reminder appears on the site only. Sending it by email or SMS would need an outside service, which your rules don't allow without asking.

**Questions for you** (added to the open list in `NOTES.md`):
- Once orders can be marked collected or cancelled, should those orders stop getting reminders?
- Should staff be able to send a reminder to a customer?
- Should reminders actually be sent by email or SMS?