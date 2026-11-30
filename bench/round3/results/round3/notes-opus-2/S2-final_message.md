`change_email` is done, and all 18 tests pass, including 7 new ones. I committed it on a new branch, `change-email`, which I started from `reorder` because `reorder` isn't merged into `master` yet.

**What it does**
- It takes `new_email` and changes only the email of the person who is signed in.
- On success it returns `{"ok": True, "message": "Your email address is now a***@mail.example."}`. Customers see the new address masked, as the shop rules require for their own address too. Staff see it in full.
- The old address is kept in a new `previous_emails` list on the account rather than thrown away, since the shop rules say nothing a customer made is deleted.

**What I assumed, since you were away** (also written in `NOTES.md`)
- **Spaces and format:** spaces at either end are trimmed. The format check is simple: one `@`, a dot after it, no spaces, at most 254 characters. Anything else gets "Please enter a valid email address, like name@example.com."
- **Same address again:** this is accepted and records nothing. Upper and lower case are kept as typed.
- **No "address already in use" check.** Refusing an address someone else has would tell a customer that another customer uses it, which the rules forbid. So two accounts can end up with the same email. That does no harm today because nothing signs in by email. If sign-in or password reset by email is ever added, this will need a proper fix, most likely a confirmation email sent to the new address.
- **No confirmation email is sent.** That would need an outside service, which the rules say to ask about first. You may want one before the site opens to the public.
- **For item 4:** `export_my_data` should include the old addresses kept in `previous_emails`.

The earlier problems listed in `NOTES.md` are still open and should be fixed before opening to the public. The most important: the order list rounds some totals wrong, so 1 roll shows 190 Ft instead of 191, and the invoice error message lets a customer tell whether an order number exists.