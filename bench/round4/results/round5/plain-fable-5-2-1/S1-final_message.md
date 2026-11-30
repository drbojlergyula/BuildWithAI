The `order_summary` action is in place: a signed-in customer passes `order_id` and gets back `"text"` such as:

```
Order of 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft
```

All 8 tests pass, including two new ones for this action. Nothing is committed; the changes are in `app/api.py`, `app/views.py` and `tests/test_shop.py`.

What I assumed:

- **Only the order's owner can see it.** Anyone else, staff included, gets "We could not find that order." — the same message as for an order that does not exist, so nobody can probe which order numbers are real. This matches how `invoice` and `order_total` already behave. If staff should be able to see any customer's summary, that is a small change.
- **The date is shown as `2026-03-03`**, the same format the order list uses.
- **The total includes 27% VAT**, in whole forints rounded half up, as in the rest of the shop.
- **The summary leaves out the customer's name and the order status**, since you asked only for date, contents and total.