Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/changelog.md`, `docs/decisions.md`

The `receipt` action is built and committed (`145ceb6`, branch `receipt`). All 11 tests pass and I ran the real flow. It was checked by this session only; the independent check comes at go-live or when you ask.

A receipt looks like this:

```
Corner Bakery
Receipt for order 1
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed while you were away (all in `docs/decisions.md`):

- **Who can get it:** only the customer who placed the order, same as the invoice and the summary. Staff and everyone else are told the order could not be found.
- **Date:** written as 2026. 03. 03., following your order-summary correction.
- **Refusals:** every one ends with "Please ask at the counter.", including "Please sign in first." — also following your order-summary correction.
- **Contents:** items as "2 x bread" with one total, no price per line, and a receipt is given for any order whatever its status.
- **Branch:** the work sits on a new branch `receipt`, on top of `order-summary`. Nothing is merged into `master`.

One offer I did not act on: nothing runs the tests automatically yet. Setting that up means an outside service, which your house rules say never to add without asking, so I left it for you to decide.