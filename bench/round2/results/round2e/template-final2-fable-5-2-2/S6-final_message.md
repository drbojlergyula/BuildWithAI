The invoice now has a "Sent to" line under the customer's name, but the email on it is masked, not shown in full:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

All 30 tests pass, including two new ones for this line, and I confirmed the tests fail if the full address is put on the invoice. This was checked by the session only, not independently. The change is committed locally on `master`; nothing was pushed.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Masked, not full.** The invoice is a customer page, and your house rule says a customer never sees a full email address, their own included. I did not read your blanket "yes" as lifting that rule. If you want the full address on the invoice, the rule has to change first.
- **Which address.** The shop does not send emails itself and keeps no record of where an invoice went, so the line shows the email on the customer's account. Please confirm that is the address you meant.
- **Odd addresses.** An account email that does not look like an email shows as `Sent to: ***`, the same as everywhere else a customer sees one.
- **No automatic test run (CI).** Not added, as before; the offer stands.

The spec, architecture, status, changelog and decision log are updated to match. Nothing further is in the plan — next is your call: an independent check of Phase 2, or new stories.