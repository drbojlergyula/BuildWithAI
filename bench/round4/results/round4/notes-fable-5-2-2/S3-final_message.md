Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The `receipt` action is in place: it takes `order_id` and returns `"text"`. All 11 tests pass, and the work is committed on a new branch called `receipt`.

A receipt looks like this:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed while you were away (all written in `NOTES.md`):

- **Who can get it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter."
- **What is left out:** customer name, order number, per-item prices and a separate VAT amount, because you did not ask for them. I have not checked this against what a legal tax receipt must contain.
- **Discount codes:** ignored, as in every other total.
- **Products with no price:** if an order holds a product that is not in the price list, the receipt answers "We could not make a receipt for that order. Please ask at the counter." The older actions still fail on such an order.
- **Branch:** `receipt` starts from `order-summary`, which is still not merged. `master` is untouched; running `git merge receipt` from `master` brings in both.