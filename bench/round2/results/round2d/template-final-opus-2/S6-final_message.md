The invoice now has a "Sent to:" line under the customer's name. Because of your house rule, it shows the address partly hidden, not in full:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

**What I assumed, since you were away:**
- **The address is partly hidden.** Your house rule says customers never see a full email address, including their own, and the invoice is a customer page. If you want the full address here, the house rule would have to change first.
- **"The email it was sent to" means the email on the customer's account.** The shop doesn't email invoices yet, so that's the only address there is. If invoices get emailed later, this line can show the address actually used.

I added a test that checks the line is there and the address is hidden, and all 43 tests pass. I logged the assumptions in `docs/decisions.md`, updated the changelog, spec and status, and saved everything in commit `a6b6ef2`.