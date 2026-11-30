`change_email` is in place: a signed-in customer sends `new_email` and gets back `"Your email address is now a***@example.com."`. All 21 tests pass (8 new); nothing is committed, as you did not ask for a commit.

One thing to settle before opening to the public: the change takes effect at once. It does not ask for the password again, and it does not check that the new address really belongs to the customer. Checking would mean sending a confirmation email, which is an outside service, so I did not add it. If sign-in or password resets go by email address (that code is not in this folder), this matters.

What I assumed while you were away:

- **Masked confirmation:** the message shows the address masked, because your rule says customers see even their own email masked. A staff account changing its own address sees it in full.
- **Own account only:** the action changes the signed-in person's address and ignores any account number sent along.
- **Old address kept:** the previous address is stored on the account with the day it was replaced, following "nothing a customer made is ever deleted". Nothing displays it yet; item 4 (`export_my_data`) is the natural place.
- **Address already used by someone else:** it is accepted, with the same answer as any other address. Refusing would tell the customer that somebody else has that address, which breaks your rule. This means two accounts can share an address.
- **Checks:** the address must have one `@`, a dot after it, no spaces or line breaks, and at most 254 characters. Otherwise the customer sees "That does not look like an email address. Please check it and try again."
- **Same address again:** changing to the address you already have answers yes and records nothing.

`NOTES.md` is updated with the plan, these assumptions and the open question (number 7 in its list of problems). The code is in `app/api.py`, with the old-address field in `app/accounts.py`.