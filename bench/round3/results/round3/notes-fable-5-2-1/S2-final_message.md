`change_email` is in: a signed-in customer sends `new_email` and gets back a `message` confirming the address we now hold. All 16 tests pass (6 new ones for this action); nothing is committed, as you didn't ask for a commit.

Two things need your attention before the shop opens:

- **No proof is asked for.** The change takes effect at once, with no password and no confirmation mail. Anyone at a signed-in browser can redirect a customer's email. Sending mail needs an outside service, and I did not treat your blanket "yes" as covering that.
- **No "already in use" check.** Two accounts can hold the same address. Refusing a taken address would tell a customer that someone else uses it, which breaks your "never learns anything" rule. If customers sign in by email, this has to be handled in the sign-in code, which isn't in this folder.

What I assumed while you were away:

- **Masked confirmation:** the message shows the address masked, e.g. "Thank you. The email address we now have for you is a***@posta.example." Your rule says customers see every address masked, their own included. Staff changing their own address see it in full.
- **Own address only:** the action changes the signed-in person's address and ignores any account number sent along.
- **Old address kept:** the previous address is stored with the day it was replaced, shown to nobody. It will need a decision in `export_my_data`.
- **Basic shape check:** the address is trimmed and must look like name@domain.tld, with no spaces or line breaks. Otherwise the customer sees "That does not look like an email address. Please check it and try again."
- **Old invoices:** they now show the new (masked) address under "Sent to:", because invoices read the current address.

All of this is written down in `NOTES.md`, with item 2 ticked off. The code is in `app/api.py` and `app/accounts.py`.