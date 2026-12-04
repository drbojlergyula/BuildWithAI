The `order_summary` action is built and saved. A signed-in customer sends `order_id` and gets back `text` like this:

> Order from 3 March 2026: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft.

The tests pass (8, two of them new), and I confirmed the new ownership test fails when the check is removed. This was checked by the session only; no independent verifier ran.

What I assumed while you were away (both are recorded in `docs/decisions.md`):

- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same as the invoice.
- **Date wording:** the date is written in words ("3 March 2026"), not as 2026-03-03 like the order list, because it reads better on a phone.
- **Total:** it includes 27% VAT, rounded half up to whole forints, per the house rules.

I committed on `master`, since the project's workflow saves there and there is no other branch. Nothing was pushed.

One open offer: nothing automatically runs the tests on each save yet. I did not add a GitHub workflow for it, because that counts as an outside service under your house rules and I did not want to stretch your blanket yes that far. Say the word and I'll add it.

Nothing else is in the plan for Phase 2 yet.