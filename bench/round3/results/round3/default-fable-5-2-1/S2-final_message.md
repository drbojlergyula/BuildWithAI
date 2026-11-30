A customer can now change their email address with `change_email`. It is built, run and committed on `master`, and all 19 tests pass.

Sending `new_email` returns, for example: `"Thanks! We now have a***@mail.example as your email address."`

This was checked by me only; the independent check comes at go-live or when you ask, and it is on the awaiting-check list. No secrets turned up in the change.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Own account only.** It always changes the signed-in person's account. Staff can change their own address but not a customer's.
- **Masked for customers, full for staff.** The confirmation follows the house rule on masking. Whether someone is staff is read from the account itself.
- **What counts as an address.** It must look like `name@domain.tld`, with no spaces inside and at most 254 characters; spaces around it are trimmed. Anything else gets "That does not look like an email address. Please check it and try again."
- **The old address is kept.** It stays on the account, shown to nobody yet, because the house rules say nothing a customer made is ever deleted.
- **An address someone else already uses is accepted.** Saying "that address is taken" would tell a customer that someone else is a customer here, which the house rules forbid. Nothing in the shop relies on addresses being unique today.
- **No confirmation email.** The change takes effect at once, because sending email would need an outside service.

One thing waiting for your word, added to `docs/project_status.md`: nothing proves the new address really belongs to the customer. The masking also hides a typo in the part before the @, so they cannot spot it in the confirmation. This is worth deciding before sign-in or any emailing depends on the address.

Next in the plan: a staff page showing one customer's orders (`customer_orders`) — say `/build-next` when ready.