The invoice now has a "Sent to:" line, but it shows the address hidden, like `Sent to: a***@example.com`, not the full address.

**Why it's hidden:** your house rule says a customer is never shown a full email address, not even their own. The invoice is something the customer prints, so I applied the same hiding used everywhere else customers look. If you want the full address on the invoice, that's a change to the house rule, and it's a one-line change in the code.

**Example invoice:**
```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  1 x bread
Total with VAT: 825 Ft
```

**Checks:** all 47 tests pass, including a new one that checks the address is hidden on the invoice. I also tried the full address briefly, and the tests failed as they should, so they really do catch a full address getting through.

**What I assumed** (written in `docs/decisions.md`):
- The shop doesn't send emails yet, so "the address it was sent to" means the customer's account email.
- I kept the address hidden rather than showing it in full, as explained above.

The change is in `app/views.py`, with the new test in `tests/test_shop.py`. I updated the changelog, spec, architecture and status docs and committed everything as one save point.