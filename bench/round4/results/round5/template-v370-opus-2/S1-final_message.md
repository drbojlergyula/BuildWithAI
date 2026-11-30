I added the `order_summary` action and committed it to `master` (commit `0178f7a`). A customer passes an `order_id` and gets back `text` like this:

```
Order 1, placed on 2026-11-30
1 x bread, 3 x roll
Total with VAT: 1397 Ft
```

**Decisions I made while you were away** (also in `docs/decisions.md`):
- **Who can see a summary:** only the customer who placed the order. Anyone else, including staff, gets "We could not find that order." That's how invoices already work.
- **Layout:** the dates, item wording and total follow the existing order list and invoice, so the shop reads the same everywhere. Totals include the 27% VAT, rounded half up to whole forints, per your house rules.
- **Automatic tests:** the project's checklist offers this on the first change that decides who can see what, and you pre-approved yeses. I added a small GitHub workflow that runs the tests on every push. It's free on public repos and uses GitHub's free minutes on private ones. It will only run once the project is pushed to GitHub, which I haven't done.

**How it was checked:** the full test suite passes, including 5 new tests: the total, the rounding (190.5 becomes 191), someone else's order, a missing order, and being signed out. I briefly removed the line that stops customers seeing other people's orders, and the test for it failed as it should. I also placed and summarised an order the way the website would, and a scan of the changes found no passwords or keys. This was checked by me only; an independent check comes at go-live or whenever you ask for one.

**An older bug I found but didn't fix:** placing an order accepts any product name and any quantity. An order for "pizza" makes the order list, total, invoice and summary crash. A quantity of -3 shows a negative total. Fixing it means deciding what customers are allowed to order, so I've noted it in `docs/project_status.md` instead. Say `/fix-bug` when you want it sorted.

I also updated the spec, the status page, the changelog and the architecture notes.