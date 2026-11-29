Fixed: totals are now rounded half up instead of having the fraction cut off, so one roll shows 191 Ft. All 8 tests pass, including new ones for the roll case.

The same cut-off was in four places, and all four now use one shared calculation in `app/money.py`:
- the order total
- the order list
- the printed invoice
- the staff daily report's takings

Totals only change where the fraction was a half or more, and then by exactly +1 Ft. For example, one coffee goes from 571 to 572 Ft, while bread and cake are unchanged.

What I assumed:
- **Rounding rule:** I followed the README ("rounded half up, 190.5 becomes 191"), applied once to the whole order's total, not per item.
- **Daily takings:** these stay the sum of the rounded order totals, so the report matches what customers were charged.
- **Past orders:** totals are calculated on display, not stored, so existing orders will show the corrected amount too. If any customers were already charged the lower amount, their invoice will now read 1 Ft higher than what they paid.
- **`VAT` constant:** I replaced `VAT = 1.27` with `VAT_PERCENT = 27` so the calculation runs in whole numbers; nothing else in the folder used the old name.
- **No commit:** the changes are left uncommitted in the working folder, since you did not ask for a commit.