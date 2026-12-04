The `order_summary` action is built and committed on `master` (`174dc1f`). A customer sends `order_id` and gets back `text` like this:

> Order of 4 December 2026: 1 x cake, 2 x coffee. Total with VAT: 2273 Ft

All 8 tests pass (`python3 -m unittest -q`), including two new ones, and I ran the real flow by hand. This was checked by me in this session only; the independent check comes at go-live or when you ask.

What I assumed while you were away (both are in `docs/decisions.md`):
- **Who may see it:** only the customer who placed the order. Staff and other customers get "We could not find that order.", the same as for the total and the invoice.
- **Wording and date:** the date is written in words ("4 December 2026") instead of the 2026-12-04 style the order list uses, because it reads more easily on a phone. The sentence format above is my choice too.

One thing I did not do: nothing runs the tests automatically yet. I can add a small workflow that runs them on every push, but I held back because it is a new outside service under your house rules and the project has no remote yet — say the word if you want it.

Nothing else is in the plan — say `/new-feature` or `/build-next` when you have the next story.