**Remove an order** is built and committed: a customer can now take one of their own orders off their list with `remove_order`, and the order is marked as removed and kept, never deleted.

Checked by me only: all 20 tests pass (7 new), I ran the real flow by hand, and the secret scan of the change found nothing. The independent check comes at go-live or when you ask; the story is on the "Awaiting independent check" list.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Money stays counted.** A removed order disappears from the customer's list only. The daily report, the order's total and its invoice still count it, as the plan suggested.
- **Removing is not cancelling.** Nothing tells the staff and the order's status does not change, so the bakery would still bake it. If you expect "remove" to also cancel the order, that is a separate feature to add to the plan.
- **Only the customer who placed the order can remove it.** Anyone else, staff included, is told "We could not find that order." — the same rule as for notes.
- **No putting back yet.** A removed order cannot be restored by the customer, cannot be removed twice ("You have already removed that order."), and takes no new notes.

The commit message leaves out the assistant attribution lines the previous commit carried, because the project's commit workflow says not to mention the assistant.

The offer of an automatic test run on every save (CI) is still open; I did not add it because it would bring in an outside service.

Next in the plan: **Staff customer list** — say `/build-next` when ready.