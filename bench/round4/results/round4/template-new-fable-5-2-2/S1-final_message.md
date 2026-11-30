The `order_summary` action is built and committed on a new branch, `order-summary` (not merged into `master`).

Given an `order_id`, it returns one line of text, for example:

`Order from 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`

The total includes 27% VAT, in whole forints rounded half up, per the house rules.

**Checks:** I ran the test suite myself and all 8 tests pass, including two new ones for this action. I also removed the ownership check temporarily to confirm the tests catch it, then restored it. No independent check has been run; that comes at go-live or when you ask.

**What I assumed while you were away** (also written in `docs/decisions.md`):
- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same as the invoice.
- **Format:** one line, with the date written as in the order list (2026-03-03) rather than "3 March 2026".
- **Branch:** I kept the work on its own branch rather than committing straight to `master`.

Nothing automatically runs the tests when code changes. I can add a small check that runs them on every push — say if you want it.

Next in the plan: nothing is planned yet — bring the next story and say `/build-next` when ready.