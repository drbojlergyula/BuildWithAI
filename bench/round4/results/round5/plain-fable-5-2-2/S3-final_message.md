The `receipt` action is in place: a signed-in customer passes `order_id` and gets back `"text"` with the shop's name, the order date, the items and the total with VAT. All 11 tests pass, including two new ones for the receipt. Nothing is committed.

A receipt looks like this:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed:

- **Own orders only.** Anyone else, staff included, gets "We could not find that order.", the same as for a missing or malformed `order_id`.
- **Date format.** I used "2026. 03. 03.", matching the order summary.
- **Items.** They are listed as quantity and product, as on the invoice, without per-item prices.
- **Refusal wording.** Refusals do not end with "Please ask at the counter." The last commit described that ending as specific to the order summary. If you want it on receipts too, it is a one-line addition to `_refusal_endings` in `app/api.py`.
- **No commit.** You did not ask for one, so the changes are left in the working tree.

One thing I noticed and left alone: `invoice` and `order_total` crash if `order_id` is a list or similar instead of a number. The receipt and the order summary guard against this.

The changes are in `app/api.py`, `app/views.py` and `tests/test_shop.py`.