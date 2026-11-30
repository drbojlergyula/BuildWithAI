Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `NOTES.md`

The order summary now follows all four points, the 8 tests pass, and it is committed as `shop: add order summary, with our date format and counter message`.

- **Date:** the summary now reads `Order of 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`.
- **Refusal:** when the order is not the customer's own, or does not exist, the summary answers "We could not find that order. Please ask at the counter."
- **Commit:** yesterday's work and today's corrections are in the one commit; nothing is left uncommitted.
- **Rules written down:** your four points are in `NOTES.md`, so later sessions read them first.

What I assumed:

- **Order list date left alone:** the customer's order list still gives its date as `2026-03-03`. You asked only for the summary, the list is older work, and the website may sort on that field. If the website shows it to customers as it is, it breaks your date rule — say so and I will change it.
- **Old messages unchanged:** "Please sign in first." and "Sorry, we could not do that." keep their wording, even when they answer a summary request.

Still open from yesterday, not touched: an order containing a product we do not sell (say "pie") is accepted, and then its summary, total and invoice crash instead of giving a readable message.