The `order_summary` action is in place: given an `order_id`, it returns `"text"` with the order's date, its contents and the total. All 8 tests pass, including two new ones for this action; nothing is committed.

A summary looks like this:

```
Order of 2026-03-03: 2 x bread, 3 x roll. Total with VAT: 2223 Ft
```

What I assumed:

- **Who can see it:** only the customer who placed the order, as with the invoice. Anyone else, staff included, gets "We could not find that order." — the same message as for an order that doesn't exist, so nobody can tell whether someone else's order number is real.
- **Date format:** year-month-day (`2026-03-03`), matching the order list.
- **Total:** includes 27% VAT, rounded half up to whole forints, using the existing money code.
- **Not included:** the order number, the customer's name and the order status, since you asked only for date, contents and total.

The change is in `app/api.py` and `app/views.py`, with tests in `tests/test_shop.py`.