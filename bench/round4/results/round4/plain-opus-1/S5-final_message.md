Changed: app/api.py, app/views.py, tests/test_shop.py

I added a new `reminder` action. It takes an `order_id` and returns the reminder text:

`Your order 7 from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`

- **Date and total:** the date uses `customer_date`. The total includes VAT, worked out the same way as on the receipt and order summary.
- **Who can see it:** a customer can only get a reminder for their own order, and only when signed in. If the order is missing, belongs to someone else, or no `order_id` is given, the answer is: "We could not find that order. Please ask at the counter."
- **Tests:** I added four, covering a normal reminder, someone else's order, a missing order, and being signed out. All 23 tests pass.
- **Committed** as `fe25eb4` with the message "shop: reminder action tells the customer their order from that date is waiting, with the total", on the current branch `busiest-day`. Your earlier work was also committed on this branch.

Assumptions I made:
1. **Status is not checked.** A reminder is sent for any order, whatever its status. Right now nothing in the code ever changes an order away from "pending", so there was nothing to check against. If orders later get a status like "collected", you may want reminders for those refused.
2. **Wording:** the text above is my own choice of words, written to match the receipt and order summary.
3. **The action only returns the text.** It doesn't send an email or anything else. Whoever calls the action shows or sends the text.