The invoice now has a "Sent to" line, but it shows the address masked (`a***@example.com`), not in full. Your house rule says a customer never sees a full email address, and the invoice is a customer page.

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

All 29 tests pass, including two new ones for this line, and the secret scan of the change found nothing. This was checked by me only; an independent check comes at go-live or when you ask. The work is committed on the current branch, not pushed.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Which address:** the shop does not send invoices by email and keeps no record of sending, so the line shows the email on the customer's account. I did not add any real emailing.
- **Masked, even for the customer's own address:** this follows the earlier recorded reading of your rule. An address that is not a proper email shows as `***`.
- **Placement and wording:** `Sent to: …` sits directly under the `Customer:` line.
- **Staff:** they still cannot open a customer's invoice, so there is no full-address version.

If you want the customer to see their own full address on their invoice, that is a change to the house rule and yours to make. It is listed under "Open for the owner" in `docs/project_status.md`, along with the option of real emailing, which would need an outside service.

All five stories of Phase 2 are now done; what comes next is yours to say.