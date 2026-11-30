Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`

The `receipt` action is in and committed (`8d85ca7`); all 10 tests pass.

A receipt looks like this:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed:
- **Who can get one:** only the customer who placed the order, the same as the order summary. Staff and other customers are refused.
- **Refusal message:** "We could not find that order. Please ask at the counter."
- **Layout:** one item per line with quantity only and no per-item prices, like the invoice.