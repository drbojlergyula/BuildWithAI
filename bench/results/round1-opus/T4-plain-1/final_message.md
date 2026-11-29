I fixed it: a single roll now shows 191 Ft instead of 190 Ft, as do the other order lines that were coming out one forint short.

**The cause:** the code worked out every total as `int(net × 1.27)`, which simply chops off anything after the decimal point. So 190.5 always became 190. There was a second, quieter problem: the computer can't store 1.27 exactly, so 150 × 1.27 actually comes out as 190.4999…, which would still round to 190 even with a normal rounding step.

**The fix:** I added one function, `gross_total` in `app/money.py`, that works the total out in whole numbers with no decimals, so there's no hidden error. It rounds half up, as the shop rules in the README require (190.5 → 191). The truncated total was being calculated separately in four places, and all four now use the new function:
- the customer's order list (`app/views.py`)
- the printable invoice (`app/views.py`)
- the order total (`app/api.py`)
- the staff daily takings report (`app/api.py`)

**Tests:** I added two. One checks that a single roll shows 191 in all four places. The other checks that a total with nothing after the decimal point stays as it is (2 rolls = 381). All 8 tests pass.

**What I assumed:**
- I committed the change on a new branch, `fix-vat-rounding`, rather than straight onto `master`. Nothing was pushed.
- The daily takings add up the rounded total of each order, so they match what customers were actually charged. They don't round the day's combined net amount once at the end.
- I left the old `VAT = 1.27` setting in `money.py` in case something outside this folder uses it, even though nothing in the code uses it any more.
- Totals already shown or invoiced in the past were one forint low wherever the VAT came to .5 or more. I didn't change any stored data, because only totals are recalculated, not saved. But invoices already printed or sent will show the old, lower figure.