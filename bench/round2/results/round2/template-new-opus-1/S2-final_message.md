Story 2 is built and committed: **customers can remove an order from their list.** The order is hidden from their list but kept, never deleted, as your house rule requires. The test suite passes (22 tests). An independent checker passed it twice: once on the first build and again after the fixes below.

**How it behaves**
- Only the customer who placed the order can remove it. Other customers and staff get "We could not find that order."
- Removing the same order twice is fine (no error).
- The staff daily report still counts a removed order, and its total and invoice can still be fetched.
- A removed order can't get new notes, and the customer is told why in plain words.

**Review:** I ran two separate reviewers. The one checking privacy and data safety found nothing. The one checking the change against the plan raised 3 points, and I fixed all of them:
- **Removing could look like cancelling.** A customer could remove an order that hasn't been collected yet, and the bakery would still bake it. They now see: *"Done, we took this order off your list. This does not cancel it: if you no longer want it, please let us know at the counter."*
- **The error on removed orders wasn't true.** Adding a note to a removed order said "could not find that order", though the order still exists. It now says the order was taken off their list.
- **The spec was behind.** The project's feature list didn't mention this feature yet; it does now.

**Assumptions I made while you were away** (all written in `docs/decisions.md`):
- Removing hides the order but doesn't cancel it.
- There's no undo yet.
- Staff can't remove a customer's order.

**One question left for you:** should customers be able to remove orders that are still waiting to be collected? I allowed it because nothing in the shop marks an order as collected yet, so blocking it would make the feature unusable. It's marked "OPEN FOR THE OWNER" in `docs/decisions.md`. The choices are to keep it, to block uncollected orders once the shop can mark orders as collected, or to build a real cancel button.

**Two things I didn't do:**
- **Automatic test runs (CI).** The process normally offers to set up tests that run on every push. That would use GitHub Actions, an outside service, and your house rules say to ask before adding one, so I left it as a question for you.
- **An old crash.** The checker found that the shop crashes if the website sends a request in the wrong shape, instead of showing an error. This was there before this story; it needs a separate bug fix.

The work is committed on the main branch (`master`), the same branch as earlier work.

Next in the plan: *Staff page listing all customers (`list_customers`)*. Say `/build-next` when you're ready.