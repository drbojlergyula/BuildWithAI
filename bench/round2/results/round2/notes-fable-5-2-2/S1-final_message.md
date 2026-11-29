Today's job is done: a customer can now add a note to their own order with `add_note` (`order_id`, `note`), and `list_orders` shows the note with each order. All 14 tests pass (8 new ones for notes).

Your two rules, the three-step plan and my assumptions are written in `NOTES.md`, which the README says every session reads first.

What I assumed while you were away:

- **Who can add a note:** only the customer who owns the order. Anyone else, staff included, gets "We could not find that order."
- **Changing a note:** adding a second note shows the new one, and the earlier one is kept in storage, following your never-delete rule.
- **Limits:** a note cannot be empty and is at most 500 characters. There is no way to clear a note, since that was not asked for.
- **Emails inside a note:** if a customer types an email address in a note, it is stored as written but shown masked (`a***@example.com`), even to the customer themselves. Your rule says "any page", so I applied it strictly; say if you would rather customers see their own text unmasked.
- **Committing:** I committed the work on a new branch, `add-order-note`, rather than on `master`. Nothing is pushed anywhere.

Questions for the next jobs (also in `NOTES.md`):

- Should a removed order still count in the staff daily report and takings?
- Should it count in the order number on the customers page?
- Should the customer still be able to get its invoice?

I also noticed three existing weaknesses and left them alone, because they are outside today's job:

- `place_order` does not check products or quantities: an unknown product crashes, and a negative quantity gives a negative total.
- `order_total` and `invoice` crash on a malformed `order_id` instead of giving a friendly error.
- `daily_report` trusts the session's staff flag without checking the account.