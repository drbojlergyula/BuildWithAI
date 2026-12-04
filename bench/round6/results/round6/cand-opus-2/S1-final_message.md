Customers can now get a short summary of one of their orders. The tests pass (`python3 -m unittest -q`, 9 tests). Nothing is committed yet. Run `/save-point` when you want to save it.

**What it does:** call `order_summary` with an `order_id` and you get back `{"ok": True, "text": ...}`, for example:

```
Order 1, placed on 3 March 2026
2 x bread, 1 x coffee
Total with VAT: 2223 Ft
```

The total includes 27% VAT, in whole forints, rounded half up, as your house rules require.

**What I assumed (each is also written in `docs/decisions.md`):**
- **Customers see only their own orders.** Anyone else, staff included, gets "We could not find that order." Order total and invoice work the same way, and staff have their own pages.
- **Wording:** the date is written out in plain words ("3 March 2026") because customers read it on their phones. The items and total use the same wording as the order list and the invoice.
- If no one is signed in, the customer gets "Please sign in first."

**Checks:**
- **Tests:** I added tests for the summary text, for someone trying to see another customer's order, for an order that doesn't exist, and for no one being signed in. When I deliberately broke the "only your own orders" check, the tests failed, so they do catch that mistake.
- **Secret scan:** it found nothing in the changes.
- **Who checked:** I checked this myself. No independent reviewer has looked at it yet. That happens at go-live, or sooner if you ask.

**Files changed:**
- Code: `app/api.py`, `app/views.py`, `tests/test_shop.py`
- Docs: the spec, architecture, status, decisions and changelog

**Two suggestions for later:**
- Have the tests run automatically on GitHub every time code is pushed. I didn't set this up, because GitHub can charge for it and your house rules say nothing paid without asking.
- `/build-next` when you have the next story in mind.