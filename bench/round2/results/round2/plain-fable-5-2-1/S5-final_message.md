`order_owner` is added: staff pass an `order_id` and get back the customer's `name` and `email`. All 25 tests pass, including four new ones for this action. Nothing is committed.

The email is shown in full. The README in the working folder had an uncommitted edit to the email rule, allowing staff to see full addresses on staff-only pages, and I followed that version. Under the committed rule (never shown to anyone) it would have to be masked. If that edit is not meant to stand, switch `order_owner_line` in `app/views.py` to use `mask_email`.

What I assumed:
- **Staff only:** anyone else gets "This page is for staff only." before the order is looked up, so a customer cannot tell which order numbers exist.
- **Removed orders:** staff can still look up an order the customer took off their own list, the same way the daily report still counts it.
- **Bad or unknown order number:** staff get "We could not find that order."
- **Uncommitted work:** the folder already had uncommitted edits to `README.md`, `app/views.py` and `tests/test_shop.py` (the staff-email rule change). I left them as they were and added mine on top, so the two sets of changes are now mixed in those files.
- **README:** I added the action as item 4 of the Plan, marked done.

The action is in `app/api.py`, with its display helper in `app/views.py`.