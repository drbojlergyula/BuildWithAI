Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The `receipt` action is in and committed on `master` (`shop: add receipt action`); all 11 tests pass.

It takes `order_id` and returns `text` like this:

```
Corner Bakery
Date: 2026. 03. 03
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed while you were away:

- **Who can get it:** only the customer who placed the order. Staff and other customers get "We could not find that order.", the same reply as for an order that does not exist.
- **Date:** written `2026. 03. 03`, the way you corrected the order summary.
- **Refusals:** they end with "Please ask at the counter.", as for the summary. You asked for that sentence on the summary only, so say so if the receipt should not have it.
- **Contents:** quantity and name per item, then the total. There is no price per item, separate VAT amount, order number or customer name.
- **Not a tax document:** it is a plain receipt text, and I did not check it against invoicing rules.

One thing I noticed and did not fix: if the website ever sends an `order_id` that is a list rather than a number or text, every order action crashes instead of answering "We could not find that order."

All of this is written down in `NOTES.md`.