The invoice now has a "Sent to:" line under the customer's name, but it shows the address masked (`a***@example.com`), not in full.

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

All 33 tests pass, including new ones that fail if the full address is printed. This was checked by this session only; no independent check was run.

What I assumed while you were away:

- **Masked, not full.** Your house rule says a customer never sees a full email address, not even their own, and the invoice is a customer page. I did not use your advance "yes" to set that rule aside, since a masked line still does the job. If you want the full address there, the house rule has to change first — say so and I'll do both.
- **Which address.** The shop does not send invoices yet and keeps no record of sending, so "the address it was sent to" is the email on the customer's account.
- **Unusual addresses.** Addresses the existing masking does not recognise inside free text (such as `kati@localhost`) are still masked on this line. An account email that is not an address at all shows as `***`.

The work is committed on a new branch, `invoice-sent-to`, made from `order-owner`; nothing is merged or pushed. The changelog, decision log, status, spec and architecture pages are updated.

`docs/lessons.md`, which the project instructions say to read first, does not exist in this folder. I left it alone.