Today's job is done: a customer can now add a note to their own order with `add_note` (`order_id` and `note`), and `list_orders` shows it with the order. All 11 tests pass, including 5 new ones for notes.

Your two rules, the three-step plan and the assumptions below are written in `NOTES.md`, so the next session starts from them.

What I assumed while you were away:

- **A second note does not replace the first.** Replacing would throw away something the customer wrote, which your rule 2 forbids. All notes are kept and shown together, one per line.
- **An email address typed inside a note is shown masked** (`a***@example.com`), because rule 1 says "on any page". The note is stored exactly as written, so this is a one-line change if you would rather customers see their own note untouched.
- **Only the order's owner can add a note.** Anyone else, staff included, gets "We could not find that order."
- **A note needs some text and at most 500 characters.**
- **Notes show only in the order list**, not on the invoice or the staff report.
- **The work is committed on a new branch, `add-order-note`**, not merged into `master`. I took your blanket yes as covering the commit.

I also noticed two existing problems and left them alone, since they are outside today's job:

- `place_order` accepts unknown products and negative quantities, and an unknown product later breaks the order list with a technical error.
- `order_total` and `invoice` fail with a technical error if `order_id` is not a simple value.