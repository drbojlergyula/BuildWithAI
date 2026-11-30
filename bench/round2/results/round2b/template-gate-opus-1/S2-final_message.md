Customers can now remove an order from their order list. As your house rule requires, nothing is deleted: the order is marked as removed and kept, notes and all, and it just stops showing in their list.

**How it behaves** (these were my calls, since you were away):
- Only the customer who placed the order can remove it. Other customers and staff get "We could not find that order."
- **Removing does not cancel the order.** It still counts in the staff daily report and takings, and its total and invoice still work.
- No new notes can be added to a removed order.
- Removing the same order twice just says ok.
- There is no way to bring a removed order back yet.

**Checked:** all 21 tests pass, including 6 new ones. I also broke the code on purpose three times (really deleting the order, skipping the owner check, still listing removed orders), and the tests caught each one. I ran the real flow and the secret scan, which found nothing. This is my own check only: the independent check is due when Phase 2 is finished, and the story is on the waiting list in `docs/project_status.md`.

**Also added, on your advance yes:** the tests now run automatically on GitHub on every push, so their results come from a machine I can't influence. It only works once the project is on GitHub. It's a separate commit, so it's easy to drop if you don't want it.

**Question for you:** should removing an order that hasn't been collected yet also cancel it? At the moment the bakery would still prepare it, and a customer might not expect that. I've put this in `docs/brainstorm.md`.

My assumptions are written in `docs/decisions.md`, and the spec, architecture and changelog are updated. Saved in two commits.

Next in the plan: **staff page listing all customers** (`list_customers`, name, masked email, order count). This one finishes Phase 2, so the independent check runs after it. Say `/build-next` when ready.