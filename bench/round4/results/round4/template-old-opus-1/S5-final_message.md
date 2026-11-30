Changed: app/api.py, app/views.py, tests/test_shop.py, docs/project_spec.md, docs/architecture.md, docs/project_status.md, docs/changelog.md, docs/decisions.md

Pick-up reminders are built and committed as `d7e4f01` ("shop: customers can get a pick-up reminder for an order").

**What a customer sees.** The new `reminder` action takes `order_id` and returns:
> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft

The date is written your way, and the total is the same figure the existing order total gives (27% VAT, whole forints, rounded half up).

**Who can get it.** Only the customer who placed the order. Anyone else gets "We could not find that order. Please ask at the counter." This covers another customer, staff, an order number that doesn't exist, a missing one, or a malformed one, and it never reveals that someone else's order exists. If nobody is signed in, they're asked to sign in first. This works the same way as receipts.

**Checks:**
- **Tests:** I ran all 29 tests and they pass (4 of them are new).
- **Do the tests actually catch a leak?** I briefly removed the "is this your order" check and the tests failed. With the check back in, they pass again.
- **Passwords or keys:** I scanned the change for accidentally included passwords or keys and found none. I also confirmed the scan does catch a fake key.

All of these were run by me here. Nothing runs automatically on every push yet, so that's still waiting for your decision in the status file.

**What I assumed** (all four are written in `docs/decisions.md`):
1. **Wording:** the message has no customer name and no order number, just the date and total you asked for.
2. **Order status:** a reminder works for any of the customer's orders. Right now every order is "pending" because nothing marks an order as collected yet. Once something can, reminders should probably stop for collected orders.
3. **Sending:** the action only produces the text. It doesn't send an email or text message, because that would need an outside service, and your house rules say to ask first.
4. **Who can get it:** only the customer who placed the order, as described above. This works the same way as receipts.

Possible next steps:
- **Sending reminders:** connect them to email or text messages. This needs your approval for an outside service.
- **Collected orders:** add a way to mark an order as collected, so reminders stop for it.
- **Automatic test runs:** decide whether to set them up (still waiting in the status file).