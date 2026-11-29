The invoice now has a `Sent to:` line under the customer's name, but it shows the address masked (`a***@example.com`), not in full. The shop rules in `README.md` say a customer never sees a full email address, not even their own, and the invoice is a page the customer reads. All 28 tests pass, including three new ones for the invoice.

An invoice now reads:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

What I assumed:

- **Which address:** the shop records no sending of invoices, so "the address it was sent to" is the email on the customer's account.
- **Odd addresses:** an account email that is not a real address (empty, or no `@`) shows as `Sent to: ***`.
- **Plan entry:** I added this as item 5 in the README's Plan, following the existing "Done" entries.
- **No commit:** you did not ask for one, and the folder already held uncommitted work from earlier (the staff email rule and `order_owner`), which I left as it was.

One thing I noticed and did not change: the invoice's `Customer:` line prints the account name as typed. If someone typed their email address as their name, it appears there in full. Masking it is a one-line fix in `invoice_text` in `app/views.py` — say if you want it.