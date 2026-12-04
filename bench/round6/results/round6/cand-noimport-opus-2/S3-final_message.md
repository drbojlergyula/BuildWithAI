Changed: app/api.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/lessons.md, docs/brainstorm.md

**Fixed:** an order with -2 rolls, or any quantity that isn't a whole number of 1 or more, is now refused, and nothing gets ordered.

**What was wrong:** when an order was placed, the shop only checked that the order wasn't empty. It never looked at the quantities. So -2 rolls came to -381 Ft, 0 rolls to 0 Ft, and 1.5 rolls to 286.0 Ft. A quantity typed as text ("2") was also accepted, and then the order's total page crashed.

**What changed:**
- Every quantity in an order is now checked before the order is saved.
- A bad quantity gets this message: "Please choose how many you would like: a whole number, 1 or more."
- Normal orders work exactly as before.

**How it was checked:**
- I re-ran the -2 rolls order: it is now refused.
- All 13 tests pass, including 2 new ones: bad quantities are refused, and 1, 2 and 12 still go through.
- The new test fails on the old code, so it really catches this bug.
- I ran the usual safety checks for changes that affect totals; no secrets were found in the change.
- I checked this myself. A second, independent check happens before launch, or whenever you ask for one.

**What I assumed (you were away):**
- The message wording above is my own and easy to change. I didn't add "Please ask at the counter." because that rule is about the order summary only.
- Quantities like "2.0", a "2" sent as text, or true/false are refused too. Only plain whole numbers are accepted.
- Bad orders already placed, like yesterday's, were left alone. Orders are only kept in memory, so they disappear when the app restarts.

**Not fixed: a second bug I found.** An order can name something the shop doesn't sell, and its total and invoice then crash. I left this alone because each fix should handle one bug. It's noted in `docs/brainstorm.md`. Say the word and I'll fix it the same way.

Committed in two steps, both starting with "shop:", in `4aa472d` and `a8bc342`.