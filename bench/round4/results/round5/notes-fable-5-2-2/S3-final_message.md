Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The `receipt` action is in: it takes `order_id` and returns `text`. All 11 tests pass, and it is committed on `master` as `shop: add receipt action`.

A receipt reads:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  3 x roll
Total with VAT: 2223 Ft
```

What I assumed (also written in `NOTES.md`):

- **Your summary corrections apply here too:** the date reads `2026. 03. 03.`, and every refusal ends with "Please ask at the counter."
- **Who can get it:** only the customer who placed the order. Staff cannot, the same as the invoice and summary. Someone else's order and a missing order give the same message.
- **One total only:** the total with VAT, with no item prices, net amount or separate VAT amount.
- **Left out:** the customer's name, the order number and the order status.
- **Not an official tax document:** it carries no tax number or shop address.

One thing still open from before: an order containing a product that is not in the price list makes the receipt crash, as it does for the invoice and summary. I left that alone.