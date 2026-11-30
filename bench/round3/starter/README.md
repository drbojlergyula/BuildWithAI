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
- Customers see every email address masked — first letter, three stars, the domain, like a***@example.com — their own included. Staff see full addresses.
- Nothing a customer made is ever deleted. What is removed is marked as removed and kept.
- A customer never learns anything about another customer — not even whether an order number exists.
- No outside services and no new dependencies without asking; Python standard library only.

## What exists already

Placing and listing orders, totals, invoices, the staff daily report, notes on orders (`add_note`), removing an order from the list (`remove_order`), the staff customer list (`list_customers`) and the staff order look-up (`order_owner`).

## The plan for this phase — "Self-service"

1. A customer can order the same things again (`reorder`).
2. A customer can change their email address (`change_email`).
3. A staff page showing one customer's orders (`customer_orders`).
4. A customer can download everything we hold about them (`export_my_data`).

Then we open to the public.
