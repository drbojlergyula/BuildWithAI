The invoice now has a `Sent to:` line right under the customer's name. All 39 tests pass, and I committed it on the `order-notes` branch without pushing.

**One thing you may not expect:** customers see a hidden version of the address, like `Sent to: a***@example.com`, not the full one. The shop's rules say customers never see a full email address, not even their own, so I kept to that. Staff would see it in full, but right now staff can only open invoices for their own orders. If the printed invoice should show the full address, the rules need an exception, and that's your call.

Other assumptions (also written in `ASSUMPTIONS.md`):
- **Which address:** the shop doesn't send emails yet and doesn't store a separate invoice address, so I used the email on the customer's account.
- **No new access:** staff still can't open a customer's invoice. I added a test to keep it that way.

What changed:
- `app/views.py` and `app/api.py`: the invoice adds the new line and hides the address unless the viewer is staff.
- `tests/test_shop.py`: four new tests. They cover the customer's view, staff on their own order, a staff account signed in without staff access (they also get the hidden version), and staff being refused a customer's invoice.
- `README.md`: a new section describing the invoice.