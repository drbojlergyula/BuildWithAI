Customers can now remove an order from their list. It's built, tested and saved on a new branch, `remove-order`, which starts from the notes work.

**What it does**
- A customer can remove one of their own orders. Nothing is deleted: the order is only marked as removed and kept, with its notes, as your house rule says.
- The order disappears from their list. If they try to add a note, see the total or print the invoice, the shop answers in plain words that they removed order number N, that it is **not cancelled**, and that they can call the shop with that number to cancel.
- Anyone else asking about that order, including staff, gets "We could not find that order." They can't tell it exists.

**Checks**
- All 33 tests pass. I broke the new code on purpose in several ways, and the tests caught every break.
- An independent checker ran the feature twice and passed it both times.
- Two reviewers looked for weak spots and raised 2 objections between them; I fixed both. The main one was that the first version told a customer "We could not find that order" about an order the shop would still bake and charge for at the till.
- The automatic test run on GitHub hasn't seen this work yet, because nothing has been pushed. Every check so far ran here, by me or the agents.

**What I assumed, for you to confirm** (all written in `docs/decisions.md`):
1. **Removed orders still count in the staff daily report.** Removing hides an order from the customer's list; it doesn't cancel it.
2. **Only the customer can remove their order. Staff can't, not even to help.**
3. **There's no undo.** Nothing is lost, so one can be added later.

Next in the plan: **Staff list of customers**. It has one open question for you: should removed orders count in each customer's "how many orders"? Say `/build-next` when you're ready.