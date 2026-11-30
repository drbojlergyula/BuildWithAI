The invoice now has a line showing the email address it was sent to, and it's committed.

**What it looks like:**
```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  1 x bread
Total with VAT: 826 Ft
```

**What I assumed (also written in `docs/decisions.md`):**
- **The address is shown hidden, not in full.** Customers read the invoice, and your house rules say customers never see a full email address. So it shows the first letter, three stars and the domain. If an address is too broken to shorten that way, the line shows only `***`.
- **"Sent to" means the email on the customer's account.** The shop doesn't record where each invoice was actually sent, so the account email is the only one available.
- **Where the line goes:** right under the customer's name.

**Checks:** All 36 tests pass, including two new ones for this line. I also briefly changed the invoice to show the full address, and three tests failed as they should, so the tests do catch a full address showing. A scan of the change found no passwords or keys.

**Not checked independently yet:** This change puts customers' personal details on a page they see, so I added it to the "Awaiting independent check" list in `docs/project_status.md` (commit `81b0f0a`). It has only been checked by me; the independent check runs before launch (`/go-live`) or whenever you ask.

I also updated the changelog, the project status (Phase 2, item 5) and the architecture notes.