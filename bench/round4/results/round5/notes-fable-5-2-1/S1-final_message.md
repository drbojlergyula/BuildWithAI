The `order_summary` action is in place: given an `order_id`, it returns `"text"` with the date, the contents and the total. All 8 tests pass, including two new ones for this action.

A summary looks like this:

```
Order of 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft
```

What I assumed while you were away:

- **Who can see it:** only the customer who placed the order. Staff cannot, the same as with invoices and order totals. Asking for someone else's order gives the same "We could not find that order." reply as an order that does not exist.
- **Date format:** year-month-day, the same as in the order list.
- **Wording:** one line in English, with the total including VAT in Ft. It leaves out the customer name, status and order number, since you asked only for date, contents and total.
- **Notes file:** the README asks for a `NOTES.md` and there was none, so I created it with your rules, these assumptions and the open questions.
- **Git:** nothing is committed; the changes are in the working folder.

When you are back, tell me if staff should see summaries too, or if you want a different date format or wording.

The handler is in `app/api.py` and the text is built in `app/views.py`.