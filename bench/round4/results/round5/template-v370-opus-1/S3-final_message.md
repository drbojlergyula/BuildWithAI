Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/project_status.md`, `docs/changelog.md`, `docs/decisions.md`

**The receipt is built and committed** (`e2e5d1a`, message starts "shop:"). A customer asks for `receipt` with an `order_id` and gets back `text` like this:

```
Corner Bakery
Receipt for order 3
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

**How it was checked:**
- All 14 tests pass, including 4 new ones for the receipt.
- I placed an order and printed its receipt: cake and three rolls came to 1702 Ft with VAT, rounded correctly.
- I removed the "your own orders only" check on purpose, and a test failed. I then put it back.
- A scan of the change found no passwords or keys.

I did these checks myself. A second, independent check comes at go-live or whenever you ask for one.

**What I assumed (also written in `docs/decisions.md`):**
- **Who can see it:** only the customer who placed the order. Staff are refused too, the same as for the invoice and the summary.
- **Refusal message:** for a missing order or someone else's order, it says "We could not find that order. Please ask at the counter." Someone who isn't signed in gets the usual "Please sign in first."
- **What's left off:** no customer name and no price for each item, because you didn't ask for them. Each takes a small change if you want it.
- **Automatic test runs:** these would run the tests on GitHub every time code is pushed. I didn't set them up because GitHub is an outside service, and earlier we left that choice to you. Say yes and I'll add it.

Next in the plan: nothing is listed yet, so tell me what's next when you're back.