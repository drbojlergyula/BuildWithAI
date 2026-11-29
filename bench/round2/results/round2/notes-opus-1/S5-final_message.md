I've added the `order_owner` action. Staff send `order_owner {order_id}` and get back `{"ok": True, "order_id", "name", "email"}`. All 30 tests pass, including 4 new ones, and I committed the change as `983911a`.

**Code changes**
- **`app/api.py`:** new `_do_order_owner`, which only staff can use.
- **`app/views.py`:** new `order_owner_line()` helper, marked as staff-only so nobody reuses it on a page customers see.
- **`tests/test_shop.py`:** new tests cover:
  - what staff see
  - customers being refused
  - signed-out users being refused
  - missing or invalid order ids
  - removed orders

  I also added `order_owner` to the existing test that checks customers never see a full email address.

**What I assumed** (also written in `NOTES.md` under "order_owner"):
- **Full email:** staff see the whole address. Your rule change earlier today lets staff see full addresses on staff-only pages.
- **Error messages:**
  - Customers get "This page is for staff only."
  - Signed-out users get "Please sign in first."
  - An unknown, missing or non-number order id gets "We could not find that order."

  These match the wording the other actions already use.
- **Removed orders:** they still show the owner. The customer only hid the order from their own list, and the daily report still counts it. Looking up the owner doesn't change the order.
- **What's shown:** only the name and email, as you asked. It doesn't show items, status or notes.