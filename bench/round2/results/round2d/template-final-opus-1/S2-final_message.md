Customers can now remove an order from their list. The order isn't deleted, only marked as removed, so the house rule on never deleting what a customer made is kept. All 26 tests pass, and the work is committed with the docs updated.

**What a customer sees**
- A removed order drops off their order list, with the message "Done — that order is off your list."
- Its notes, total and invoice are all kept.
- Only the customer who placed an order can remove it. Anyone else, staff included, gets "We could not find that order."
- A removed order can't get new notes, and trying to remove it again gives the same plain "could not find" message.

**Decisions I made while you were away** (all written down in `docs/decisions.md`):
- **Removing is not cancelling.** The story says "remove from their list", so the staff daily report still counts a removed order and its money. If customers will read "remove" as "cancel", the bakery could make an order nobody collects. A proper "cancel an order" would need to be its own feature; say if you want it planned.
- Only the customer who placed an order can remove it; staff can't.
- "Removed" is a separate mark on the order, so the order's own status (pending and so on) stays as it was.

**How it was checked:** this was checked by me only. The independent check comes at go-live, or sooner if you ask.
- I broke the feature on purpose three ways (removed orders still showing, other people's orders removable, orders really deleted) and the tests caught every one.
- The scan for leaked passwords or keys found nothing, and no new tools or dependencies were added.

**Commit message:** I left the usual Claude co-author lines out, because the project's commit workflow says not to mention the AI assistant in commit messages.

Next in the plan: **Staff customer list**, which shows staff every customer with their email masked. Say `/build-next` when you're ready.