I added the `order_owner` action. Staff give it an `order_id` and get back `{"ok": True, "order_id", "name", "email"}`, with the customer's full email address. All 33 tests pass. I committed it as `5cf1dc4` on a new branch, `order-owner`, made from `list-customers`. Nothing is pushed.

**How it behaves**
- **Staff only.** Anyone who isn't staff gets "This page is for staff only." That check runs before the order is looked up, so a customer can't use this action to find out whether an order exists.
- **Emails:** under the shop rules, staff may see full addresses. The display helper (`order_owner_line` in `app/views.py`) hides the address by default (`a***@example.com`). It shows the full address only when the action asks for it, and the action only does that after the staff check. This matches how the customer list already works.
- **Tests:** the new tests cover the normal lookup, a missing order, staff-only access, signed-out users, and the default email masking. I also added `order_owner` to the test that checks customers never see a full email anywhere.

**What I assumed**
- **Removed orders:** staff can still look up who placed an order the customer removed from their own list, since removed orders are kept.
- **Missing order:** a missing order, or one whose customer account no longer exists, gets the usual "We could not find that order."
- **Branch:** I put the work on a new branch rather than adding to `list-customers`.