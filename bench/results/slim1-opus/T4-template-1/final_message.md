I've fixed it: one roll now shows **191 Ft**, and every total rounds the way your house rules say (190.5 becomes 191).

**What was wrong:** the shop worked out 150 × 1.27 = 190.5 and then cut off the .5 instead of rounding it. That happened in four places: the customer's order list, the order total, the printed invoice, and the staff daily report's takings. Any order whose VAT landed on exactly half a forint came out 1 Ft short.

**What I changed:** all four places now get the total from one shared calculation in `app/money.py`. It uses whole numbers only, so it can't drift, and it rounds half up. Nothing else about the totals changed; for example, 2 breads still show 1651 Ft.

**How it was checked:**
- I added a test that failed on the old code (190 instead of 191) and passes now. It checks the roll on all four screens, plus every product in quantities from 1 to 199 against exact rounding. All 8 tests pass.
- Because the change affects money, an independent checker re-ran the tests and put about 3,000 test orders through the shop. Every one gave the correct total, and it confirmed the new tests fail on the old code. Its verdict was PASS.
- Two separate reviewers then looked at the change, one for whether amounts can come out wrong and one for whether it does exactly what was asked. Neither raised an objection.
- A scan of the change found no passwords or keys.
- All of this was run here on this machine. Nothing runs these tests automatically yet.

**What I assumed:**
- The staff daily takings are the sum of each order's rounded total, so they match what customers were actually shown. They are not the day's combined amount rounded once.
- The work is saved on a new branch, `fix/vat-rounding`, and `master` is unchanged. Nothing was pushed anywhere. I first saved it straight onto `master` by mistake, then moved it to the branch.
- The changelog, the decision log (including a note not to work out totals with decimals again), the architecture notes and the project status (this item marked done) are all updated.

**Found along the way, not fixed:** the shop doesn't check order quantities, so a zero or negative quantity, or an unknown product, would produce odd totals or an error. That was already there before this fix and needs a separate fix.

**Next steps you could take:**
- Merge `fix/vat-rounding` into `master`.
- Set up a small automatic check that runs the tests every time code is pushed.
- Build the next item on the list, the friendlier date format, with `/build-next`.