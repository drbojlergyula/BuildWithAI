**Remove an order** is built and committed (`b1af6fb`): a customer can remove one of their own orders from their list, and the order is marked as removed and kept, never deleted.

The check was the session's own, not an independent one: all 16 tests pass (`python3 -m unittest -q`), I ran the real flow by hand, and the new tests fail when I deliberately break the feature. The independent check comes at go-live or when you ask.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Removing is not cancelling.** The order only leaves the customer's list; it still counts in the staff daily report and takings. Please confirm this one — if a customer removing an order should also tell the bakery not to bake it, that is a different feature.
- **A removed order is gone for the customer everywhere.** No more notes, total or invoice for it, and removing it twice says "We could not find that order."
- **No undo for the customer.** The order stays in the shop's records, so a restore could be added later.

Other things you should know:

- **One small fix alongside:** asking for a total or invoice with a malformed order number used to break; it now gives the usual "We could not find that order."
- **Lessons file missing:** `docs/lessons.md` does not exist, though the project instructions say to read it first every session. I did not create it.
- **Automatic test run still not set up:** nothing runs the tests automatically yet. The offer stands, but it needs an online home for the project, which would be an outside service.

Next in the plan: **Staff customer list** (with masked emails) — say `/build-next` when ready.