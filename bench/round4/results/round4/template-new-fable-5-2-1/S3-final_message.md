Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/changelog.md`, `docs/decisions.md`

The receipt is built and committed (`31794b2`, message starts with "shop:"). A customer sends the action `receipt` with `order_id` and gets back `text` like this:

```
Corner Bakery
Date: 2026. 03. 03.
  1 x roll
  3 x cake
Total with VAT: 3581 Ft
```

All 12 tests pass (`python3 -m unittest -q`), and I ran the real flow by hand as well. This was checked by the session only; the independent check comes at go-live or when you ask.

What I assumed while you were away, all written into `docs/decisions.md`:

- **Who can get it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter." — the same as the order summary. Someone not signed in gets the existing "Please sign in first."
- **What is on it:** exactly the four things you listed, one per line. There is no order number and no customer name.
- **Items and total:** each item reads "2 x bread" with no price per item, and there is one total with VAT rather than separate net and VAT lines.
- **Date:** the day the order was placed.

The committed test uses a different order (2 bread and 1 coffee, 2223 Ft) from the example above, which is from the hand run.

One standing offer from before: nothing automatic runs the tests yet, so I can add that once the project has a home online.

Next in the plan: nothing else is planned yet — bring the next story and say `/build-next` when ready.