I added the `reminder` action. Given an `order_id`, it returns:

```
{"ok": True, "text": "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft"}
```

I added three tests: the normal case, someone else's order being refused, and a signed-out user being refused. All 20 tests pass. I committed this on a new branch, `pickup-reminder`, started from `busiest-day`; nothing was pushed. The code is in `app/api.py` (`_do_reminder`) and `app/views.py` (`reminder_text`).

**What I assumed:**
- **Who can use it:** only the customer who owns the order. If it's someone else's order, or the order doesn't exist, the customer sees the same message: "We could not find that order. Please ask at the counter." That way nobody can tell whether another customer's order exists.
- **Wording and format:** I wrote the text myself. The date uses the same style as the summary and receipt (`2026. 03. 03.`), and the total includes VAT, in whole forints.
- **Order status:** it doesn't check whether the order is actually ready. Every order stays "pending" because nothing in the code changes the status, so a reminder can be produced for any of the customer's orders. If a "ready for pick-up" status is added later, the reminder should probably be limited to those orders.
- **Content:** the text has no customer name and no list of items, because you asked only for the date and the total.