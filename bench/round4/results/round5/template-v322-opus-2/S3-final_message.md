Customers can now get a receipt for an order. It's saved in commit `f05eff2`.

**What it looks like:** the new `receipt` action takes `order_id` and returns `text` like this:

```
Corner Bakery
Receipt for order 3
Date: 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

**What I assumed** (all written down in `docs/decisions.md`):
- **Who can get it:** only the customer who placed the order. Other customers, staff, and anyone asking about an unknown order all get "We could not find that order. Please ask at the counter." That's the same rule invoices and order summaries already use. Signed-out visitors get "Please sign in first."
- **Date style:** the same `2026. 03. 03.` you chose for the order summary.
- **No price on each item line, only the total.** If each line were rounded on its own, the lines might not add up to the total.

**Checks:**
- All 14 tests pass, including 4 new ones for receipts.
- When I removed the "only your own order" check, the tests failed, so that rule really is tested.
- A separate checker that didn't write the code found no problems. Its tries included odd order numbers, other customers' orders, staff accounts and a rounding case (150 + 27% VAT = 190.5, shown as 191).
- The order summary looks exactly as it did before.
- A scan for passwords or keys accidentally left in the code found none.

All of this was run by me and the checker; nothing runs the tests automatically yet.

**Two things I found and noted in `docs/project_status.md`, but didn't change:**
- If the website sent something other than a plain order number as `order_id` (a list, for example), the order actions crash instead of answering "could not find". Receipt, order summary, invoice and order total are all affected. This was already there before receipts, and one small fix would cover all four.
- Nothing runs the tests automatically yet. Setting that up is a small step I'd suggest next. I didn't do it because it's separate from receipts.

The spec, architecture notes, changelog and status page are all updated.