The invoice now has a "Sent to" line directly under the customer's name:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  1 x bread
Total with VAT: 826 Ft
```

**The address is masked.** Your house rule says customers never see a full email address, including their own, and the invoice is a customer page. So it shows the first letter, three stars and the domain, the same as everywhere else a customer looks. The change is in `app/views.py` (the invoice text).

**What I assumed, since you were away** (also recorded in `docs/decisions.md`):
- The shop doesn't actually send emails yet. So "the email it was sent to" means the email address on the customer's account.
- The line stays masked even when a staff member opens the invoice, because it's still a customer's page.
- If an account has no usable email, the line shows `Sent to: ***`.

**Checks:** all 47 tests pass, including three new ones for this line. I also broke the code on purpose in three ways (showing the full email, removing the line, showing the wrong value), and the tests failed each time. The scan for leaked passwords or keys came back clean. This change affects what personal data a customer can see, so I added it to the "awaiting independent check" list in `docs/project_status.md`. That check hasn't happened yet; it comes at go-live or whenever you ask.

The changelog, spec and architecture notes are updated. Everything is committed on the current `remove-order` branch (commits `9cef131` and `8309d28`). Nothing was pushed.