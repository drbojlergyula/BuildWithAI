Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The `receipt` action is in and committed (`shop: add receipt action`); all 11 tests pass. It takes `order_id` and returns "text" like this:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed while you were away (all written in `NOTES.md`):
- **Who can get it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter."
- **Layout:** several lines, like the invoice, since you gave no layout.
- **Contents:** only the four things you asked for. No customer name, order number, item prices or separate VAT amount, so it is not a legal tax receipt.
- **Order with an unknown product (e.g. "pie"):** the receipt answers "We could not make a receipt for that order. Please ask at the counter." instead of crashing. The older actions still crash on such an order; I left them alone.

Still open from before: should the date in the order list also become `2026. 03. 03.`?