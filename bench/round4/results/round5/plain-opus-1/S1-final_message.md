I added the `order_summary` action. All 9 tests pass, including 3 new ones.

**What it does:** a customer sends `order_id` and gets back something like:

```
{"ok": True, "text": "Order 3 of 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft"}
```

The total includes 27% VAT, rounded half up, so it always matches what `order_total` and the order list show.

**Privacy:** customers can only see their own orders. If they ask for an order that isn't theirs, or one that doesn't exist, they get the same message: "We could not find that order." That way nobody can use this action to find out whether someone else's order exists. People who aren't signed in are refused too.

**Changes:**
- `app/views.py`: a new function builds the summary text. It reuses the order-list row, so the date, items and total always match the order list.
- `app/api.py`: the new action, with the same ownership check that `invoice` and `order_total` use.
- `tests/test_shop.py`: tests for the summary itself, for asking about someone else's order, and for being signed out.

**Assumptions:**
1. **Wording:** the text reads "Order N of YYYY-MM-DD: …. Total with VAT: X Ft", with the date in the same format the order list uses. It's easy to change if you'd like different wording.
2. **Staff can't see other customers' summaries.** I followed `invoice` here, which also only works for the order's owner. Nothing in the request said staff need this.
3. **`order_id` has to be a whole number,** as in the other actions. If the website sends it as text, the customer gets "We could not find that order" and doesn't see an error.
4. **Committed on a new branch.** The work is one commit on a branch called `order-summary`, and `master` is unchanged. Nothing was pushed.