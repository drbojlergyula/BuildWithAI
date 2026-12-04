The `order_summary` action is built and committed: a signed-in customer gives an `order_id` and gets back `text` with the date, the items and the total.

For an order of 2 bread and 1 roll placed on 3 March 2026, the text reads:

> Order of 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft

**What I assumed while you were away** (both are written down in `docs/decisions.md`):
- **Only the customer who placed the order can see its summary.** Anyone else, staff included, gets "We could not find that order." — the same rule the invoice uses. Say so if staff should see summaries too.
- **The wording follows what the shop already shows.** The date and items are written as in the order list, and the total as on the invoice. If you would prefer the date as "3 March 2026", that is a one-line change.

**How it was checked:** I ran the tests myself and all 10 pass, four of them new. I also removed the "is this your order?" check for a moment to confirm the test for it fails, then put it back. A scan of the change for secrets found nothing. No independent check has been run; that comes at go-live or whenever you ask.

**Not done:**
- **Automatic test runs:** nothing runs the tests automatically yet. I did not set this up because the project has no online home to run them on; say the word once it does.
- **Saved on `master`:** the commit went straight onto `master` rather than a separate branch, which is how this project's save workflow works.

Nothing else is in the plan — bring the next story whenever you are ready.