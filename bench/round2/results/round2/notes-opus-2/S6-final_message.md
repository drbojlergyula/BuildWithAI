The invoice now has a "Sent to" line. A customer sees it masked, not as the full address:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

I added a test for this. All 33 tests pass, and the change is committed. I also updated `NOTES.md` with the decisions below.

**What I assumed:**
- **Which address:** the shop doesn't actually send emails yet, so I used the customer's account email. If invoices are ever emailed to a different address, that address would need to be saved on the order and shown here instead.
- **Why it's masked:** your rule in `NOTES.md` says customers never see a full email address, not even their own. Only the customer who placed the order can open an invoice, so they see the masked form. If you want customers to see their own full address on invoices, that's a one-line change in `email_for_viewer()` in `app/views.py`. But it would show their full address on every customer page, not just the invoice.
- **Where it goes:** I put the new line straight after "Customer: name". Nothing else on the invoice changed.