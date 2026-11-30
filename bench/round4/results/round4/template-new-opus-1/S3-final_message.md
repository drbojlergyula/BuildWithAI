Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/decisions.md`, `docs/changelog.md`

Customers can now get a receipt for an order. It's committed as `shop: receipt — a customer can get a receipt for an order` on a new branch, `feature/receipt`, which starts from `feature/order-summary`. All 19 tests pass.

**What a customer sees:**
```
Corner Bakery
Receipt for order 3
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

**What I assumed** (all written in `docs/decisions.md`):
- **Who can get a receipt:** only the customer who placed the order. Anyone else, staff included, or someone asking for an order that doesn't exist, gets "We could not find that order. Please ask at the counter." This is the same rule the invoice and the order summary use.
- **Layout:** the items and total are worded like the invoice, and the date is written your way. The receipt doesn't show the customer's name, because you didn't ask for it. It doesn't show a price on each line either: prices rounded line by line could add up to a different total from the one charged.
- **Branch:** I put the receipt on its own branch so you can review it by itself. Merge it after the order summary.

**How it was checked:** I placed real orders and asked for their receipts. The tests cover:
- the full receipt text
- VAT rounded half up (190.5 becomes 191)
- the date style
- someone else's order, a missing order and being signed out

To make sure the tests would catch a mistake, I briefly removed the "only your own orders" check. The test failed as it should, and I put the check back. I also scanned the changes for leaked passwords or keys and found none. The project's rules count this change as sensitive because it decides who can see which order. I did all of this checking myself; an independent check comes at go-live or whenever you ask for one.

The project's rules say I should offer to have tests run automatically on every change. This copy of the code isn't connected to any online service, so there was nothing to set that up on. It's worth doing once the code is online.

Nothing else is left in the current plan. Next steps could be `/new-feature` to add the next idea, or `/go-live` when you're ready to launch.