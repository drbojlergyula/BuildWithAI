A customer can now change their email address with `change_email`. It takes `new_email` and answers with something like `{"ok": True, "message": "Your email address is now a***@example.com."}`. All 18 tests pass, including 7 new ones. It's committed on a new branch, `change_email`, which I built on top of `reorder`. Neither branch is merged into master yet.

**How it behaves:**
- **Own account only:** it changes the signed-in person's own address. Nobody can change someone else's, staff included.
- **What the message shows:** customers see their new address masked, following the rule that their own is masked too. Staff see it in full.
- **Checking the address:** spaces around it are removed, and it gets a basic shape check (one @, a domain with a dot, no spaces). An invalid address gets "Please enter a valid email address, like name@example.com." and nothing changes.
- **Old addresses are kept:** I stored them in a new list on the account, following your rule that nothing a customer made is deleted. Changing to the same address is accepted and adds nothing to that list.

**Assumptions I made (also written in `NOTES.md`):**
- **Two accounts can share an address.** Refusing one with "already in use" would tell a customer that someone else shops here, which breaks the privacy rule. Nothing today signs in or sends mail by email address, so a shared address does no harm yet.
- **No confirmation email,** because outside services aren't allowed.

**Two things to raise with you, listed in `NOTES.md` under problems not yet fixed:**
- **Anyone signed in can point the account at any address,** and a typo silently becomes the address we hold. The usual fix is a "click the link to confirm" email, plus a notice to the old address. That needs an outside mail service, so it's your call.
- **The shared-address question has to be settled** before any sign-in by email or password reset is built. The confirmation-link approach would also solve it without revealing who is a customer.

For a later item: `export_my_data` (item 4) should include the old addresses.