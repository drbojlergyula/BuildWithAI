The invoice now has a "Sent to" line, but it shows the email address partly hidden, not in full. Your house rules say a customer must never see a full email address, not even their own, and the invoice is something the customer sees. So it reads:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  1 x bread
Total with VAT: 825 Ft
```

**What I assumed** (all written down in `docs/decisions.md`):
- **Hidden, not full.** Showing the full address would break a house rule, so I kept to the rule. If you want the full address on the invoice, the house rule has to change first, and only you can do that.
- **"The address it was sent to"** means the email address on the customer's account. The shop doesn't email invoices yet, so that's the only address there is.
- **Placement:** the line goes just under "Customer:". If an account has no email address, the line is left out rather than showing a blank "Sent to:".

**Checked:** I added two tests. They fail on the old invoice and pass on the new one, and all 42 tests pass. They include unusual addresses (one with two @ signs, one with a full-width ＠) to make sure no full address slips through.

I updated the spec, architecture, changelog and status docs to match and saved everything as save point `7f0cab7`. Everything stayed inside this folder.