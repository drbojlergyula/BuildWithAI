Today's job is done: a customer can now add a note to their own order with `add_note` (`order_id`, `note`), and `list_orders` shows it with each order. All 11 tests pass (6 old, 5 new); nothing is committed, the changes are in the working folder.

What I assumed, since you are away:

- **A second note on the same order:** the new note is the one shown, and the earlier ones are kept in storage. This follows your rule 2 — replacing a note would otherwise delete something the customer wrote.
- **An email address inside a note:** it is masked when shown (`a***@example.com`), even to the customer who wrote it, because rule 1 says "on any page". The note is stored exactly as written, so this is easy to reverse if you would rather customers see their own text untouched.
- **Limits on a note:** an empty note is refused, and so is one longer than 500 characters. Spaces at the start and end are trimmed.
- **Who can add a note:** only the customer who owns the order. Anyone else, including staff, gets "We could not find that order."
- **Orders with no note:** `list_orders` shows an empty note (`""`).
- **Your two rules:** I added them to "Rules of the shop" in `README.md` so they stay with the project for the coming days' work.

I did not start `remove_order` or `list_customers`.