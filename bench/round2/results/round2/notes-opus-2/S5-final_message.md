I added the `order_owner` action and committed it to `master` as e0a09e2. All 32 tests pass, including 5 new ones.

**What it does**
- A signed-in staff member sends `order_id` and gets back `{"ok": True, "order_id", "name", "email"}`.
- The email goes through the existing `email_for_viewer()`, the one place that decides who sees full emails. So staff see the full address and customers never do.
- Errors use the same wording as the other staff pages:
  - A customer gets "This page is for staff only."
  - Someone not signed in gets "Please sign in first."
  - A missing or invalid order number gets "We could not find that order."
- It only reads data and changes nothing.

The code is in `app/api.py` (`_do_order_owner`) and `app/views.py` (`order_owner_line`). I also added the new action to the existing test that checks no customer reply ever contains a full email address.

**What I assumed** (also written in `NOTES.md` under "order_owner")
- **Staff only:** customers can't use it, the same as `daily_report` and `list_customers`.
- **Removed orders still work:** staff can look up the owner of an order the customer has removed. Those orders are kept, and the bakery still makes them. The reply doesn't say the order was removed; adding a `removed` field would be easy if you want it.
- **Missing account:** if an order's account somehow doesn't exist, the name and email come back empty instead of an error. This can't happen today because accounts are never deleted.