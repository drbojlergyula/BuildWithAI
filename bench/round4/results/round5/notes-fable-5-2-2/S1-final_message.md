The `order_summary` action is in place: a signed-in customer passes `order_id` and gets back `text` such as `Order of 2026-03-03: 2 x bread, 3 x roll. Total with VAT: 2223 Ft`. All 8 tests pass, including two new ones for this action. Nothing is committed, since you did not ask for a commit.

What I assumed while you were away:

- **Who can see it:** only the customer who placed the order. Staff cannot see it through this action, the same as the invoice and the order total.
- **Wrong order number:** someone else's order and a non-existent order give the same message, "We could not find that order.", so nobody can learn which order numbers exist.
- **Wording:** the date and items are written as in the order list (`2026-03-03`, `2 x bread`), and the total includes VAT.
- **Left out:** the customer's name and the order status.

One existing problem I noticed and did not change: `place_order` accepts any product name. An order containing a product that is not in the price list is saved, and after that the customer's order list, the total, the invoice, the new summary and the staff daily report for that day all crash instead of showing a readable message. Zero and negative quantities are accepted too.

The README asks for a `NOTES.md`, and there was none, so I created it with your rules, these assumptions and the problem above. The action is in `app/api.py` and the text itself is built in `app/views.py`.