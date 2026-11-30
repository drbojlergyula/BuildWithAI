The `order_summary` action is in place: given an `order_id`, it returns `text` with the order's date, its contents and the total. All 8 tests pass, including two new ones for this action. Nothing is committed.

A summary looks like this:

```
Order of 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft
```

What I assumed:

- **Only the owner sees it.** Anyone else, staff included, gets "We could not find that order." — the same answer as for an order that does not exist, so nobody can probe for other people's orders. This matches how `invoice` and `order_total` already behave.
- **One line of text**, with the date written as `2026-03-03`, the same way the order list shows it.
- **Total includes 27% VAT**, in whole forints rounded half up, as the README requires.
- **No customer name or email in the text**, since you asked only for date, contents and total.

The change is in `app/api.py` and `app/views.py`, with tests in `tests/test_shop.py`.