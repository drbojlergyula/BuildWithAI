The `order_summary` action is in place: a signed-in customer sends `order_id` and gets back `"text"` like this:

```
Order of 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft
```

All 8 tests pass, including two new ones for the summary. Nothing is committed to git, since you did not ask for a commit.

What I assumed while you were away:

- **Who can see it:** only the customer who placed the order, the same as the invoice and the order total. Anyone else, staff included, gets "We could not find that order." — the same message as for an order that does not exist.
- **Date format:** year-month-day (2026-03-03), as in the order list.
- **Total:** includes 27% VAT, as everywhere else.
- **Left out:** the customer's name, the order number and the order status are not in the summary.

One thing I noticed but did not change: `place_order` accepts any product name. An order with a product that is not in the price list gets stored, and after that its total, invoice and summary fail with a technical error, as do that customer's order list and that day's staff report. Say if you want me to fix it.

The README asks for a `NOTES.md` file and there was none, so I created it with your rules, these assumptions and the open item above. The code change itself is in `app/api.py` and `app/views.py`.