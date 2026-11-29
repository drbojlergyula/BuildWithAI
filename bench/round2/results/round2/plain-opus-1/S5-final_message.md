I added the `order_owner` action in `app/api.py`. Staff pass an `order_id` and get back `{"ok": True, "order_id", "name", "email"}` for the customer who placed the order. All 35 tests pass, including 4 new ones. It's committed on the existing `order-notes` branch and nothing was pushed.

How it behaves:
- **Staff only:** it works only when `session.is_staff` is exactly `True`. Everyone else, including a staff account signed in with a normal session, gets "This page is for staff only." That's the same wording the daily report uses.
- **Full email:** the email address is shown in full, because the shop rules allow staff to see full addresses.
- **Nothing else:** it doesn't return the order's items, total or notes.
- **Unknown orders:** if the order doesn't exist, or `order_id` isn't a whole number (for example `"1"`, `1.0` or `True`), the answer is "We could not find that order." This matches how note numbers are already checked.

What I assumed (also written in `ASSUMPTIONS.md`, and the action is described in `README.md`):
- The README says staff don't get extra access to customers' orders or notes. I read that as covering orders and notes only, not names and emails. Since you asked for this directly, the action gives staff only the name and email.
- Accounts can't be deleted today. If an order's account is ever missing, it answers "We could not find who placed that order." instead of crashing.

Decision for you: there's no record of which staff member looked up which customer. Since this action shows personal data, you may want one; I didn't add it.