The `order_summary` action is built and committed on `master`: it takes `order_id` and returns `text` with the date, the items and the total.

For example: `Order of 2026-12-04: 1 x cake, 2 x coffee. Total with VAT: 2273 Ft`

The total includes 27% VAT, in whole forints rounded half up.

**What I assumed** (both are in `docs/decisions.md`):
- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same as the invoice. Say so if staff should be able to see summaries too.
- **Wording and date:** the date is shown as `2026-12-04` and the items as `1 x cake, 2 x coffee`, matching the order list. Both are easy to reword.

**How it was checked:** I ran it myself; nobody independent has checked it yet — that comes at go-live or when you ask.
- All 8 tests pass (`python3 -m unittest -q`), including two new ones for the summary text and for who may see it.
- I ran the real flow: the owner gets the summary, another customer is refused.
- With the ownership check taken out, the new test fails, so it does guard the rule.
- The secret scan of the change found nothing.

The spec, architecture, changelog and status are updated too.

One offer, not done: nothing runs the tests automatically yet. I can add a small check that runs them on every push, but I left it because the folder has no remote and the house rules say no outside services without asking.

Nothing else is in the plan — say `/new-feature` or `/build-next` when you have the next story.