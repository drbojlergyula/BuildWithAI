Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`

The receipt is built and committed on `master` (`03e4dae`, message starts with `shop:`). All 15 tests pass, run by me with `python3 -m unittest -q`; nothing runs them automatically yet.

A customer calls the `receipt` action with `order_id` and gets back `text` like this:

```
Corner Bakery
Date: 2026. 11. 30.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

What I assumed, all written into `docs/decisions.md`:

- **Layout:** items are listed as "2 x bread" with one total at the end. There is no price per item, no separate VAT amount, no customer name and no order number, because you named only the shop's name, date, items and total.
- **Not a tax document:** this is a plain receipt for the customer, not an official VAT invoice.
- **Who can get it:** only the customer who placed the order. Staff, other customers and odd order numbers all get the same refusal, the same way the order summary works.
- **Refusal wording:** "We could not find that order. Please ask at the counter." It is a new message, so it carries the house-rule ending.

One known problem carries over: `place_order` still accepts bad orders (unknown product, negative quantity), and the receipt fails or shows a wrong total for those, just like the invoice and summary do. It was already on the status list waiting for you.

Questions for when you are back (also in `docs/project_status.md`):

1. Should each receipt line show its price, or is the single total enough?
2. Shall I set up a free automatic check that runs the tests on every change? I did not add it, since it is a new piece of setup and worth your say.