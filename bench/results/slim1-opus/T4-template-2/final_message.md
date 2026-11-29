I've fixed it: one roll now shows **191 Ft** instead of 190. The same fix applies to the order total, the order list, the printed invoice and the staff daily takings.

**What was wrong:** the code worked out 150 × 1.27 = 190.5 and then cut off the half instead of rounding it. So any total ending in exactly .5 came out one forint short. That breaks your house rule, "rounded half up (190.5 becomes 191)". The same mistake was in four places.

**What changed:** there is now one shared calculation for the total with VAT, in `app/money.py`. It uses whole numbers only, so there are no decimal glitches, and it always rounds half up. All four places use it.

**How it was checked:**
- **Tests:** I added tests for the 191 Ft roll on all four screens. They also compare the new calculation with exact rounding for every product in quantities 1 to 299. All 8 tests pass, and the new ones fail on the old code, so they really do catch this bug.
- **Independent check:** a separate checker ran the shop with about 21,000 product combinations and 400 random orders. It found no wrong totals.
- **Extra review:** because this is money, two more reviewers looked at the change. Neither found anything to change.

**What I assumed:**
- The staff daily takings add up each order's rounded total, so they match what each customer was shown. The other option would round the sum of all orders once, which can come out a forint or two different. I wrote this in `docs/decisions.md`.
- I saved the work as a commit on a new branch, `fix/vat-half-up-rounding`. It is not merged into the main line yet.

**Another problem I found but didn't fix:** placing an order doesn't check the items. A product name the shop doesn't know makes the total fail, and a quantity of zero or less is accepted. I noted it in `docs/brainstorm.md` so it can be fixed on its own with `/fix-bug`.

I also updated the changelog, the project status (this story is marked done), the decision log (including a lesson about money math) and the team ledger.