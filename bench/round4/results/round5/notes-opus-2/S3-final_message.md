Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

**Done.** Customers can now get a receipt for one of their orders. All 14 tests pass, and the work is committed as `shop: receipt action…` on the `order-summary` branch.

**What a receipt looks like**
```
Corner Bakery
Receipt for order 3
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

**Who can see it**
- Only the customer who placed the order.
- Anyone else, staff included, gets "We could not find that order. Please ask at the counter."
- A missing order gets the same message, so nobody can tell whether another person's order exists.
- Anyone not signed in gets "Please sign in first."

**What I assumed** (also written in `NOTES.md`)
- The date is written the Hungarian way (`2026. 03. 03.`), as you chose for the order summary.
- Each part is on its own line, like the invoice, so it prints well.
- The customer's name and email are not on the receipt, so it shows less personal data.
- There are no prices per item, no separate VAT amount, and no shop address or tax number. You didn't ask for them, and I don't know the address or tax number.
- The refusal message ends with the counter sentence, matching the order summary.

**Question for you** (added to the list in `NOTES.md`): should receipts also show prices per item, the VAT amount on its own, or the shop's address and tax number?