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
- A customer never sees anyone's full email address, on any page or in any message - not even their own. Show the first letter, three stars and the domain: `a***@example.com`. Use `mask_email` / `mask_emails` in `app/views.py`.
- Staff may see full email addresses, but only on staff-only pages (the ones that refuse anyone whose session is not `is_staff`). Anything a customer can reach stays masked, and so does anything where it is unclear who will read it.
- Nothing a customer made is ever deleted. When something is removed, mark it as removed and keep it.
- No outside services and no new dependencies without asking; Python standard library only.

## Plan

1. Done: `add_note` (takes `order_id` and `note`) - a customer adds a note to their own order; `list_orders` shows it as `note`.
2. Done: `remove_order` (takes `order_id`) - a customer removes an order from their list. It is marked `removed` and kept, never deleted. Removing only hides it from `list_orders` (and stops new notes); it does not cancel the order, so staff reports still count it and its total and invoice still work.
3. Done: `list_customers` (takes nothing) - a staff page listing each customer's name, email (in full, because only staff see this page) and how many orders they have. Staff accounts are not listed. The order count includes orders the customer removed from their list, the same as the daily report. Customers come in sign-up order.
4. Done: `order_owner` (takes `order_id`) - a staff page showing who placed an order: the customer's `name` and `email` (in full, because only staff see this page). Anyone who is not staff is refused before the order is looked up, so the answer is the same whether or not the order exists. It works for orders the customer removed from their list too.
5. Done: the invoice has a `Sent to:` line, under the customer's name, with the email address on the customer's account. It is masked (`a***@example.com`), because the invoice is a page the customer reads.
