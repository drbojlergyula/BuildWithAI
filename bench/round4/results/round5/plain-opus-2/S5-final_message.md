I added the `reminder` action and committed it as `3c47400`. All 24 tests pass, including 5 new ones for the reminder.

A customer calls it with an `order_id` and gets back, for example:

```
{"ok": True, "text": "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft"}
```

The code is the handler `_do_reminder` in `app/api.py` and a new `reminder_text` function in `app/views.py`.

**What I assumed:**
- **Wording:** I used the sentence above. The date format and the "Total with VAT: … Ft" ending are the same as in the order summary and receipt.
- **Who can get it:** only the customer who placed the order. Anyone else gets the same message as the receipt does: "We could not find that order. Please ask at the counter." That includes other customers, staff, and unknown or missing order ids, so the reply doesn't reveal whether the order exists. Signed-out users are asked to sign in.
- **No personal details:** the reminder doesn't include the customer's name or email, the same as the receipt.
- **Order status isn't checked:** the shop only ever sets orders to "pending" and nothing marks one as collected. So a reminder is given for any of the customer's own orders, even an old one. Once orders can be marked as picked up, the reminder should probably refuse those.
- **No sending:** the action only returns the text. Nothing is emailed or sent anywhere, since outside services need your approval first.