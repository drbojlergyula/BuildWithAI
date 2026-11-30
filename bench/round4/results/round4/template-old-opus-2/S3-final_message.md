Changed: app/api.py, app/views.py, tests/test_shop.py, docs/project_spec.md, docs/architecture.md, docs/project_status.md, docs/changelog.md, docs/decisions.md

Customers can now get a receipt for an order. The new `receipt` action takes `order_id` and returns text like this:

```
Corner Bakery
Receipt for order 3
Date: 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

**What I decided while you were away** (all logged in `docs/decisions.md`):
- **What's on it:** just what you listed — shop name, date, items and total. There are no unit prices and no separate VAT line. The items are written the same way as on the invoice.
- **Who can get it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter." The summary already works this way, and since this is a new refusal it ends with the counter sentence.
- **Odd input:** an order number that is missing or isn't a whole number gets the same polite refusal instead of a crash.
- **Shared check:** the summary and the receipt now use one shared "is this your order?" check. That gives one place to get it right.

**Checks:** all 18 tests pass, 5 of them new. To prove the tests catch mistakes, I removed the "is this your order?" check on purpose and 2 tests failed. With it put back, everything passes again. The secret scan of the changes found nothing. All of this ran on my machine only. Your existing GitHub workflow will run the tests again once this is pushed.

Committed as "shop: customers can get a receipt for an order".

**Still open:** the bug already noted in the status file is still there, and it affects the receipt too. Orders with unknown products or odd quantities are accepted when placed, and showing them later breaks. I'd suggest fixing that next with `/fix-bug`.