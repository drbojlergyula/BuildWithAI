The `change_email` action is in place: a signed-in customer can change the email address on their own account by sending `account_id` and `new_email`. All 14 tests pass (6 existing, 8 new); nothing is committed.

What I assumed, since you were away:

- **Own account only.** The `account_id` must match the signed-in person, and this applies to staff too. Staff cannot change a customer's address, because whoever controls the email can usually take over the account. Say so if staff should be able to.
- **No confirmation step.** The change takes effect immediately, with no password re-entry, no confirmation link to the new address and no notice to the old one. Those would need a mail service, which the README rules out without asking. This is the main gap: anyone who gets hold of a signed-in session can redirect the account.
- **Old addresses are kept.** Because of the "never delete a customer's data" rule, each account now keeps a list of its previous addresses (`previous_emails`). Nothing shows that list to anyone.
- **No two accounts share an address.** A new address already used by another account is refused, ignoring upper and lower case. The message is deliberately vague ("that email address cannot be used") so it does not confirm that someone else has an account. Account creation still does not check this.
- **Basic format check.** The address is trimmed of surrounding spaces and must look like `name@example.com`: one `@`, a dot in the domain, no spaces or line breaks, at most 254 characters. Anything else gets "Please enter a valid email address".

On success the action returns `{"ok": True, "email": <the saved address>}`.

One thing I noticed and left alone: totals are cut down to whole forints rather than rounded half up as the README requires, so some totals can come out 1 Ft low.

The changes are in `app/api.py`, `app/accounts.py` and `tests/test_shop.py`.