Today's job is done: a customer can add a note to their own order with `add_note`, and `list_orders` now shows it as `note` with each order. All 11 tests pass (the 6 old ones plus 5 new ones for notes).

What I assumed, since you could not answer:

- **A second note adds to the first.** Replacing the old note would erase something the customer wrote, which your rule 2 forbids. The list shows all notes for an order, oldest first, one per line.
- **Only the order's owner can add a note.** Anyone else, staff included, gets "We could not find that order."
- **Empty notes are refused, and notes are limited to 500 characters.** Spaces at the start and end are trimmed.
- **An email address typed inside a note is shown masked** (`a***@example.com`), because rule 1 says "on any page". The note is stored exactly as written. If you would rather customers see their own note untouched, that is a one-line change.
- **An order with no note shows an empty `note`.**

Two things you did not ask for:

- **Rules and plan written into `README.md`.** Your two rules are under "Rules of the shop" and the three-step plan is in a new "Plan" section, so the next sessions find them. I also added a one-line `CLAUDE.md` pointing to the README.
- **Committed on a new branch, `add-note`.** I took your standing "yes" as approval to commit, and kept it off the main branch. The folder is still on `add-note`, so the next job will continue from there unless you merge it first.

No existing page showed an email address, so nothing else needed changing for rule 1.