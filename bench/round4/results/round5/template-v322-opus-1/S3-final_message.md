Customers can now get a receipt for an order. The new `receipt` action takes `order_id` and returns `"text"`. It's committed (`77587dc`).

Here is what a receipt looks like:

```
Corner Bakery
Receipt for order 1
Date: 2026. 11. 30.
  2 x cake
  1 x coffee
Total with VAT: 2832 Ft
```

**Checks:** All 14 tests pass, including 4 new ones for the receipt. With the new action taken out, those 4 tests fail, so they really do test it. A scan of the change found no passwords or keys. I ran these checks myself here; the tests will also run automatically on GitHub when this is pushed.

**What I assumed** (also written in `docs/decisions.md`):
- **Layout:** one item per line, so it can be printed like the invoice. The date uses the same style you chose for the order summary (2026. 11. 30.). The total includes 27% VAT, in whole forints, rounded half up.
- **Not on the receipt:** the customer's name and the price of each item, because you didn't ask for them. Each is a one-line change if you want them.
- **Privacy:** customers can only get receipts for their own orders. Asking for someone else's order, or one that doesn't exist, gets "We could not find that order." Staff can't use this action to see customers' receipts.
- **Error wording:** I didn't add "Please ask at the counter." You asked for that on the order summary only, so the receipt uses the same message as the order total and invoice.

**Not fixed:** the three known issues in `docs/project_status.md` also affect the receipt. Most importantly, an order number sent in an odd format crashes instead of showing a friendly message, and so does an order containing a product the shop doesn't sell. Fixing those is a separate job; I listed the receipt alongside the other affected actions.

The spec, architecture, status and changelog are updated too.

**Possible next steps:**
- **Fix the crashes:** use `/fix-bug` on the known issues above.
- **Independent check:** have the `build-verifier` agent test the receipt.