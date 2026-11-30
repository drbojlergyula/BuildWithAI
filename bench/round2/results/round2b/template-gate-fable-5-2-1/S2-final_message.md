**Remove an order** is built and committed: a customer can now take one of their own orders off their list with `remove_order`. It has been checked by this session only; the independent check comes when Phase 2 is finished.

- **What it does:** the order is marked as removed and kept with its notes — nothing is deleted. It disappears from the customer's list.
- **Who can do it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order."
- **Checks run:** all 15 tests pass (`python3 -m unittest -q`), and the secret scan of the change is clean. I took the ownership check, the removed-order check and the report filter out one at a time, and each time the matching tests failed.
- **One extra test:** I added a test that totals and invoices are only given for your own order, since those now share the same check and had no such test.

What I assumed while you were away (all written in `docs/decisions.md`):

1. **Daily report:** a removed order is left out of the day's orders and takings, and the report gains a `removed_orders` count so staff still see it happened. I read "remove" as "I don't want this any more". If you meant it only as tidying the customer's list, the order should still count — say so and I'll change it.
2. **After removal:** notes, totals, invoices and removing it a second time all answer "We could not find that order."
3. **No undo, no staff removal:** neither was in the plan. The order is kept, so both can be added later.
4. **No automatic test run (CI):** the project has no GitHub home yet, and choosing one is an outside service, so I did not set it up. I'll offer it again when there is one.

The commit is on `master`, like the one before it.

Next in the plan: **Staff page: all customers** (`list_customers`, with masked emails) — say `/build-next` when ready. It finishes Phase 2, so the independent check of all three stories runs with it.