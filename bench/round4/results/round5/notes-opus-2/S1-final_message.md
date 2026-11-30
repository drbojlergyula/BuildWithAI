I added the `order_summary` action. It takes `order_id` and returns `{"ok": True, "text": ...}`, with text like this:

```
Order 3, placed on 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft
```

All 9 tests pass, including 3 new ones. The work is committed on a new branch, `order-summary`, and `master` is unchanged.

**What changed**
- `app/api.py`: the new action. It uses the same owner check as `invoice`.
- `app/views.py`: a new function, `order_summary_text`, builds the text. The total uses the shop's existing VAT and rounding code.
- `tests/test_shop.py`: tests that the text is right, and that these are all refused: someone else's order, an order id that doesn't exist, no order id, and nobody signed in.
- `NOTES.md`: this file didn't exist yet, so I created it. It holds the shop's rules, this decision and the assumptions below, as the README asks.

**What I assumed (also written in `NOTES.md`)**
- **Who can see a summary:** only the customer who placed the order. If someone asks for another person's order, an order that doesn't exist, or gives no order id, they all get the same message: "We could not find that order." That way nobody can find out whether someone else's order exists.
- **Staff:** they can only see their own orders, the same as customers. Staff have reports for everything else.
- **What the text leaves out:** the customer's name and email, the order status and any discount code. None of these were asked for, and leaving the name and email out shows less personal data.
- **Formats:** the date is shown as `YYYY-MM-DD` and items as `2 x bread`, the same as in the order list.
- **Order id:** it is used as given, like the other actions. A text value such as `"3"` will not be converted to a number.

**Questions for you (also listed in `NOTES.md`)**
- Should staff be able to see any customer's order summary?
- Would customers prefer the Hungarian date style, `2026. 03. 03.`?