I added the `receipt` action. It takes `order_id` and returns `{"ok": True, "text": ...}`. All 15 tests pass, 5 of them new, and I committed the change to `master` as `b85e776`.

This is what a receipt looks like:
```
Corner Bakery
Receipt for order 1
Date: 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

The code is in `app/views.py` (`receipt_text`) and `app/api.py` (`_do_receipt`), and the tests are in `tests/test_shop.py`.

**What I assumed:**
- **Only your own orders:** a customer can get a receipt only for their own order. Staff are treated the same way, so they can't get receipts for other people's orders through this action.
- **Refusals:** if the order is someone else's, doesn't exist or no `order_id` is given, the answer is "We could not find that order. Please ask at the counter." This is the same message the order summary gives, and it doesn't reveal that someone else's order exists. Signed-out customers are refused.
- **No customer details:** you listed only the shop name, date, items and total, so the receipt leaves out the customer's name and email. The invoice, by contrast, shows the name.
- **Date format:** the date is shown as "2026. 03. 03.", the same as the order summary.
- **Layout:** it's several lines like the invoice, with a "Receipt for order N" line so the customer can tell which order it is. Items are shown as "quantity x product" without a price for each line, and the total uses the shop's existing VAT and rounding.
- **Commit:** I committed straight to `master`, as the order summary commit was, rather than on a separate branch.