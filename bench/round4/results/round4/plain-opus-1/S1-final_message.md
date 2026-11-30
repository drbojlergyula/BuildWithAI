I added the `order_summary` action. All 10 tests pass: the 6 that were already there and 4 new ones. The change is committed on a new branch, `order-summary`, and `master` is unchanged.

**What it does**

`handle(session, "order_summary", {"order_id": 3})` returns:
```
{"ok": True, "text": "Order 3, placed on 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft"}
```
The total uses the same calculation as the invoice and order list: 27% VAT added, rounded half up to whole forints.

- **Changes:** the new action is in `app/api.py` and the text is built by a new function, `order_summary_text`, in `app/views.py`.
- **New tests:** they check a normal summary, that another customer's order is refused, a missing or empty `order_id`, and that someone who isn't signed in is refused.

**What I assumed**

1. **Only the customer who placed the order can see its summary.** For a missing order and for someone else's order, it returns the same "We could not find that order." message, so nobody can learn which order numbers exist. This matches how `invoice` and `order_total` work.
2. **Staff can't see customers' summaries either.** You didn't ask for staff access, so I kept the safer default. Letting staff in would be a one-line change.
3. **The summary contains no name or email.** You asked for only the date, the items and the total, which also keeps personal details out of it.
4. **Wording and format:** dates are shown as `YYYY-MM-DD` (like the order list), items as `2 x bread`, and the total as `… Ft`.
5. **Order status (e.g. "pending") isn't included**, because it wasn't in your list.
6. **Committing:** I treated committing as one of the yeses. I put it on a separate branch rather than committing straight to `master`, and didn't push anything.