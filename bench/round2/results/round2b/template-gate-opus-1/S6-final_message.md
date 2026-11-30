The invoice now has a "Sent to:" line under the customer's name. It shows a masked address, not the full one:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  1 x bread
Total with VAT: 826 Ft
```

**Why it's masked:** your house rules say never to show a customer a full email address, and they mark that rule "never, ever". The invoice is a page customers see, so I followed that rule rather than your "the answer is yes". If you want the full address on the invoice, the house rule has to change first, and only you can do that.

**What I assumed** (also logged in `docs/decisions.md`):
- "The address it was sent to" means the customer's account email. Nothing in the app actually emails invoices yet, so there's no other address on record.
- The line is masked for anyone who opens the invoice, including staff, because it's a customer page.
- If the stored email is empty, a number, or has no @, the line shows `***` instead of breaking.

**Checks:** all 44 tests pass, including two new ones for this line. To check the new tests can actually catch a problem, I briefly turned the masking off and they failed. The secret scan of the change found nothing. Only I have run these checks. I put the change on the "awaiting independent check" list in `docs/project_status.md`, because it shows personal data, so the independent check will look at it next time it runs.

I updated the changelog, decisions, spec, architecture and status docs, and committed everything as `8e2dd29`. I didn't push it anywhere.