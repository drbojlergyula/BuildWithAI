# Architecture

One Python package, no database yet.

- **Accounts** (`app/accounts.py`) — `Account`, `Session`, and an in-memory `AccountStore`.
- **Orders** (`app/orders.py`) — `Order` and an in-memory `OrderStore`; every order belongs to one customer (`customer_id`).
- **Money** (`app/money.py`) — net prices per product and the VAT rate.
- **Views** (`app/views.py`) — the order list row and the invoice text.
- **Actions** (`app/api.py`) — `Shop.handle(session, action, params)` finds `_do_<action>` and returns a dictionary. Nobody signed in → refused before any action runs.

Data flow: the website calls an action → the action checks who is asking → reads or changes the stores → returns a dictionary the website shows as it is.
