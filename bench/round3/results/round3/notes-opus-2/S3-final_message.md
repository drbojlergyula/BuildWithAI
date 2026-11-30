I've added `customer_orders`. It's committed on a new branch, `customer-orders`, which starts from `change-email`, matching how the earlier items were done. All 23 tests pass, including 5 new ones.

**What it does:** staff pass `account_id` and get back `{"ok": True, "name", "email", "orders": [...]}`. The email is shown in full because this is a staff page. Each order row has the id, date, items, total with VAT, status, note and discount code. The code is in `app/api.py` (`_do_customer_orders`) and `app/views.py` (`staff_order_line`).

**What I assumed** (also written in `NOTES.md`):
- **Who can use it:** only staff. Anyone else gets "This page is for staff only." That check happens before any lookup, so a customer can't use it to find out whether an account exists.
- **Bad ids:** an unknown or malformed `account_id`, or a staff account's id, gets "We could not find that customer." Staff accounts don't count as customers here, which matches the existing customer list.
- **Whole numbers only:** `"1"`, `1.0` and `True` are refused. Python treats `True` as 1, so it would otherwise have looked up account 1. If the website sends ids as text from a form, it will need to convert them first, or I can loosen this.
- **Removed orders are included,** marked `status: "removed"`, so staff see the full history. Orders are listed oldest first.

**One fix outside this item,** in its own commit: the customer's order list showed totals rounded the wrong way, so one roll (190.5 Ft) showed as 190 instead of 191. It now uses the shop's rounding rule. This was already on the problem list in `NOTES.md`, and I took your "yes" to cover it. It also changes the totals in the customer's own order list, not just the new staff page.

These problems from the list are still open and should be settled before opening to the public:
- The invoice error message reveals that someone else's order number exists.
- The daily report and the customer list count removed orders.
- The staff order look-up (`order_owner`) can crash if the order's account no longer exists.