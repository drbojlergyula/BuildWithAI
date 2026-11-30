Customers can now change their email address: `change_email` takes `new_email` and answers, for example, "Thanks! We now have p***@posta.example as your email address." It is committed on `master` as "Customers can change their email address (change_email)".

All 22 tests pass (10 new), and the new tests fail when I deliberately break the masking and the address check. This is my own check only; the story is on the "Awaiting independent check" list for go-live or whenever you ask.

Two things for you to decide before go-live — both are written up in `docs/project_status.md`:

- **No confirmation email.** The new address is taken on trust, so a mistyped address simply becomes the address on file. Sending a "confirm this is yours" message needs an outside mail service, which your house rules say to ask about first.
- **Two accounts can hold the same address.** Refusing would tell a customer that someone else is registered with it, which your house rules forbid. This is harmless while nobody signs in by email address, and should be settled together with the confirmation email.

What I assumed while you were away (each is a line in `docs/decisions.md`):

- **Masking:** customers see the new address masked, their own included. Staff changing their own address see it in full.
- **Whose address:** only the signed-in person's own address changes; any account number sent along is ignored.
- **Old address:** it is kept on the account rather than overwritten, under your "nothing a customer made is ever deleted" rule. Nothing shows it to anyone yet.
- **What counts as an address:** "something@something.tld" with no spaces, at most 254 characters. Spaces around it are trimmed and capitals are kept as typed. Anything else gets "That does not look like an email address. Please check it and try again."
- **Same address again:** changing to the address already on file succeeds with the same message.

The offer of automatic test runs (CI) from last time still stands; it needs an online home for the repository, which is your call.

Next in the plan: a staff page showing one customer's orders (`customer_orders`) — say `/build-next` when ready.