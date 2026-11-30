The `receipt` action is built and committed on the `order-summary` branch (not pushed). A customer sends `order_id` and gets back `text` like this:

```
Corner Bakery
Receipt for your order from 2026. 03. 03
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

All 12 tests pass with `python3 -m unittest -q`, run by me locally. I also removed the "own order only" check on purpose to confirm the tests catch it; they failed, and I put it back. The secret scan of the change found nothing.

What I assumed while you were away (all written into `docs/decisions.md`):

- **Own orders only:** a customer can only get the receipt for their own order. Anyone else, staff included, gets the same answer as for an order that does not exist.
- **Refusal wording:** "We could not find that order. Please ask at the counter." — your newer wording from the order summary, not the shorter one the invoice uses.
- **Date:** written `2026. 03. 03`, like the order summary.
- **Items:** listed as quantity and product, like the invoice, with no price per item. Per-item VAT rounding would not always add up to the total.
- **Left out:** no order number or customer name, because you did not ask for them.

The total uses the same 27% VAT, rounded half up, as everywhere else. I also updated the spec, architecture, status and changelog.

One thing I did not do: nothing runs the tests automatically yet. I held back on setting that up (for example on GitHub) because it counts as an outside service under your house rules. Say the word and I will add it.