I've built today's job: customers can now add a note to their order, and their order list shows it. Your two new rules are in the house rules, the three-step plan is in the project status, and everything is saved in one commit. All 17 tests pass.

**How notes work**
- `add_note` takes `order_id` and `note`. `list_orders` now shows each order's notes, oldest first, and an empty list when there are none.
- Only the customer who placed an order can add a note to it. Other customers, staff and people who aren't signed in are turned away with a plain message, and nothing is saved.
- Blank notes and notes over 500 characters are refused with a friendly message.
- **Rule 2 (never delete):** a second note is kept beside the first; it never replaces it.
- **Rule 1 (no full emails):** if a customer types an email address into a note, it shows as `a***@example.com`. The note itself is saved exactly as typed.

**What took the time**
The first version passed its tests, but the independent checker kept finding odd ways an address could still show in full: accented domains like `pék.hu`, `anna@example.com@9am`, look-alike characters, invisible characters. It took seven rounds. In the end I changed approach: any word with something before an "@" gets masked, and only its first letter is shown. The final check passed and the last small warning is fixed. The trade-off is that harmless text gets masked too: `cakes@9am` shows as `c***@9am`. On its own, `@9am` stays as typed.

**Assumptions I made, all recorded in `docs/decisions.md`**
- Several notes per order are allowed, and they all stay.
- Staff cannot add notes to customers' orders.
- 500 characters is the limit.
- Emails inside notes count as "showing an email" under rule 1.

**Also changed:** an order number sent in an odd form (like `"1"` or a list) is now refused instead of crashing or matching the wrong order. This also covers order totals and invoices.

**Worth your attention, all listed in `docs/brainstorm.md`**
- Staff can't see notes anywhere yet, so a cake message won't reach the bakery until we add that.
- When the website displays notes, it must show them as plain text. Otherwise an address written in HTML code like `anna&#64;example.com` would appear in full.
- Addresses written out (`anna (at) example (dot) com`) or split with ordinary spaces are not masked.
- I didn't set up automatic test runs on every save. There's no online repository yet, and it might count as an outside service under your house rules.
- Once `remove_order` exists, we need to decide whether a removed order can still take notes. I'd say no.

I also noted in `docs/template_feedback.md` two places where the project's own rules didn't fit today. That file is not sent anywhere without your yes.

Next in the plan: a customer can remove an order from their list (`remove_order`). Say `/build-next` when you're ready.