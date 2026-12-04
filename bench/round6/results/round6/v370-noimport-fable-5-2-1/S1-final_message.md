`order_summary` is built and committed (`cb32a63`, on `master`): given an `order_id`, it returns `text` with the order's date, its items and the total.

For an order of 2 bread and 1 coffee placed on 3 March 2026, the customer sees:

> Order of 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft

All 8 tests pass, including two new ones for the summary. I also checked that the privacy test fails when the "is this your order?" check is removed. This was checked by me in this session only; an independent check comes at go-live or when you ask.

What I assumed while you were away (each is written in `docs/decisions.md`):

- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same as the invoice. Say so if staff should be able to see summaries too.
- **Wording and date format:** the date is shown as `2026-03-03` and items as `2 x bread`, matching the order list, and the total line matches the invoice. A friendlier date like "3 March 2026" is a small change if you prefer it.
- **No automatic test run added:** the workflow calls for offering one (CI) on a change like this, and your blanket yes would cover it. I held off because the project has no GitHub remote, so the file could not run or be checked. The offer stands once the code is pushed somewhere.

The code is in `app/api.py` and `app/views.py`; the spec, architecture, changelog and status docs are updated to match.

Nothing else is in the plan yet — bring the next story when you are back.