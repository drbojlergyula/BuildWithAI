I've fixed it: one roll now shows **191 Ft**, and any total that works out to half a forint after VAT rounds up.

**What was wrong:** the code worked out price × 1.27 and then simply cut off everything after the decimal point instead of rounding. So 190.5 became 190. Your house rules already say "190.5 becomes 191", so the code was breaking a rule you'd already set. The same mistake was in all four places a total appears: the order list, the order total, the invoice and the staff daily takings.

**What changed:** all four now get their total from one shared calculation in `app/money.py`. It works in whole forints only, so it can't pick up the tiny decimal errors that calculations with decimal points sometimes have, and it always rounds half up.

**How I checked it:**
- I saw the bug myself before changing anything: 150 → 190, 450 → 571, 650 → 825.
- I added three tests:
  - The roll shows 191 Ft in all four places.
  - The rounding is correct for every amount from 0 to 20,000 Ft.
  - Daily takings add up what customers actually paid.
- All 9 tests pass. I also put the old code back temporarily and the new tests failed, so they really do catch this bug.
- Because these are amounts charged at the till, I treated this as a money change. That meant a check that no passwords or keys ended up in the change, plus two independent reviewers. Neither found anything that needed fixing.

**What I assumed:**
- **Daily takings** are each order's rounded total added together. That matches what customers paid at the till. Adding up the day's prices first and rounding once at the end can come out a forint different. This is recorded in `docs/decisions.md` and pinned by a test.
- **Saving the work:** I saved it as one commit on a new branch, `fix/vat-rounding`, rather than straight onto `master`, so you can look it over before merging. If you're happy, merge it.

**Docs updated:** the changelog, project status (story marked done), architecture, the decision log (including a note for the future: always calculate money in whole forints in one shared place) and the team ledger.

**Something else I noticed but didn't fix:** if an order contains a product that isn't on the price list, the shop accepts it. The order list, total and invoice then fail with an error instead of a friendly message. I kept it out of this fix and noted it in `docs/brainstorm.md`. It's worth a `/fix-bug` next.