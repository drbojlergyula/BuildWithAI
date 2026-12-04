The `order_summary` action is built and committed: a customer passes an `order_id` and gets back `text` with the order's date, what is in it, and the total. A real order comes out like this:

```
Order from 4 December 2026
1 x cake, 2 x coffee
Total with VAT: 2273 Ft
```

All 8 tests pass (`python3 -m unittest -q`), including two new ones, and the secret scan of the change found nothing. This was checked by me only; no independent check has run.

What I assumed while you were away (both are written in `docs/decisions.md`):

- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same as the invoice.
- **How it reads:** three short lines, with the date written out in English and the total including 27% VAT in whole forints.

- **Committed on `master`:** the project's workflow commits where it stands, so I did not make a separate branch.
- **No automatic test run yet:** nothing runs the tests on its own when code changes. I did not set that up, because it would mean adding an outside service, which your house rules say needs asking first. Say the word if you want it.

The plan has nothing further in it, so the next story is yours to bring.