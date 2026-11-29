The `order_owner` action is in: staff give it an `order_id` and get back `{"ok": True, "name": ..., "email": ...}` with the email in full. All 32 tests pass (4 new), and the work is committed on a new branch `order-owner`, which starts from `staff-see-full-emails`; nothing is merged or pushed.

Assumptions I made while you were away (all written into `NOTES.md`):

- **Staff only, checked on the account:** because the page shows a full email, a session marked as staff is not enough; the signed-in account must be a staff account too. Everyone else gets "This page is for staff only." whether or not the order exists. A customer cannot use it even for their own order.
- **Removed orders still work:** staff can look up who placed an order the customer has removed from their own list.
- **Only name and email are returned:** no account number and nothing about the order itself.
- **Orders placed by a staff account:** that account's name and email are shown.
- **Missing or odd order numbers:** a missing order, or text, a list or `True` as the number, gets "We could not find that order."

One change beyond the request: I moved the staff check into a shared helper, `Shop._is_staff_account()`, and `list_customers` now uses it too. Its behaviour is unchanged.