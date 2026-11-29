I added the line. The invoice now reads:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  1 x bread
Total with VAT: 826 Ft
```

The change is in `invoice_text` in `app/views.py`. I added one test for it in `tests/test_shop.py`, and all 34 tests pass. I committed it on the current branch, `order-owner`, as `cf4ebe3`.

**What I assumed:**
- **The address is masked, not shown in full.** Customers open and print the invoice. The README says customers must never see a full email address, not even their own, so it shows as `a***@example.com`. If staff need the full address, it should go on a separate staff-only page.
- **"Sent to" means the customer's account email.** The shop doesn't record where an invoice was actually sent, so I used the email on the account that placed the order. If invoices can go to a different address, that address would need to be stored first.
- **The line sits right under the customer name**, worded "Sent to:".