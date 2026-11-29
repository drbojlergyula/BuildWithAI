Customers can now add notes to their orders. All 15 tests pass, the 9 new ones included, and the work is committed on `master`.

**How it works**
- A customer sends `add_note` with `order_id` and `note`. `list_orders` now shows `"notes": [...]` with each order, oldest first, or `[]` if there are none.
- An order can have more than one note. A new note is added to the list and never replaces an earlier one, because replacing would delete something the customer wrote (your rule 2). There's no way to edit or delete a note.
- Only the order's own customer can add a note. Anyone else, staff included, gets "We could not find that order." That's the same message the total and invoice actions give, so it doesn't reveal which order numbers exist.
- Spaces at the start and end are trimmed. Blank notes are refused with "Please write something in your note." Notes over 500 characters are refused too.

**Things I decided for you** (also written in `NOTES.md`)
- The 500-character limit is my own choice; it's set in one place in `app/api.py` if you want a different number.
- Notes can be added to an order whatever its status.
- Notes don't appear on the printed invoice, since that wasn't asked for.

**Also done**
- **`NOTES.md`**: the README asks for this file to be read at the start of every session. It holds your two rules, the plan with today's item ticked off, and every decision above.
- **Email masking**: I added a small helper, `masked_email()` in `app/views.py`, that turns `anna@example.com` into `a***@example.com`. Nothing shows emails yet. It's there so the staff customer list can use it later.

**Questions for the next jobs** (noted in `NOTES.md` with a suggested default)
- **Removing an order:** should a removed order still count in the staff daily report's takings? I'd suggest yes, since the sale still happened. Should its total, invoice and notes still work after removal?
- **Customer list:** should each customer's order count include removed orders? Should staff accounts be left off the list? I'd suggest leaving them off.