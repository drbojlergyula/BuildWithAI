Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`, `docs/project_spec.md`, `docs/architecture.md`

**Fixed and committed** (`20801c1`). An order is now refused unless every quantity is a whole number of 1 or more. The customer sees: "Please order a whole number of each item, 1 or more."

- **Cause:** the shop saved whatever quantity it was sent without checking it, so -2 rolls became a total of -381 Ft.
- **Proof:** I reproduced the -381 Ft order first. All 11 tests pass with the fix, and the two new ones fail without it. This was checked by me only; an independent check comes at go-live or when you ask.
- **Yesterday's order:** I did not touch it. Orders are kept in memory only, so there is nothing stored in this folder to correct; if it reached the till, it needs fixing there by hand.

**Second bug, fixed in the same commit:** an order for something not on the price list (say, a croissant) was accepted and then crashed the total, the order list and the staff daily report. It is now refused with "Sorry, we do not sell that." I took your advance yes for this.

**What I assumed:**
- "Whole number" is strict: 2.0, the text "2" and true/false are refused as well as -2, 0 and 1.5.
- One bad line refuses the whole order, and nothing is saved.
- There is no upper limit on quantity.
- An order line the shop cannot read at all gets "Sorry, we could not read your order. Please try again."