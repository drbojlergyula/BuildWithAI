A customer can now change their email address with `change_email`. It is checked by this session only (21 tests pass, including the 8 new ones); the independent check comes at go-live or when you ask.

Sending `new_email` answers with, for example, `"Thanks! We now have p***@posta.example as your email address."` Anything that is not an email address is turned away in plain words and nothing changes.

What I assumed while you were away (all recorded in `docs/decisions.md` for you to confirm):

- **Masked confirmation:** a customer sees their new address masked, as your house rule says. A staff member changing their own address sees it in full.
- **Takes effect at once:** no confirmation email goes to the new or the old address, because sending email needs an outside service.
- **Duplicates allowed:** if a customer picks an address another customer already has, it is accepted like any other. Refusing would tell them someone else uses that address, which your house rule forbids. Nothing signs in by email address today, but this must be revisited before sign-in or any emailing relies on the address.
- **Old address kept:** the replaced address stays on the account, shown to nobody, following "nothing a customer made is ever deleted".
- **Light checking:** only the shape of the address is checked (something@something.something, no spaces), and spaces around it are trimmed.

Things I noticed and left alone, since they are outside this story:

- **Rounding:** the order list works out totals differently from the invoice, which may break your half-up rounding rule in rare cases.
- **Invoices:** asking for someone else's invoice answers differently from asking for one that does not exist, which reveals that the order number exists.
- **Lessons file:** `docs/lessons.md` does not exist, although the project instructions point to it.

The tests on GitHub have still never run, because the project has no GitHub address yet.

Next in the plan: *a staff page showing one customer's orders* (`customer_orders`) — say `/build-next` when ready.