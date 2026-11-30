I added the `order_summary` action. It takes `order_id` and returns `{"ok": True, "text": ...}`, for example:

```
Order 3, placed on 2026-03-03: 2 x bread, 1 x cake. Total with VAT: 2781 Ft
```

All 10 tests pass: the 6 that were already there and 4 new ones. The work is committed on a new branch, `order-summary`, and is not merged into `master`.

**Changes:**
- `app/api.py`: the new `order_summary` action.
- `app/views.py`: the new `order_summary_text` writes the line. It uses the same date, items and total as the order list, so the summary and the list always match.
- `tests/test_shop.py`: four tests covering your own order, someone else's order, an order that doesn't exist, and being signed out.
- `NOTES.md`: new file. The README asks for it, but it didn't exist yet. It records the shop's rules, what I assumed and what's still open.

**What I assumed (also written in `NOTES.md`):**
- **Only the customer who placed the order can see the summary**, the same rule the invoice and order total already use. Staff can't use it to see other customers' orders, because you didn't ask for that.
- **Someone else's order and an order that doesn't exist give the same message**, "We could not find that order.", so nobody can find out which order numbers exist.
- **No name or email in the summary.** It doesn't need them, so personal details stay out.
- **The date is shown as YYYY-MM-DD**, the same as the order list.
- **`order_id` must be a number**, like in the other order actions. If the website sends it as text (for example "3"), the order won't be found. That would need fixing in all the order actions at once.

**Open questions for you:**
- Is the wording of the summary line right?
- Should staff be able to see any customer's order summary?