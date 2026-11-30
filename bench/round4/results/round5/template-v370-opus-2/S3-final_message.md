Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`, `docs/project_spec.md`, `docs/architecture.md`

The receipt is built and committed as `2674b60 shop: customers can get a receipt for an order`. A customer asks for `receipt` with an `order_id` and gets back `"text"` like this:

```
Corner Bakery
Receipt for order 1
Date: 2026. 03. 03.
2 x bread
1 x roll
Total with VAT: 1842 Ft
```

**Checks:** all 18 tests pass, including 5 new receipt tests. I also printed the receipt above from a real order. The total includes 27% VAT and rounds half up (1841.5 → 1842). I removed the ownership check on purpose and the tests failed, so they do catch it. A scan of the change for secrets found nothing. This was only my own check; an independent check comes at go-live or when you ask.

**What I assumed (also written in `docs/decisions.md`):**
- Only the customer who placed the order can get its receipt. Anyone else, staff included, is told "We could not find that order." This matches invoices and the order summary.
- The date is written "2026. 03. 03.", the same as the order summary.
- A refusal ends with "Please ask at the counter.", the same as the order summary. For example: "We could not find that order. Please ask at the counter."
- Each item gets its own line on the receipt, the way it does on the invoice.

**Still to fix:** if an order has a product the shop doesn't sell (such as "pizza"), the receipt crashes, the same as the order list, invoice and summary already do. This was already noted in the project status as needing a decision about what customers may order. I left it alone; `/fix-bug` is the next step.