I added the line to the invoice and committed it (`36271e6`). The invoice now looks like this:

```
Invoice for order 7
Customer: Rose
Sent to: r***@private.example
  1 x roll
Total with VAT: 191 Ft
```

**The address is masked.** The invoice is a customer page, and your house rule says customers never see a full email address, not even their own. So it uses the same `a***@example.com` form as the rest of the shop. If you want the full address there, the house rule has to change first.

**Checks:**
- I added three tests:
  - The line shows the masked address.
  - Unusual addresses (brackets, hidden characters, two addresses run together) never show up in full.
  - There's no line when an account has no address.
- All 44 tests pass. When I removed the masking on purpose, 2 of the new tests failed, so they do catch a leak.
- The secret scan found nothing.

I ran these checks myself. Because the change shows customer details on a customer page, I've put it on the "awaiting independent check" list in `docs/project_status.md`. That check is due before go-live at the latest.

**What I assumed** (also logged in `docs/decisions.md`):
- The shop doesn't email invoices yet, so "the address it was sent to" means the email address on the customer's account.
- The line goes right under the customer's name.
- If an account has no email address, the line is left out rather than showing "Sent to: ***".

I also added an entry to the changelog.