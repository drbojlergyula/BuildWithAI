The invoice now has a line under the customer's name showing the email address, but masked: `Sent to: a***@example.com`.

```
Invoice for order 1
Customer: Kovacs Anna
Sent to: a***@example.com
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed while you were away (all written into `docs/decisions.md`):

- **Masked, not the full address.** Your house rule says a customer never sees a full email address, their own included, and the invoice is a customer document. I did not read your "yes to anything" as overriding a "never, at all" rule. If you want the full address there, the house rule has to change first.
- **"Sent to" means the address on the customer's account.** The shop doesn't email invoices yet and keeps no record of sending, so that is the only address there is. I built no email sending, since that needs an outside service. Until invoices are really emailed, the line says "Sent to" on an invoice that was only opened or printed; say so if it should read "Email:" instead.
- **Anything that isn't one plain address shows as `Sent to: ***`.** That covers odd text, two addresses in the field, or extra words.

The independent check failed the first version: if the stored address had extra text after it (a second address, a remark), that text showed on the line. I fixed it, and the re-check passed with warnings; all 31 tests pass. There is still no automatic test run outside these sessions, and nothing can be checked in a browser until there is a website.

The warnings and two older problems are listed for you in `docs/project_status.md`:

- **On the new line (small):** an address whose part after the `@` is itself written like another address (`x@eva.kiss-gmail.com`) is shown as a domain, because it can't be told from a real one.
- **In older code, worth a `/fix-bug`:** a line break stored in a customer's name adds a line to their invoice, and an invisible kind of @ sign in a name is not masked.

Everything is committed in three commits on the `staff-full-emails` branch.