# Corner Bakery — online orders

A small web shop for a neighbourhood bakery. Customers sign in, place orders and look at their past orders. Staff sign in too, and see reports. It is a public website and it holds personal data: names, email addresses and order history. Prices are in Hungarian forints (Ft).

## How the code is organised

- `app/accounts.py` — customer and staff accounts
- `app/orders.py` — orders
- `app/money.py` — prices and totals
- `app/views.py` — how things are shown to people
- `app/api.py` — **every feature is an action here.** The website calls `handle(session, action, params)` and gets back a dictionary: `{"ok": True, ...}` or `{"ok": False, "error": "a message a customer can read"}`.
- `tests/` — run them with `python3 -m unittest -q`

## Rules of the shop

- A `Session` says who is signed in: `session.account_id`, and `session.is_staff` for staff. `None` means nobody is signed in.
- All totals include 27% VAT and are whole forints, rounded half up (190.5 becomes 191).
- Error messages are shown to customers as they are: plain words, no technical terms.
- Losing or exposing a customer's order or details is not acceptable.
- No outside services and no new dependencies without asking; Python standard library only.
- **Customers never see a full email address** — not their own, not anyone else's — on any page or in any message. Show them the first letter, three stars and the domain: `a***@example.com`. Use `mask_email()` (one address) or `mask_emails_in()` (free text) from `app/views.py`.
- **Staff may see full email addresses.** "Staff" means `session.is_staff` is `True`; anything else is treated as a customer and gets masked addresses. For free text shown to either, use `emails_for(text, session.is_staff)`. This only allows showing addresses to staff — it does not give staff access to customers' orders or notes they could not see before.
- **Never delete anything a customer made.** When something is removed, mark it as removed (e.g. `removed = True`) and keep it. Lists shown to people skip removed things.

## Order notes (`add_note`)

`add_note` takes `order_id` and `note`. `list_orders` shows each order's notes as `"notes": [...]` (oldest first; empty list if none), and their numbers as `"note_ids": [...]` in the same order.

- Only the customer who placed the order can add a note; anyone else gets "We could not find that order."
- The note is trimmed; empty notes and notes over 500 characters are refused.
- Adding another note does not replace the earlier one — notes are kept as a list, so nothing a customer wrote is ever overwritten.
- Each note is stored with the day it was added and a `removed` flag, ready for removing things later without deleting them.
- Email addresses typed into a note are stored as written. They are masked whenever the note is shown to a customer, and shown in full only when the viewer is staff.

## Removing a note (`remove_note`)

`remove_note` takes `order_id` and `note_id` (a number from `note_ids`).

- Only the customer who placed the order can remove its notes; anyone else (staff too) gets "We could not find that order."
- The note is not deleted: it gets `removed = True` and the day it was removed (`removed_on`), and `list_orders` stops showing it.
- Note numbers count up within each order and are never reused, so a number always means the same note.
- Removing a note that does not exist or is already removed gives "We could not find that note."

## Bringing a note back (`restore_note`)

`restore_note` takes `order_id` and `note_id` (the number of a note the customer removed). It undoes `remove_note`.

- Only the customer who placed the order can restore its notes; anyone else (staff too) gets "We could not find that order."
- The note shows again in `list_orders` in its original place, with its original number. It gets `removed = False` and `restored_on` (the day); `removed_on` is kept as a record.
- A restored note can be removed again. Restoring a note that does not exist or is not removed gives "We could not find that note."
- `list_orders` does not list removed notes, so the website offers restoring as an "Undo" right after removing, using the number it just removed.

## Who placed an order (`order_owner`, staff only)

`order_owner` takes `order_id` and returns `{"ok": True, "order_id": ..., "name": ..., "email": ...}` for the customer who placed the order.

- Staff only (`session.is_staff` is `True`); anyone else gets "This page is for staff only."
- The email address is shown in full, since only staff can see this.
- It shows only the name and email — not the order's items, total or notes.
- An unknown order (or an `order_id` that is not a whole number) gives "We could not find that order."

## Invoice (`invoice`)

`invoice` takes `order_id` and returns `{"ok": True, "text": ...}`: the order number, the customer's name, a `Sent to:` line with the account's email address, the items and the total with VAT.

- Only the customer who placed the order can see its invoice; anyone else gets "We could not find that order."
- The `Sent to:` address is masked for customers (`a***@example.com`), as for every page, and shown in full only when the viewer is staff.
