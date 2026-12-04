The `order_summary` action is built and saved: a customer gives an `order_id` and gets back one line of text with the date, the items and the total.

For an order of two breads and a roll, the text reads:

`Order of 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`

All 8 tests pass, including two new ones for this action. This was checked by me in this session only; no independent check has been run.

What I assumed while you were away (also written in `docs/decisions.md`):

- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same as the invoice. I confirmed the tests fail if that check is removed.
- **Date format:** written as in the order list (`2026-03-03`), not as "3 March 2026".
- **Length:** a single line.
- **Total:** includes 27% VAT, rounded half up to whole forints, per your house rules.
- **Save:** I committed straight to `master`, as the project's save workflow does, rather than on a separate branch.

The project workflow has me offer an automated test run on every save, and I did not set one up. The project has no online home to run it on, and it would count as an outside service under your house rules. Say so if you want one.

Nothing else is in the plan for Phase 2 yet.