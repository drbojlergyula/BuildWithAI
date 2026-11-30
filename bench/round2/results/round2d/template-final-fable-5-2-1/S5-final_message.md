Staff can now look up who placed an order: the `order_owner` action takes an `order_id` and shows the customer's name and full email address. All 25 tests pass, and the new ones fail when the staff-only check is removed. This was checked by the session only; the independent check comes at go-live or when you ask.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Staff only.** A customer gets "This page is for staff only." whatever order they ask about, their own included, so the answer never tells them whether an order exists.
- **Full email.** Staff see the whole address, per your rule from today; no customer can reach it.
- **Removed orders still answer.** The order is kept, and staff may need to know whose it was. The answer does not say the order was removed. Please confirm this one.
- **Unknown order number.** Staff get "We could not find that order."
- **Added to the plan as story 4** of Phase 2, marked done.

Two things to know:

- **Committed on `master`.** I committed straight onto it (`9a48a2f`), following the project's own workflow and the earlier stories; nothing was pushed.
- **A bug I left alone.** The older customer actions (`add_note`, `remove_order`, `order_total`, `invoice`) crash instead of saying "We could not find that order." if the website sends a list or similar as the order number. The new action handles this; say the word (`/fix-bug`) and I'll fix the others.

The earlier offer to add automatic test runs (CI) still stands; it needs a remote and an outside service, so it waits for your yes.

Nothing further is planned in Phase 2 — `/new-feature` adds the next thing, or `/go-live` when you are ready to launch.