Changed: app/views.py, app/api.py, tests/test_shop.py

Customers can now get a receipt for an order. The new `receipt` action takes `order_id` and returns `text` like this:

```
Corner Bakery
Receipt for order 1
Date: 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

- **Who can get it:** only the customer who placed the order. Anyone else gets "We could not find that order. Please ask at the counter.", and so does someone asking for an order that doesn't exist or leaving out `order_id`. People who aren't signed in are turned away as before.
- **Tests:** I added five, and all 16 tests pass.
- **Committed** as "shop: add receipt action …".

What I assumed:
- **Branch:** the folder was on the unmerged `order-summary` branch. I made a new branch called `receipt` from it rather than adding to that one, so the receipt work includes the order-summary changes. `master` is untouched.
- **Layout:** one line per item, with quantity and product only and no price per item. Per-item prices with VAT, each rounded on its own, might not add up to the total, so I left them out. The customer's name isn't on the receipt either, because you didn't ask for it.
- **Refusal wording:** I used the same wording as the order summary's refusal, as your house rules ask for new refusals.