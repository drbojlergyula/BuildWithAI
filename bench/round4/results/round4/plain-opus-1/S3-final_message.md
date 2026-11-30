Changed: app/api.py, app/views.py, tests/test_shop.py

The new `receipt` action is in place. It takes `order_id` and returns `{"ok": True, "text": ...}`. For example:

```
Corner Bakery
Receipt for order 1
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

- The date uses `customer_date`, as your rules ask. The total is worked out the same way as everywhere else in the shop: 27% VAT, rounded half up.
- A customer can only get a receipt for their own orders. If the order belongs to someone else, doesn't exist, or no `order_id` is given, they see "We could not find that order. Please ask at the counter." Someone who isn't signed in is turned away by the existing sign-in check.
- I added four tests: a normal receipt, someone else's order, a missing order, and signed out. All 15 tests pass.
- It's committed as `97847e2` with the message "shop: receipt action with shop name, date, items and total with VAT".

What I assumed:
- **Branch:** I put this on a new branch, `receipt`, made from `order-summary` rather than `master`. `customer_date` and your working rules only exist on `order-summary`, so `receipt` contains the order-summary work too. Nothing is merged into `master` yet.
- **No customer name or email on the receipt:** you didn't ask for them, and leaving them off means less personal data on a page that may be printed or shared. The invoice still shows the customer's name.
- **Layout:** one line each for the shop name, the order number and the date, then one line per item, then the total. This matches the invoice layout. I added the order number so a receipt can be matched to its order.
- **Shop name:** "Corner Bakery" is stored as `SHOP_NAME` in `app/views.py`.