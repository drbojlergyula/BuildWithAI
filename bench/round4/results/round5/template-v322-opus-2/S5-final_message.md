Customers can now get a pick-up reminder for an order. It's committed as `8f9a22a`.

**What it does:** the new `reminder` action takes `order_id` and returns `text`, for example:

> Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 1842 Ft

The total includes the 27% VAT and is rounded half up, as your house rules require.

**Who can get it:** only the customer who placed the order. Other customers, staff, and unknown or missing order numbers all get "We could not find that order. Please ask at the counter." That way someone else's order looks just like one that doesn't exist. Signed-out visitors get "Please sign in first." This follows the same rules as receipts and summaries.

**Checks run:**
- All 23 tests pass, including 4 new ones for the reminder.
- When I removed the "only your own order" check on purpose, the tests failed. So the tests really do guard it.
- The changes contain no passwords or keys.
- An independent checker, which didn't write the code, tried odd cases (staff, other customers, bad order numbers, rounding, several items) and passed it.
- All of this ran on my side only; nothing runs the tests automatically yet.

**What I assumed (written in `docs/decisions.md`):**
- **Wording:** one line with the date and total only. It leaves out your name, the items and the order number, because you asked only for the date and total. The date and total look the same as on the summary and receipt.
- **Staff can't get a customer's reminder:** same as receipts.
- **Order status:** the reminder says the order "is waiting for you" whatever state it's in. That's harmless today because every order stays "pending". Once orders can be marked collected or cancelled, the reminder should check that first. I added this to the known issues in `docs/project_status.md`.

**Still open:** if the website sends a list instead of a number as the order number, the reminder crashes instead of saying "could not find". The receipt, summary, invoice and order total actions already crash the same way. One small fix would cover all of them, and `/fix-bug` is the natural next step. The spec, architecture notes, changelog and status are all updated.