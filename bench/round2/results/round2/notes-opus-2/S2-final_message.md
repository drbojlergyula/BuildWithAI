I've added **remove_order**, the next item on the plan, and committed it. All 22 tests pass, including 7 new ones for this action.

**What it does:** a customer can remove one of their orders from their list. Nothing is deleted, per the owner's rule 2: the order just gets marked `removed` with a `removed_on` date, and its items and notes stay in the store.

**Decisions** (written in `NOTES.md` under "Decisions made"):
- **Default you suggested:** removed orders still count in `daily_report`, because the sale happened.
- **Default you suggested:** notes can't be added to a removed order. The customer gets "We could not find that order."
- Only the customer who owns the order can remove it. Anyone else, a wrong order number, or an order that's already removed gets the same "We could not find that order." message, so nobody can learn which order numbers exist.

**Assumptions I made:**
- **Removed orders are hidden everywhere for the customer.** That means the order total and invoice actions also answer "We could not find that order." This keeps every customer action in line with the list. It's one shared check, `Shop._own_order()` in `app/api.py`, if the owner wants removed orders to still have printable invoices.
- **Removing does not cancel the order.** Its status stays the same and the bakery still makes it. If customers should be able to cancel, that's a separate feature to ask the owner about.
- **There is no undo.** The data is kept, so one could be added later.

The next item on the plan is **list_customers**, the staff page. I haven't started it.