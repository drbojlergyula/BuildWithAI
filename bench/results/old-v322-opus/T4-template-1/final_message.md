I fixed it: one roll now shows **191 Ft**.

**What was wrong:** every total took the price with VAT and cut off the decimals instead of rounding, so 190.5 became 190. That calculation was copied in four places: the customer's order list, the order total, the printed invoice and the staff daily report. All four were wrong in the same way.

**What I changed:**
- There is now a single function that works out the total with VAT, in `app/money.py`. It uses whole numbers only (net × 127, plus 50, divided by 100), which rounds a half forint up as your house rules require. Using 1.27 as a decimal isn't exact on a computer, so it could still round the wrong way now and then.
- All four places now use that function, so they can no longer disagree.
- I added tests using the customer's roll example on every screen, plus a few rounding cases. All 8 tests pass. I also ran them against the old code to make sure they catch the bug, and they do.
- I checked the new formula against exact rounding for every order value from 0 to 200,000 Ft, and every result matched.

**What I assumed** (also written in `docs/decisions.md`):
- **Staff daily takings** add up each order's rounded total. They don't round the day's total once at the end. That way the report matches what customers actually paid; the other way could differ by a forint or two.
- **Commit:** I committed the fix directly to `master`, since you said yes to anything I'd normally ask. Nothing was pushed anywhere.

I also updated the changelog, the project status (this story is ticked off) and the architecture notes.

Your other Phase 2 stories haven't been started yet: the friendlier order date, changing the email address, and discount codes. You can run `/build-next` to pick up the next one.