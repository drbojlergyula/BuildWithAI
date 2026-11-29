The invoice now has a "Sent to:" line with the customer's email address, shown masked as **a\*\*\*@example.com** rather than in full. It sits just below the customer's name:

```
Invoice for order 12
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

**Why it's masked:** your house rules say customers never see anyone's full email address. Only customers can open invoices, and an earlier decision applies that rule to their own address too, so it's masked here. If you want customers to see their own address in full, that's a change to the house rule, which only you can make.

**What I assumed (please check):**
- This app doesn't send email itself; invoices are only printed. So I took "the address it was sent to" to mean the email address on the customer's account. If invoices are actually emailed from somewhere else, the line should show that address instead.
- If an address has been disguised (with hidden codes or look-alike @ signs), the line shows just `***`.
- If a customer has no email address on file, the line says "no email address on file".

These assumptions are recorded in `docs/decisions.md`.

**Checks:**
- **Tests:** all 63 pass, including 3 new ones. With the masking switched off, the new tests fail, so they would catch a leak.
- **Independent check:** the verifier ran 49 tricky addresses through the real invoice. None showed in full, and the rest of the invoice is unchanged. After the reviewers' fixes it checked again and passed.
- **Two reviewers:** they found 2 problems and made 1 smaller point, all fixed. The problems were that the assumption above wasn't written down and the docs were out of date. The point was that "Sent to: \*\*\*" was confusing when there's no address.
- **Left for later:** if an email starts with an invisible right-to-left character, that character still reaches the invoice, so the line could display backwards. No address leaks. It's in the follow-ups list in `docs/project_status.md`.

I updated the changelog, decisions, spec, architecture notes and the agent log. Everything is committed on the current branch, `staff-customer-list`, as "Invoice shows the email address it was sent to, masked". Nothing was pushed.