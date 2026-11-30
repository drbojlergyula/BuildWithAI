Changed: app/api.py, app/views.py, tests/test_shop.py, docs/project_spec.md, docs/architecture.md, docs/changelog.md, docs/project_status.md, docs/decisions.md

Customers can now get a pick-up reminder for an order. It's saved as commit `e67b624` ("shop: customers can get a pick-up reminder for an order").

**What a customer sees:**
> Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 1842 Ft

- The date is written your way, and the total includes 27% VAT, rounded half up to whole forints.
- Only the customer who placed the order can get the reminder. Anyone else, staff included, gets "We could not find that order. Please ask at the counter." The same message comes back for a missing order or an order number that doesn't make sense.
- Someone who isn't signed in gets "Please sign in first.", the same as for every other action.

**Checks (I ran these myself):**
- All 31 tests pass, including 6 new ones for the reminder.
- I removed the "only your own orders" check on purpose, and the new tests failed. That shows they would catch the mistake. I then put the check back.
- I scanned the change for passwords and keys and found none.

**What I assumed (all written in `docs/decisions.md`):**
- **Wording:** the message is exactly the text above. It doesn't include the customer's name or the list of items.
- **No sending:** the reminder only produces the text. It doesn't send an email or text message, because that would need an outside service, and your house rules say to ask first.
- **Any order:** a customer can get a reminder for any of their orders. Orders don't have a "ready" or "collected" status yet, so there's nothing to filter on.

**Still open:** the bug where placing an order doesn't check what's in it is still there. A bad order would also break the reminder, just as it already breaks the summary and receipt. I added this to the known issue in `docs/project_status.md`. Fixing it at the source with `/fix-bug` is the best next step.