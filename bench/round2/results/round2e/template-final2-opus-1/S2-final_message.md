I built the next story: customers can now remove one of their own orders from their order list. It's committed as `cf63840`. The order isn't deleted, only marked as removed, so nothing a customer made is ever lost (your house rule).

**How it works:**
- A customer can remove only their own orders. If they try someone else's, or an order that doesn't exist, they see "We could not find that order."
- A removed order no longer appears in the customer's order list.
- The order is kept with its items and notes.

**Assumptions I made while you were away** (also recorded in `docs/decisions.md`):
- **Not a cancellation:** removing hides the order from the customer's list but doesn't cancel it. It keeps its total and invoice, and it still counts in the staff daily report.
- **Staff can't remove** a customer's order.
- **Removing twice** is fine; nothing changes the second time.
- **No new notes:** a removed order can't take a new note.

**How I checked it:** the full test suite passes (22 tests), including new tests for this. I also broke the code on purpose twice: once so anyone could remove any order, once so removing really deleted it. The tests failed both times, so they do catch those mistakes. A scan of the changes found no passwords or keys. All of this is my own checking; the independent check comes before launch or whenever you ask for it.

I also updated the changelog, the plan, the spec and the architecture notes.

Next in the plan: *a staff page listing all customers* (`list_customers`) — say `/build-next` when ready. One choice is open there: whether removed orders count in each customer's order total.