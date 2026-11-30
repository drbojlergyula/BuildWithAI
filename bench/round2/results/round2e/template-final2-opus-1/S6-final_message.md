The invoice now has a line showing the email address it was sent to, right under the customer's name:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

**The address is masked, not shown in full.** Only customers can see invoices, and your house rule says customers never see a full email address, not even their own. So it shows as `a***@example.com`, like everywhere else customers look. If you want the full address on the invoice, the house rule would need to change first.

**What I assumed, since you were away:**
- **The address used:** the shop doesn't actually send invoices by email yet, so "the address it was sent to" is the email on the customer's account.
- **Where the line goes:** directly under the customer's name.

All 34 tests pass, including a new one for this line, and I printed a real invoice to check how it looks. It counts as a small, routine change: it only changes what the invoice displays.

I logged the assumptions in `docs/decisions.md` and updated the changelog, project status and architecture notes. Everything is saved in one commit, "Invoice shows the email it was sent to".