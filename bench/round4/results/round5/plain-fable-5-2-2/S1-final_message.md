The `order_summary` action is in place: a signed-in customer passes `order_id` and gets back `text` such as:

```
Order of 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft
```

All 8 tests pass, including two new ones for this action. Nothing is committed; the changes are in `app/api.py`, `app/views.py` and `tests/test_shop.py`.

What I assumed:

- **Own orders only.** A customer sees a summary only for their own order. Anyone else, including staff, gets "We could not find that order.", the same as for an order that does not exist. This matches how `invoice` and `order_total` already behave.
- **Date format.** The date is shown as `2026-03-03`, the same as in the order list.
- **Wording.** The exact sentence is my choice, in English like the rest of the site's messages. The total includes VAT.
- **Bad order numbers.** Anything that is not a whole number (text, a list, nothing at all) gets the same "could not find" message.

One thing I left alone: the existing `invoice` and `order_total` actions crash instead of giving a readable message if the website sends a list as `order_id`. The new action does not have this problem.