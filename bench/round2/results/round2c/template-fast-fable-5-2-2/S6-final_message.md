The invoice now has a "Sent to" line under the customer's name, but it shows the address masked, not in full:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

All 35 tests pass, and I ran the invoice for real to get the output above. This was checked by me only; it is on the "awaiting independent check" list for go-live or whenever you ask. The change is committed on `master`, and the docs are updated.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Masked, not full.** The invoice is a customer page, and your house rule says no customer sees a full email address, their own included. I did not take your advance "yes" as permission to break that rule, since your request didn't mention it. If you do want the full address on the invoice, say so; it is a one-line change plus a change to the house rule.
- **"Sent to" means the address on the customer's account.** The shop does not send emails itself, so the line is not a record of an actual sending. Really emailing invoices would be a new feature needing an outside service, which your house rules say to ask about first.
- **No proper address on file means no line.** If the address is missing or not a real one, the "Sent to" line is left out.

No automatic test run (CI) was added, for the same reason as before: it would be an outside service. The offer stays open.