The bug is fixed: one roll now shows 191 Ft on the order page, the order list, the invoice and the staff daily report.

**What was wrong:** the total with VAT was cut off at the decimal point instead of rounded, so 190.5 became 190. The same sum was written out in four places and all four did it. About every second order amount was one forint low.

**What changed:** there is now one function in `app/money.py` that works out the total in whole numbers and rounds half up, and every screen uses it.

**How it was checked:**
- The tests (`python3 -m unittest -q`) pass, 8 of 8, including two new ones for the customer's exact case; those new tests fail on the old code.
- An independent verifier ran it and passed it, with the two warnings covered below (how takings add up, and negative quantities). It compared 4,096 different baskets against a reference calculation with no mismatches, and every total that changed had been wrong before.
- Two independent reviewers read the change and raised no objections.
- Nobody has looked at it in a browser; the checks go through the shop's actions, not the web pages.

**What I assumed while you were away** (all written in `docs/decisions.md`):
- **Daily takings:** the staff report still adds up each order's own rounded total, so two one-roll orders give 191 + 191 = 382, not 381. That matches what is charged at the till order by order.
- **Extra review:** I treated this as a money change and ran the verifier and the two reviewers, which the project rules ask for when money is involved.
- **Where it is saved:** on a new branch, `fix/vat-rounding`, not on `master`. Merge it when you are happy.

**Found along the way, not fixed:**
- Orders with a negative or fractional quantity (for example -1 roll or 1.5 rolls) are accepted. This was already so before the fix. It is a separate bug, so I listed it in `docs/project_status.md` as a suggested story.
- Nothing runs the tests automatically yet. I can add a small check that runs them on every push if you want it.

The changelog, status, architecture note and team ledger are updated.