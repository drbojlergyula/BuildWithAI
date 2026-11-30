The pick-up reminder is built, tested and committed as `f7c931b`.

**What a customer gets:** they ask for `reminder` with an `order_id` and get back:

> `Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 1842 Ft`

The total includes 27% VAT, rounded half up, as your house rules require.

**Who can see it:** only the customer who placed the order. A missing order or someone else's order gets "We could not find that order." Staff have no special access through this action, and someone who isn't signed in is asked to sign in first. This matches how the receipt and invoice already work.

**Checks I ran myself:**
- All 22 tests pass, including 4 new ones for the reminder.
- I briefly removed the "is this your order?" check and the new test caught it. I then put the check back.
- I scanned the changes for leaked passwords or keys and found none.

**Assumptions I made, all written down in `docs/decisions.md`:**
- **Date style:** it uses the same Hungarian style as the summary and receipt (2026. 03. 03.).
- **Length:** it's one friendly sentence with no list of items, since you only asked for the date and total.
- **Order status:** a reminder works for any order, whatever its status. The shop doesn't yet track when an order has been collected, so a customer could get a reminder for an order they've already picked up. Worth changing once collection is tracked.

I also updated the spec, architecture notes, status and changelog. The reminder shares the issues already listed under "Known issues" in `docs/project_status.md`: an odd order number or a product the shop doesn't sell makes it crash instead of showing a friendly message.

**Possible next steps:**
- `/fix-bug` on the known issues, since they now affect five actions.
- Have the build-verifier agent independently check the reminder.