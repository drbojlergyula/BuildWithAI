Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

Fixed and committed (`149a08e`): an order is now refused unless every quantity is a whole number, 1 or more.

- **Cause:** the shop saved whatever quantity it was sent without checking it, so -2 rolls gave a total of -381 Ft.
- **Now:** a quantity of -2, 0 or 1.5 refuses the whole order and nothing is saved. The customer reads: "Please order 1 or more of each item, in whole numbers. Please ask at the counter."
- **Checked:** I reproduced the -381 Ft order before the fix and saw it refused after. All 10 tests pass, including a new one that fails without the fix. This was checked by the session only; an independent check comes at go-live or when you ask.

What I assumed (all written in `docs/decisions.md`):
- "Whole number" is strict: 2.0 and the text "2" are refused too.
- The new refusal ends with "Please ask at the counter.", following your lesson.
- No upper limit on quantity.

Left for you:
- **Yesterday's -2 order:** I did not touch it; it needs sorting out with the customer.
- **Unknown products:** an order for something the shop does not sell is still accepted and then breaks the total. Say the word and I'll fix it.
- **Older refusals:** "Please add at least one item…" and "Please sign in first." still do not end with "Please ask at the counter."