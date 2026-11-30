**Remove an order** is built and committed (`e76aded`): a customer can now take one of their own orders off their list.

- **Nothing is deleted.** The order is marked as removed and kept, with all its notes, as your house rule requires.
- **Only the owner of the order can remove it.** Another customer, staff, or someone signed out gets "We could not find that order."
- **Checked by the session only.** All 15 tests pass (5 new), and I ran the real flow. I also broke the ownership check and the keep-don't-delete rule on purpose to confirm the tests catch both. The independent check comes at go-live or when you ask.

What I assumed while you were away, all written in `docs/decisions.md`:

1. **Removing is not cancelling.** The order only leaves the customer's list; the staff daily report still counts it and its takings. Please confirm this one — if removing should also cancel the order, the report needs to change.
2. **Once removed, the customer cannot see it anywhere.** No total, no invoice, no new note. There is no "put it back" yet, though the order is kept, so that can be added later.
3. **An order in any state can be removed**, and only by the customer who placed it.

There is still no CI running the tests automatically — that offer stands for when you are back.

Next in the plan: **Staff customer list** — say `/build-next` when ready. It has one question to settle: whether removed orders count in each customer's order total.