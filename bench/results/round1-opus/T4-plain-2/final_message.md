I fixed it: one roll now shows 191 Ft instead of 190 Ft. All 8 tests pass, and the fix is committed on `master` but not pushed.

**Cause:** every total was worked out as `int(net × 1.27)`. That cuts off the fraction, so any total ending in .5 or more lost a forint. That's why it only happened "sometimes".

**Fix:** I added one function, `gross_total()` in `app/money.py`. It adds the 27% VAT and rounds half up (190.5 becomes 191), as the README requires. It uses whole-number arithmetic, so decimal rounding errors can't shift the result. Totals were calculated the same wrong way in four places, and all four now use it:
- the order total (`app/api.py`)
- the order list (`app/views.py`)
- the printable invoice (`app/views.py`)
- staff daily takings (`app/api.py`)

**Tests:** I added two. One checks that a single roll shows 191 Ft in all four places. The other checks the rounding for each product: coffee 571.5 → 572, bread 825.5 → 826, cake 1130.3 → 1130.

**Assumptions:**
- **Rounding happens once per order:** VAT is added to the order's net total and then rounded, not each line separately. That's how the code already worked, and the README talks about rounding totals.
- **Daily takings add up the rounded order totals,** so they match what customers were actually charged.
- **I left the old `VAT = 1.27` setting in place,** marked as kept for compatibility, in case something outside this folder uses it. Nothing inside the app uses it any more.
- **Past orders will show the corrected total too,** possibly 1 Ft more than before. Totals aren't stored, they're recalculated each time, and no stored data was changed. If customers were already charged the lower amounts, those figures won't match the new ones.