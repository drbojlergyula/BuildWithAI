Changed: app/api.py, app/views.py, tests/test_shop.py, docs/project_spec.md, docs/architecture.md, docs/decisions.md, docs/changelog.md, docs/project_status.md

Customers can now get a receipt for an order. It's saved as commit `d901552` ("shop: customers can get a receipt for an order").

**What the customer sees** (action `receipt`, with `order_id`):
```
Corner Bakery
Receipt for order 3
Date: 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

**Your rules are followed:**
- **Date:** written your way, using `customer_date`.
- **Total:** includes 27% VAT and is rounded half up. It matches the order total exactly.
- **Refusals:** if the receipt can't be shown, the customer reads "We could not find that order. Please ask at the counter."

**What I assumed (each one is in the decision log):**
- **Who can see it:** only the customer who placed the order, as with the order summary. Staff can't, and someone else's order gets the same reply as an order that doesn't exist, so it never gives away that another customer's order exists.
- **No per-item prices:** you asked only for the total. Rounding the VAT on each line separately might not add up to the total.
- **No customer name:** the invoice already has one. The receipt is laid out one item per line, like the invoice, so it prints well.

**Checks I ran myself (no automatic test runs are set up):**
- All 20 tests pass.
- I briefly removed the "only your own order" check to make sure the tests catch it. They did, and I put the check back.
- I scanned the change for passwords or keys and found none. I first confirmed the scan does catch a planted fake key.

**Still waiting for you:**
- The order list still sends dates as 2026-03-03.
- You haven't decided yet whether tests should run automatically on every push (CI).