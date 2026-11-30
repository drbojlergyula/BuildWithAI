`export_my_data` is built and all four Self-service items now exist; the full test suite passes (26 tests). Nothing is committed, as you did not ask for a commit.

I would not open to the public yet. These existing faults break your own rules, and I left them alone because they were outside what you asked for:

- **Invoices reveal order numbers:** `invoice` gives a different message for someone else's order than for an unknown one, so a customer can find out which order numbers exist.
- **Order list rounding:** the customer's order list does not reliably round half up and can differ by 1 Ft from the invoice.
- **Unchecked orders:** `place_order` accepts unknown products and zero or negative quantities, and lets the website set any order date.
- **Email change without proof:** `change_email` takes effect at once, with no password and no confirmation message.

The export returns `"text"` for the signed-in person only, ignoring any account number the website sends along. It contains their name, email address, and every order with its number, date, status, items and note.

Assumptions I made, all written down in `NOTES.md`:

- **Email is masked** (`a***@example.com`), because your rule says customers see every address masked, "their own included". For a download of their own data you may want the real address; that is a one-line change in `_do_export_my_data`, but it changes the rule, so it is your call.
- **Earlier email addresses are included**, masked, with the day each was replaced. Your list did not mention them, but we hold them since `change_email`.
- **Removed orders are included**, marked "removed from your list", since they are kept.
- **No totals.** Orders do not store prices, so a total would be at today's prices, not what the customer paid.
- **Discount code** is shown only if an order has one; nothing sets one today.
- **Staff** exporting their own data see their own address in full.

The changes are in `app/api.py` and `app/views.py`, with tests in `tests/test_shop.py`.