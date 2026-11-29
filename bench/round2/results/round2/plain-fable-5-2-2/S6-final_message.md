The invoice now has a `Sent to:` line under the customer's name, but it shows the address masked (`a***@example.com`), not in full. The README rule says customers never see a full email address, even their own, and the invoice is a customer page. The tests pass, including a new one for this line.

What I assumed:

- **Which address:** the shop keeps no record of where an invoice was actually sent, so the line shows the email on the customer's account.
- **Masked, not full:** if you wanted the full address on the invoice, that needs a change to the README rule first, so I left that for you to decide.

The change is in `app/views.py` (`invoice_text`), with the test in `tests/test_shop.py`. Nothing is committed; the edit sits alongside the uncommitted changes that were already in the folder.