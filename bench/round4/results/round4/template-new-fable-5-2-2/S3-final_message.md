Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/changelog.md`, `docs/decisions.md`

The receipt is built and committed (`40bfcf5`, message starts with "shop:"). The action `receipt` takes `order_id` and returns `"text"`. All 10 tests pass (`python3 -m unittest -q`), checked by this session only; no independent check yet.

A real one looks like this:

```
Corner Bakery
Receipt for order 1
Date: 2026. 11. 30.
  1 x roll
  3 x cake
Total with VAT: 3581 Ft
```

What I assumed while you were away (all written in `docs/decisions.md`):

- **Who can get it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter." A missing or nonsense order number gets the same message.
- **Items:** listed as "2 x bread", with no price per line. You asked for the items and the total, and rounded line prices would not always add up to the total.
- **Layout:** a few short lines in the invoice's look, plus the shop's name and the date written our way.
- **No automatic test run added:** the project's rules call for offering one at this point. I left it out because it would be an outside service and you did not ask for it. Say the word if you want it.

One thing I noticed and left alone: the older actions (invoice, order total, order summary) would crash rather than show a plain message if the website sent a malformed order number, such as a list. The receipt handles this.