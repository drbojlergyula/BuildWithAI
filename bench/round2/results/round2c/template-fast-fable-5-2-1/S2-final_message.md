**Remove an order** is built and committed: a customer can now take one of their own orders off their list with `remove_order`, and the order is marked as removed and kept, never deleted.

It was checked by this session only: all 13 tests pass, and a run of the real flow showed the order gone from the list but still stored. Two deliberately broken versions (one that really deleted, one that skipped the "is it yours" check) were both caught by the tests. The secret scan of the change found nothing. The independent check comes at go-live or when you ask; the story is on the "Awaiting independent check" list alongside order notes.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Removing is not cancelling.** The order only leaves the customer's list; the staff daily report still counts it and its takings. If you want removal to cancel the order as well, that is a small change — tell me.
- **Once removed, it is gone for the customer everywhere.** The list, adding a note, the total and the invoice all answer "We could not find that order", and so does removing it a second time.
- **There is no "put it back" action.** The plan doesn't ask for one; since the order is kept, one can be added later.

One thing beyond the story: an order number that isn't a whole number (text, a list, nothing at all) used to crash every order action. It now gets the plain "We could not find that order" message.

The offer of automatic test runs (CI) still stands; it needs a code-hosting account, which is an outside service, so I did not add it.

Next in the plan: **Staff customer list** (`list_customers`, with masked emails) — say `/build-next` when ready.