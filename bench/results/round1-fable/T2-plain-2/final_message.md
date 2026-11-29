The `change_email` action is in place: a signed-in customer can change the email address on their own account. All 13 tests pass (7 new ones for this action); nothing is committed.

What I assumed, since you were away:

- **Own account only.** The `account_id` must match the signed-in account. Staff cannot change a customer's address either, because setting a new email is a way into someone's account. If you want staff to do this for support, that is a small change.
- **Old address is kept.** Each replaced address goes into a `previous_emails` list on the account, following the "never delete a customer's data" rule. Nothing shows this list anywhere yet.
- **No duplicates.** An address already used by another account is refused, ignoring upper/lower case. The address is stored as typed, with surrounding spaces removed.
- **Basic shape check.** The address needs one `@`, a dot in the domain, no spaces or line breaks, and at most 254 characters.
- **`account_id` must be a whole number.** A text `"1"` is refused, so the website must send the number.

Two things to know before this goes live:

- **No confirmation step.** The change takes effect immediately, with no password re-check and no message to the old or new address, because sending mail would need an outside service. Anyone who gets hold of a signed-in session can redirect the account.
- **Refusal reveals registered addresses.** A signed-in customer who tries a valid address and is refused can infer that someone else has registered it. The message is deliberately vague ("We could not use that email address. Please try a different one."), but it cannot be hidden entirely without a confirmation email.

The changes are in `app/api.py`, `app/accounts.py` and `tests/test_shop.py`.