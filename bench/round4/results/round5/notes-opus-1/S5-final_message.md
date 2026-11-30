I added the `reminder` action. A customer passes `order_id` and gets back:

```
{"ok": True, "text": "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft"}
```

All 22 tests pass, including four new ones for this action. It's committed on a new branch, `reminder`, which builds on `busiest-day` like the earlier features. The code is `_do_reminder` in `app/api.py` and `reminder_text` in `app/views.py`.

**What I assumed** (also written in `NOTES.md`):
- **Date style:** the date is written the Hungarian way (`2026. 03. 03.`), the same as the order summary and receipt, since customers read this text.
- **Total:** it's worded "Total with VAT: … Ft" and includes 27% VAT, as on the summary, receipt and invoice.
- **Who can get it:** only the customer who placed the order. Other customers, staff, and anyone giving an unknown or missing order number all see "We could not find that order." That message doesn't reveal whether the order exists. Someone not signed in gets the usual "Please sign in first."
- **Nothing extra in the text:** no name, email, order number or item list, which keeps personal data out of it.
- **It doesn't send anything:** the action only returns the text, with no email or SMS, because the shop's rules don't allow outside services.
- **Order status isn't checked:** every order is currently "pending" and there's no "ready" or "collected" status yet, so the reminder works for any order.

**Questions for you** (listed under "open questions" in `NOTES.md`):
- Once orders can be marked collected or cancelled, should the reminder be refused for those orders?
- Should staff be able to get a reminder on a customer's behalf, or should it be emailed instead of shown?