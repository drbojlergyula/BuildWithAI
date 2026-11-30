The `order_summary` action is built and committed on a new branch, `order-summary` (not merged into `master`). It takes `order_id` and returns text like:

```
Order 1 on 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft
```

All 8 tests pass, including two new ones for this action. I also confirmed the privacy test fails when the ownership check is removed. This was checked by the session only; no independent check has run.

What I assumed while you were away (both are recorded in `docs/decisions.md`):

- **Who can see it:** only the customer who placed the order. Staff, other customers, and a wrong or missing `order_id` all get "We could not find that order." — the same as the invoice.
- **Date format:** `2026-03-03`, the same way the order list shows it. A friendlier form like "3 March 2026" is a one-line change if you prefer it.

- **No automatic test run yet:** nothing runs the tests on each change. I did not add one, because it would mean an outside service, which your house rules say to ask about first. Say the word if you want it.
- **Existing issue, left alone:** an `order_id` that is a list rather than a number crashes this action, and the existing `order_total` and `invoice` too, instead of showing a plain message. Want it fixed? Say `/fix-bug`.

Nothing else is in the plan — bring the next story when you're ready.