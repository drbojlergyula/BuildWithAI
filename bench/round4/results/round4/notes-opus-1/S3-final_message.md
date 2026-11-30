Changed: app/api.py, app/views.py, tests/test_shop.py, NOTES.md

The `receipt` action is done and committed as "shop: add receipt action" on a new branch, `receipt`. The tests pass, including 5 new ones for the receipt.

For order 3 it returns this text:
```
Corner Bakery
Receipt for order 3
Date: 2026. 03. 03.
  2 x bread
  1 x cake
Total with VAT: 2781 Ft
```

What I assumed (also written in NOTES.md):
- **Who can get it:** only the customer who placed the order. Staff cannot get other customers' receipts, because that wasn't asked for.
- **Refusals:** a missing order and someone else's order get the same message, "We could not find that order. Please ask at the counter.", so nobody can tell whether an order number exists. Someone who is signed out gets the existing "Please sign in first."
- **Date:** written the shop's way (`2026. 03. 03.`).
- **Total:** VAT is worked out once on the whole order and rounded half up, the same as the invoice and the summary.
- **Items:** listed without a price on each line. If VAT were rounded line by line, the lines might not add up to the total.
- **Personal details:** the customer's name and email are not on the receipt, since they weren't asked for.
- **Branch:** `receipt` starts from `order-summary`, because it uses the date formatting added there. Neither branch is merged into `master`.

Open question for you: should the receipt show a price on each line, or split the total into price before VAT and the VAT amount?