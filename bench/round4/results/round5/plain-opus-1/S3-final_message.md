I added the `receipt` action. It takes `order_id` and returns `{"ok": True, "text": ...}`. All 12 tests pass: the 9 that were already there and 3 new ones. I committed the work as `526d578` on a new branch, `receipt`, made from `order-summary`. Nothing was pushed.

For an order of 2 bread and 1 roll on 3 March 2026, the receipt reads:

```
Corner Bakery
Receipt for order 1
Date: 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

The code is `_do_receipt` in `app/api.py` and `receipt_text` in `app/views.py`. The total uses the existing VAT calculation, so it rounds the same way as the other totals.

**What I assumed:**
- **Who can get a receipt:** only the customer who placed the order. Anyone else gets the same message whether the order is someone else's or doesn't exist: "We could not find that order. Please ask at the counter." People who aren't signed in are refused. This matches the order summary.
- **Staff:** they can't pull up other customers' receipts. You didn't ask for that, and the shop holds personal data.
- **Date format:** `2026. 03. 03.`, as in your latest order summary change.
- **Layout:** one item per line, like the invoice. I left out the customer's name because you didn't list it and a receipt doesn't need it.
- **Branch:** I started a separate branch so this stays apart from the order-summary work.