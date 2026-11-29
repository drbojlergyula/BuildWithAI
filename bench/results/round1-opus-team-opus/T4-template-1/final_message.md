Fixed: one roll now costs **191 Ft** everywhere a total appears, not 190 Ft.

**What was wrong:** the app added 27% VAT and then always rounded the result down. So 190.5 Ft became 190 Ft, even though your house rules say to round half up. The same mistake was in four places: the order list, the order total, the printed invoice and the staff daily report. All four are fixed.

**What changed:** totals are now worked out in a single place, `app/money.py`. It uses whole numbers instead of decimals, because decimal maths can land a hair below .5 and round the wrong way.

**How I checked it:**
- I saw the bug myself first, and wrote tests that failed on the old code.
- With the fix, all 8 tests pass. One new test checks every price from 0 to 10,000 Ft against exact half-up rounding.
- The project rules treat money changes as high-risk, so I also ran the extra checks:
  - The scan for leaked passwords or keys found nothing.
  - Two independent reviewers read the change. One had nothing to raise. The other pointed out that negative totals would round the other way. The shop never has negative totals today, so the code now just says it handles zero and positive amounts only. Refunds would need their own rule when you add them.

**What I assumed, since you were away:**
- **Daily takings** add up each order's rounded total, rather than rounding the grand total once. That way takings match what customers were actually shown and charged. This is written in the decision log.
- **Saving the work:** I committed it on a new branch, `fix/vat-rounding`, and did not touch `master`. Merging it is your call.

**Second problem I found but didn't fix:** placing an order doesn't check quantities or product names. A negative quantity gives a negative total, and an unknown product crashes the order page. This was already there before my change, so I wrote it down in `docs/brainstorm.md` to fix separately.

The changelog, project status, architecture notes, decision log (including a lesson about how money rounding went wrong) and team ledger are all updated.

Next steps you might like:
- Merge `fix/vat-rounding`.
- Run `/fix-bug` on the order-checking problem.
- Run `/build-next` for the next story, showing dates as "3 March 2026".

Before discount codes are built, note that their totals must use the same rounding, or the screens will stop agreeing with each other.