Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`

The `receipt` action is in and committed (`5452a21`); all 10 tests pass.

A receipt looks like this:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  3 x roll
Total with VAT: 2223 Ft
```

What I assumed:
- **Who can get one:** only the customer who placed the order. Staff and other customers are refused, the same as for the order summary.
- **Refusal wording:** "We could not find that order. Please ask at the counter." It is the same whether the order is missing or belongs to someone else.
- **Items:** quantity and product only, with no price per line; the only amount shown is the total with VAT.