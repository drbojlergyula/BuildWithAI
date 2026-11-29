Staff can now look up who placed an order: `order_owner` takes `order_id` and returns the customer's name and full email address. The 27 tests pass (`python3 -m unittest -q`, run by me, not yet by GitHub), an independent check found no failures, and the work is saved as commit `2ea7095` on `master`.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Staff only.** Anyone who is not staff gets "This page is for staff only.", even for their own order. They get the same answer whether or not the order exists, so it gives no hint about which order numbers are real.
- **Full email for staff.** Your house rule allows this on staff-only pages; customers still cannot see a full address through any action.
- **Removed orders still answer.** The order is kept and counted, so staff can still see whose it was.
- **Name and email only.** Nothing else about the customer or the order is shown.
- **Wrong order number.** Staff get "We could not find that order."

The independent check raised one thing I left alone: staff status is taken from the sign-in session alone, not re-checked against the account. That is how the daily report and customer list already work, but this action hands out full emails, so it is worth a look before launch.

I also updated the spec, architecture, changelog and status docs.