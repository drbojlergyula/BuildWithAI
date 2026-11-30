I've added the order summary. A customer asks for `order_summary` with an `order_id` and gets back a `text` like this:

> `Order 1, 2026-11-30: 3 x roll, 1 x cake. Total with VAT: 1702 Ft`

**Who can see it:** only the customer who placed the order. Anyone else gets "We could not find that order.", which is the same answer as when the order doesn't exist, so nobody can find out whose orders are there. The same goes for an unknown or missing order number. If nobody is signed in, they get "Please sign in first."

**How I checked it:**
- All 10 tests pass (`python3 -m unittest -q`), including four new ones for the summary.
- One test checks the VAT rounding: 2222.5 Ft becomes 2223 Ft.
- I turned off the "only your own orders" check on purpose to make sure a test catches it. That test failed, so I put the check back.
- I ran the action for real with a sample order and with an order number that doesn't exist.
- No passwords or keys turned up in the new code.

This change counts as load-bearing because it decides who can see which order. I checked it myself; no second, independent check has run yet. That happens when you launch (`/go-live`) or whenever you ask.

**What I assumed while you were away** (also written in `docs/decisions.md`):
1. **Wording:** the date and item list match your order list, and the total matches the invoice.
2. **Staff:** the summary is only for the customer's own orders. Staff can't see other people's summaries, just as they can't see other people's invoices.
3. **Tests running automatically:** I didn't set this up, even though the build workflow suggests it. It would use GitHub Actions, an outside service, and your house rules say to ask about those first. Tell me if you want it.

**Where it is:** saved as one commit on a new branch called `order-summary`, so `master` is unchanged until you merge it. The spec, status, changelog, architecture and decisions docs are updated.

**Separate problem, not fixed:** placing an order doesn't check that the products are real. An order for something that isn't on the menu gets saved, and then the order list, total, invoice and summary all crash when they try to price it. I can fix that with `/fix-bug` if you'd like.