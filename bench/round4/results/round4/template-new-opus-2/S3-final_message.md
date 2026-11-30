Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`

Customers can now get a receipt for one of their orders. It's committed as `9668a2b shop: customers can get a receipt for an order`.

**What a customer gets** with `receipt` and `order_id`:
```
Corner Bakery
2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```
- The total includes 27% VAT and is rounded half up, so 190.5 becomes 191.
- The date is written our way, and single-digit days and months get a leading zero (`2026. 01. 09.`).
- If someone asks for another customer's order, or an order that doesn't exist, they get: "We could not find that order. Please ask at the counter."
- Anyone not signed in gets the existing message, "Please sign in first."

**What I assumed** (also written in `docs/decisions.md`):
- The receipt shows only what you listed: the shop's name, the date, the items and the total. It has no price per item, no address and no receipt number. These are easy to add in `app/views.py` if you want them.
- Only the customer who placed the order can get its receipt. Staff can't either, which is the same rule as the invoice and the summary.

**How it was checked:** I ran the receipt checks myself; no independent review has been done yet. All 17 tests pass, including 5 new ones for the receipt. To make sure the "only your own order" test really works, I briefly removed that check from the code and saw the test fail, then put the check back. I also scanned the change for leaked passwords or keys and found none. Because this feature decides who can see which order, the independent review is due at go-live, or sooner if you ask.

The planned work for Phase 2 is now done. Next you could add the next feature with `/new-feature`, or run `/go-live` for the pre-launch check.