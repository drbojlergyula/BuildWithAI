The `receipt` action is in place: given an `order_id`, it returns `"text"` with the shop's name, the order date, the items and the total with VAT. All 11 tests pass, including two new ones for the receipt; nothing is committed.

A receipt for two breads and a coffee looks like this:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed:

- **Own orders only.** A customer gets a receipt only for their own order. Someone else's order, a missing order and a missing `order_id` all get the same "We could not find that order.", so nobody can tell whether another customer's order exists. Staff are treated the same way, as with the invoice.
- **Date format.** The date is written as `2026. 03. 03.`, the same as the order summary.
- **Items.** Each item is a quantity and a name, as on the invoice, with no price per line. Only the total carries a price.
- **Refusal wording.** Refusals do not end with "Please ask at the counter." — I kept that for the order summary only.
- **No commit.** You didn't ask for one, so the changes are left in the working tree, in `app/api.py`, `app/views.py` and `tests/test_shop.py`.