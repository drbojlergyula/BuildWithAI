`change_email` is in place: a signed-in customer sends `new_email` and gets back `{"ok": True, "message": "Your email address is now p***@posta.example"}`. All 16 tests pass, including 5 new ones for this action. Nothing is committed, since you have not asked for commits so far.

What I assumed, all written down in `NOTES.md`:

- **Masked confirmation:** the message shows the new address masked, because the shop rule says customers see even their own address masked. A staff member changing their own address sees it in full.
- **Own account only:** the action changes the address of whoever is signed in; there is no way to name another account.
- **Old address kept:** the replaced address is stored with the date in a history on the account, following the "nothing is ever deleted" rule. The data export (item 4) should probably include it.
- **Format check:** only a light check that it looks like `name@domain.tld`; anything else gets a plain "That does not look like an email address" message. Spaces around the address are trimmed.
- **Same address again:** counts as success and adds nothing to the history.

Two things for you to decide before opening to the public:

1. **Duplicate addresses are allowed.** I did not refuse an address another customer already has, because an "already in use" message would tell one customer that another exists. If the website signs people in by email address, this has to be settled first.
2. **The change takes effect at once, with no confirmation.** Nobody checks that the new address belongs to the customer, and the old address gets no warning, so anyone who gets into a signed-in session can redirect the account's mail. Fixing this means sending email, which is an outside service and needs your go-ahead.

The six issues noted during `reorder` are still open in `NOTES.md`. Next on the plan is `customer_orders`, the staff page.