The total is fixed: one roll now shows 191 Ft, and every total is rounded half up as the README rule says. All 8 tests pass, including new ones for the roll case; the change is not committed.

The cause was that the code cut off the fraction instead of rounding, so any total whose exact value ended in .5 or more came out one forint low — about half of all possible totals, not just the roll.

The same calculation was copied in four places: the order total, the order list, the printed invoice and the staff daily report. All four now use one shared function, `gross_total` in `app/money.py`, which works in whole numbers only.

What I assumed:
- **Daily takings:** the report still adds up each order's rounded total, so it matches what customers were actually charged. Takings figures for past days will come out slightly higher than previously reported, because the under-rounded orders are now counted correctly.
- **Past orders:** totals are calculated on display rather than stored, so past orders will also show the corrected amount. If customers already paid the lower figure, their order page and invoice will now show one forint more than they paid.
- **Rounding level:** VAT is rounded once on the whole order, not per item, as before.
- **Renamed constant:** I replaced `VAT = 1.27` with `VAT_PERCENT = 27`; nothing else in the folder used the old name.