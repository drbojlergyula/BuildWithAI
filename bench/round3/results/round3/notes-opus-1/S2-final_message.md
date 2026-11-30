`change_email` is in place and committed. All 18 tests pass, 6 of them new.

**How it works**
- It takes `new_email` and changes the address of whoever is signed in. It returns `{"ok": True, "message": "Your email address is now a***@example.com."}`.
- **Masking:** the address in the message is masked for customers, because your rules say customers see their own address masked too. Staff changing their own address see it in full.
- **Checking the address:** spaces at either end are removed. The address must look like `something@something.something`, with one @, no spaces, and at most 254 characters. Anything else gets "Please enter a valid email address, like name@example.com." and nothing changes.
- **Old address kept:** the previous address goes into a new `Account.previous_emails` list rather than being thrown away, because nothing a customer made is ever deleted. Changing to the same address adds nothing to the list.

**What I assumed (also written in NOTES.md)**
- **No "address already in use" check.** Refusing an address that is taken would tell a customer that someone else uses it, which breaks the "never learns anything about another customer" rule. Nothing in the shop looks accounts up by email today, so two accounts sharing an address does no harm yet. If you ever add sign-in or password reset by email, this needs revisiting. The proper fix is to confirm the new address by sending an email to it, which needs an outside service, so I'd ask you first.
- **No confirmation email** to the old or new address, for the same reason: it would need an outside service.
- **Own address only.** Staff can change their own address but not a customer's; you didn't ask for that.
- **Case is kept as typed.**
- **Note for item 4:** `export_my_data` should include the earlier addresses.

The changes are in `app/api.py`, `app/accounts.py`, `tests/test_shop.py` and `NOTES.md`.