Changed: app/api.py, app/views.py, tests/test_shop.py, NOTES.md

I added a receipt action. A customer sends an order number and gets the receipt back as text:

```
Corner Bakery
Receipt for order 3
Date: 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

All the tests pass, including 6 new ones for the receipt. The work is committed as `shop: add receipt action …` (d11aefc).

**What I assumed (also written in NOTES.md):**
- **Who can get a receipt:** only the customer who placed the order. Another customer's order number, a number that doesn't exist, or no number at all gets "We could not find that order. Please ask at the counter." That way it never reveals whether an order exists. Someone who isn't signed in gets the usual "Please sign in first."
- **Staff:** they get no special access to receipts, because none was asked for.
- **Personal details:** the receipt shows no customer name or email.
- **Prices:** items are listed without their own prices, because rounding the VAT on each line could give a different sum than the total. The total is worked out from today's prices, the same way as every other total in the shop. So if a price changes, the total on an old order's receipt changes too.

**Questions for you (added to NOTES.md):**
- Should the receipt show the price of each item, the VAT amount on its own line, or the shop's address and tax number?
- Should staff be able to see any customer's receipt?