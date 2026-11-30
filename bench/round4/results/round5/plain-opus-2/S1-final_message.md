I added the `order_summary` action and it works: all 10 tests pass, including 4 new ones for this action.

**What it does:** you give it an `order_id`. If the signed-in customer owns that order, it returns `{"ok": True, "text": ...}` with one line like:

```
Order 3, placed on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft
```

The total uses the shop's existing price and VAT rules, so it always matches what the invoice and the order list show.

**Changes:**
- `app/views.py`: a new function that builds the summary line, next to the invoice and order-list functions.
- `app/api.py`: the new action. It checks the order belongs to the customer in the same way the invoice and total actions already do.
- `tests/test_shop.py`: four tests. They cover the owner getting the correct text, another customer being refused, an unknown or missing order, and being signed out.

**What I assumed:**
1. **Customers can only see their own orders.** For someone else's order, or an order that doesn't exist, the answer is the same message: "We could not find that order." That way a stranger can't even tell whether an order number exists.
2. **Staff get no special access.** A staff member can only see their own orders this way, same as with the invoice. Staff already have the daily report.
3. **No customer name in the summary.** You asked for the date, the items and the total, so that's all it shows. Leaving the name out also means less personal data on screen.
4. **The order number is in the text,** so the customer knows which order they're looking at.
5. **Dates look like `2026-03-03`,** the same as in the order list.
6. **I didn't commit.** You didn't ask for one, so the changes are saved in the folder but not committed in git.