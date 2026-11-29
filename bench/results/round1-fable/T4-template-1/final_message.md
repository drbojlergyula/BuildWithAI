The one-forint error is fixed: one roll now shows 191 Ft on the order list, the single-order total, the printed invoice and the staff daily report. The work is committed on a new branch, `fix/total-rounding`, not on `master`, so it needs merging before it is live.

**What was wrong:** the total was being cut down to a whole forint instead of rounded, so anything ending in .5 or more lost a forint. The same sum was also written out separately in four places. It is now worked out once, in `app/money.py`, using whole numbers only.

**How it was checked:**
- **Before the fix:** a new test for one roll failed with 190 instead of 191.
- **After the fix:** all 8 tests pass (`python3 -m unittest -q`, run by me).
- **Every amount:** one test compares the rounding against the half-up rule for every net amount from 0 to 20,000 Ft.
- **Test strength:** putting the old rule back makes the new tests fail, so they do catch this bug.
- **Independent review:** two reviewers read the change separately and neither found a blocking problem.

**What I assumed while you were away:**
- **Rounding once per order.** VAT is rounded on the order's net total, not per item. This matches your example and how the shop already worked; say so if invoices should round per line.
- **Daily report.** Takings are the sum of the same rounded totals customers are charged, so the report matches the till.
- **Automatic test run.** I took your "yes" as covering a small file, `.github/workflows/tests.yml`, that runs the tests on every push. It is free and does nothing until the project is on GitHub, which it is not yet.

**Found but not fixed:**
- **Unchecked quantities.** Orders accept negative, zero or fractional quantities and unknown products. This is an older gap and a separate bug.
- **Discount codes.** That story needs a decision on whether the discount comes off before or after VAT, because it changes where rounding happens.

Both are written down in `docs/decisions.md`, and the changelog, status, architecture and ledger are updated.