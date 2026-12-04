Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/decisions.md`, `docs/changelog.md`, `.github/workflows/tests.yml`

Customers can now get a pick-up reminder for an order. The action is `reminder`: you give it `order_id` and it returns `text`, like this:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft

**What I assumed, since you were away** (also written in `docs/decisions.md`):
- **Date and total:** the date uses the same form as the order summary. The total includes the 27% VAT and is rounded to whole forints, like every other total.
- **Whose orders:** customers can only get reminders for their own orders. Anyone else, staff included, gets "We could not find that order." The same happens if the order doesn't exist or no order number is given. This matches order total and invoice. I left off "Please ask at the counter." because, so far, only the order summary ends with that line.
- **Collected orders:** the reminder works for any of the customer's orders. Nothing marks an order as collected yet, so it can't skip ones that were already picked up.
- **Delivery:** the reminder is only text the website shows. It does not send an email or text message, because that would need an outside service.

**Checks:** all 13 tests pass, including 2 new ones for the reminder. I ran it by hand: 3 cakes on 4 Dec gives "Your order from 2026. 12. 04. is waiting for you. Total with VAT: 3391 Ft". I also broke the "own orders only" check on purpose and the tests caught it. A scan for leaked passwords or keys found nothing. Only I have checked this so far; a second, independent check comes before launch or whenever you ask.

**Also added, using your standing yes:** the tests now run automatically on GitHub every time code is pushed. It's free and needs nothing installed. That's in its own commit.

There are two commits: `shop: pick-up reminder — …` and `shop: run the tests on every push`.

Phase 2 has nothing else planned yet. When you're back, `/new-feature` adds the next thing to the plan, and `/go-live` runs the pre-launch check.