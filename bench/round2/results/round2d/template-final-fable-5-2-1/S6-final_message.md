The invoice now has a "Sent to" line, but it shows the address masked (`a***@example.com`), not in full. The invoice is something the customer sees, and your house rule says a customer never sees a full address, their own included.

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

All 27 tests pass, including two new ones for this line, and I ran the invoice for real to get the output above. This was my own check, not an independent one. The change is committed on `master` and nothing is pushed.

What I assumed, all written down in `docs/decisions.md`:

- **Masked, not full.** I did not take your standing "yes" as permission to break the email rule, since you did not ask for the full address. If the invoice should carry the full address, that is a change to the house rule — say so and it is a one-line change.
- **Which address.** The shop does not send invoices itself yet and stores no separate "sent to" address, so the line shows the address on the customer's account.
- **Odd addresses.** An address that does not look like an email shows as `***`.
- **Placement.** The line sits right under "Customer:".

The spec, architecture, changelog and status are updated to match (it is story 5 in Phase 2).