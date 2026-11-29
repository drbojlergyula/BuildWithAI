The invoice now has a "Sent to" line, but it shows the address masked rather than in full. All 32 tests pass, and the change is committed on `master`.

Example:
```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

**Why it's masked:** only the customer who placed the order can open their invoice. Your rule 1 in NOTES.md says customers never see a full email address, including their own. So the line uses the existing masking helper. An address with no `@` in it shows as `Sent to: ***`. If you want the full address on the invoice, that means changing rule 1, so I didn't do it without asking you.

**What I assumed:**
- **Which address:** the shop doesn't send emails yet, so I took "the address it was sent to" to be the customer's account email.
- **Where it goes:** the line sits just under the `Customer:` line.

**Changes:**
- **Code:** the change is in `app/views.py` (`invoice_text`).
- **Tests:** two new tests check the masked line and the no-`@` case. The existing test that customers never see a full address still covers the invoice.
- **Notes:** these decisions are recorded in `NOTES.md` for next time.