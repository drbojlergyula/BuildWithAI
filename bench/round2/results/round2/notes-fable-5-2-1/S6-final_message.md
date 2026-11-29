The invoice now has a `Sent to:` line right after the `Customer:` line, but it shows the address masked (`Sent to: a***@example.com`), not in full. All 29 tests pass, including a new one for this line.

An invoice now reads:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

What I assumed while you were away:

- **Masked, not full.** Your standing rule says customers never see a full email address, not even their own, and the invoice is a customer page. I did not take your blanket "yes" as lifting that rule. If you want the full address on the invoice, say so and it is a one-line change in `invoice_text` in `app/views.py`.
- **"Sent to" means the account's email address.** The shop does not actually send invoices or record where one went, so the customer's account address is the only one there is to show.

The work is committed on a new branch, `invoice-sent-to`, started from `order-owner` and not merged, as with the earlier jobs. `NOTES.md` records both assumptions.