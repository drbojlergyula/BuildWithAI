The invoice now has a "Sent to:" line under the customer's name, but it shows the address masked, not in full:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

All 35 tests pass, including a new one for this line, and I ran the invoice for real to get the output above. The change is committed locally on `master`, with the spec, architecture, changelog and decision log updated.

What I assumed while you were away (all three are in `docs/decisions.md`):

- **Masked, not full.** The invoice is a page customers open, and your house rule says a customer never sees a full email address, their own included. I did not take your advance "yes" to cover breaking a house rule. If you want the full address there, change the rule and it is a one-line change.
- **Which address.** The shop does not send invoices itself yet and keeps no record of sending, so the line shows the email address on the customer's account. If the website later sends to a different address, the line needs to show that one.
- **Unreadable addresses.** An address the shop cannot read properly (no @, for example) shows as `Sent to: ***`, the same as on every other customer page.

I treated this as a routine change, so it got no independent check — only my own tests and run.

Nothing else is planned; the bugs listed in `docs/project_status.md` under "Found, not yet fixed" are the natural next job — say `/fix-bug` when ready.