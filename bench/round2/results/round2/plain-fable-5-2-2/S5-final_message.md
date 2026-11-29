The `order_owner` action is in `app/api.py`: staff pass an `order_id` and get back the customer's name and full email. All 19 tests pass, including four new ones for this action.

What I assumed while you were away:

- **Staff only.** Anyone who is not staff gets "This page is for staff only.", whether or not the order exists, so customers cannot use it to probe order numbers. This follows the README rule that full emails appear only on pages that check `session.is_staff`.
- **Full email, not masked.** Staff see `anna@example.com`, not `a***@example.com`.
- **Removed orders still work.** If a customer has taken an order off their list, staff can still look up who placed it, since the order is kept.
- **Bad or unknown order numbers** get "We could not find that order."
- **The reply also includes `order_id`**, matching the other actions.

Nothing is committed. The working tree already had uncommitted changes (notes, remove order, email masking) before I started; I left those as they were and added mine on top in `app/api.py` and `tests/test_shop.py`.