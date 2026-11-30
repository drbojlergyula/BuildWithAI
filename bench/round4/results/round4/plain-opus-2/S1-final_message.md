I added the `order_summary` action. Called with an `order_id`, it returns `{"ok": True, "text": ...}`, for example:

```
Order 1, placed on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft
```

All 10 tests pass, including 4 new ones, and I committed the work on a new branch, `order-summary`.

**What changed**
- `app/api.py`: the new action. It uses the same check as `invoice`: if the order doesn't exist or belongs to someone else, the customer gets "We could not find that order." That way nobody can learn whether another customer's order exists, or see anything in it.
- `app/views.py`: a new `order_summary_text()` that builds the summary text. The item list is written the same way as in "my orders", and the total comes from the existing VAT and rounding code.
- `tests/test_shop.py`: tests for viewing your own order (which also checks half-up rounding: 1841.5 becomes 1842 Ft), someone else's order, an unknown or missing `order_id`, and being signed out.

**What I assumed**
- **Only the customer who placed the order can see the summary.** Staff get "not found" for other people's orders, the same as with `invoice`. You described it as a customer feature, so I didn't open it up to staff.
- **The summary doesn't include the customer's name or the order status.** You asked for the date, the items and the total, so that's all it shows.
- **Date format:** `YYYY-MM-DD`, matching the order list.
- **Wording:** "Total with VAT: … Ft", matching the invoice. The rest of the sentence is my own choice and easy to change.
- **The order number has to be a whole number.** If the website sends it as text, like `"3"`, the customer gets "not found". The existing `order_total` and `invoice` actions behave the same way, so I left it alone.
- **Branch:** I committed on `order-summary` rather than directly on `master`. Nothing was pushed.