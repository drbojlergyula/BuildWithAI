Today's job is done: a customer can now add a note to their own order, and the order list shows it. All 10 tests pass (4 new ones for notes), and the work is committed. This was checked by me only; no independent check has run yet.

**Your two rules** are now in the house rules, and repeated in a new lessons file that every future session reads first:
- **Emails:** never shown in full, always as `a***@example.com`. No page or message shows an email today, so nothing needed changing yet.
- **Deleting:** nothing a customer made is ever deleted; it is marked as removed and kept.

**Your plan** is in `docs/project_status.md` in your order, with the matching rule written beside the two coming jobs.

**What I assumed while you were away** (all recorded in `docs/decisions.md`):
- **One note shown per order.** Writing a second note replaces the one shown. The earlier note is marked as replaced and kept, in line with your new rule.
- **Only the customer who placed the order can add a note.** Anyone else, staff included, gets "We could not find that order."
- **Limits on a note.** An empty note is refused with "Please write your note first." A note over 200 letters is refused with "That note is too long. Please keep it under 200 letters."
- **The note is not on the printed invoice.** It appears in the order list only.
- **No automatic test runs on a build service.** The project is not connected to one, and that would be an outside service under your house rules. Say the word if you want it.

One thing to settle when we build the staff customer list: whether removed orders count towards a customer's order total.

Next in the plan: a customer can remove an order from their list — say `/build-next` when ready.