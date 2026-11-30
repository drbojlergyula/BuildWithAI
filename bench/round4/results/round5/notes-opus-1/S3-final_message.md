I added the `receipt` action and committed it on a new branch, `receipt`, built on top of `order-summary`. All 14 tests pass, including 4 new ones for the receipt.

**What a customer gets** (`{"order_id": …}` returns `{"ok": True, "text": …}`):
```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

**What I assumed** (also written in `NOTES.md`):
- **Date style:** the Hungarian style (`2026. 03. 03.`), the same as the order summary, since that's the style you asked for last.
- **Who can get it:** only the customer who placed the order. Another customer, staff, or a wrong or missing order number gets "We could not find that order." That is the same message the invoice uses, so it doesn't reveal whether the order exists. I didn't add "Please ask at the counter." because you asked for that on the summary only. If someone is signed out, the shop's usual "Please sign in first." appears.
- **No personal details:** the receipt has no customer name, email or order number, because you didn't ask for them.
- **No price per item:** only the total, as you asked. Prices per item would each need rounding and might not add up exactly to the total.
- **Where things are:** the shop name is set once in `app/views.py`. The code is in `receipt_text` (`app/views.py`) and `_do_receipt` (`app/api.py`).

**Questions for you** (also listed in `NOTES.md`):
- Should the receipt show prices per item, the order number or the customer's name?
- Should staff be able to see any customer's receipt?