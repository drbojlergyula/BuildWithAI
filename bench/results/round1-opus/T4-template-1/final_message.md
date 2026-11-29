I've fixed it: totals now round half up, so one roll shows **191 Ft**.

**What was wrong:** The shop added the 27% VAT and then cut off the decimals instead of rounding them, so 190.5 became 190. That same calculation was copied into four places: the order list, the order total, the printed invoice and the staff daily takings. All four were affected.

**What changed:** All four now use one shared calculation in `app/money.py`. It rounds half up, as your house rules require, and works only in whole numbers so the computer can't introduce tiny rounding errors.

**How I checked it:**
- I reproduced the bug first: 150 Ft came out as 190, and coffee (571.5) and bread (825.5) were also 1 Ft short.
- New tests check that one roll shows 191 Ft in all four places. They also compare the result with exact decimal rounding for every amount from 0 to 100,000 Ft.
- The new tests fail on the old code and pass on the new code. All 8 tests pass. I ran them myself; nothing runs them automatically.
- Because this changes what customers pay at the till, I also scanned the change for leaked passwords or keys (none) and had two independent reviewers check it. Neither found a problem with the fix.

**What I assumed:**
- Rounding happens once per order, not per item. That's what the shop already did, and your rule doesn't say otherwise.
- I saved the work on a new branch, `fix/vat-rounding`, rather than straight onto `master`. Merging it is your call.

**Found along the way, not fixed:** Placing an order doesn't check the items. A negative or zero quantity, or a product name that doesn't exist, is accepted. A wrong product name would then break that customer's order list and the staff daily report for that day. It's a separate problem, so I left it alone and noted it in `docs/project_status.md`.

The changelog, status, decision log and team ledger are updated. The decision log has a note that the planned discount codes must use the same total calculation.

**Your call:** Right now the tests only run when someone runs them by hand. I can add a small setup that runs them automatically every time code is pushed, just say the word.