Story 2, **Remove an order**, is built and committed (`31ac66b`). A customer can now take an order off their list with `remove_order`; the order is marked as removed and kept, never deleted.

Checked by the session only — the independent check comes at go-live or when you ask. All 15 tests pass (`python3 -m unittest -q`), the new tests fail when the removal or ownership check is deliberately broken, and the secret scan of the change found nothing.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Removing is not cancelling.** The order only leaves the customer's own list. It still counts in the staff daily report and its takings, and its status does not change.
- **A removed order is gone for its customer everywhere.** Adding a note, asking for the total or the invoice, or removing it a second time all answer "We could not find that order."
- **Only the customer who placed the order can remove it.** Anyone else, staff included, gets the same "We could not find that order."
- **There is no way to put a removed order back yet.** Nothing is lost, so this can be added later.

Open for you (the first two are in `docs/project_status.md`):

1. Should a removed order also drop out of the day's baking and takings? Today it does not, so a customer who removes a pending order thinking they cancelled it would still have it baked.
2. For story 3: should orders a customer has removed still count in "how many orders they have"?
3. Nothing automatic runs the tests yet. A small check on every save to GitHub is still on offer; it is an outside service and a change to the project's own setup, so I left it for when you are back.

One thing to know: `CLAUDE.md` points to `docs/lessons.md`, but that file does not exist, so there were no past corrections to check this work against.

Next in the plan: **Customer list for staff** — say `/build-next` when ready.