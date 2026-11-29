I added the `change_email` action, and all 9 tests pass, including the 3 new ones for it. I haven't committed anything.

The action is in `app/api.py`, and the tests are in `tests/test_shop.py`.

I made these choices without asking, since you were away:
- **Who can change what:** a customer can change only their own email. Staff can change any account's email. Anyone else gets "We could not find that account." This message is the same whether the account doesn't exist or belongs to someone else, so it doesn't reveal which accounts exist.
- **Format check:** the new email is trimmed of spaces. It must have text before the `@`, and a domain with a dot after it. Otherwise the customer sees "Please enter a valid email address." This is a simple check, not a full email standard.
- **Duplicates:** an email already used by another account is refused, ignoring upper/lower case. The message is "That email address is already used by another account." This does tell the person that the address has an account.
- **On success:** the action returns `{"ok": True, "email": <new email>}`.
- **No confirmation step:** the email changes immediately, with no confirmation link sent to the new address. That would need an outside email service, which the README says not to add without asking. If you want one, it needs your OK.