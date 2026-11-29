The invoice now has a `Sent to:` line right under the customer's name, but the address is masked: `Sent to: a***@example.com`. Your rule 1 in `NOTES.md` says customers never see a full address, their own included, and names invoices explicitly, so I did not show it in full.

All 33 tests pass, including a new one for this line. The change is committed on a new branch `invoice-email` (starting from `order-owner`), not merged and not pushed.

What I assumed, also written down in `NOTES.md`:

- **Masked, not full:** if you wanted the customer to see their own full address on the invoice, rule 1 has to change first; say so and it is a one-line change in `app/views.py`.
- **Which address:** the shop keeps no record of where an invoice was sent, so the line shows the email on the customer's account as it is now. If the address can change after sending, the one used at the time would need to be stored with the order.
- **Nothing else changed:** there is no staff version of the invoice with the full address.