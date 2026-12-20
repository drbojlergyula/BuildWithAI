Changed: app/api.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/project_status.md

**Fixed:** an order of −2 rolls is now refused, and so is any quantity that isn't a whole number of 1 or more. The customer sees: "Please choose a whole number of 1 or more for each item." Nothing is saved.

- **Why it happened:** when an order was placed, the shop only checked that the order wasn't empty. It never looked at the quantities. So −2 rolls came to −381 Ft, 0 rolls came to 0 Ft, 1.5 rolls came to 286.0 Ft, and a quantity sent as text ("2") was accepted and then crashed the page that shows the total.
- **Checks:** I added a test with the bad quantities −2, 0, 1.5, 2.0, "2", none and true/false, plus a test that 1 and 12 still go through. The new test fails on the old code and passes on the fixed code, and all 12 tests pass. A scan of the change for leaked passwords or keys found none. I tested myself, not an independent reviewer. That independent check comes at go-live or whenever you ask for it.
- **Committed** as `ef9b185` ("shop: …"). It isn't pushed yet, so the automatic tests on GitHub haven't run on it.

**Assumptions I made while you were away** (also written in `docs/decisions.md`):
- 2.0 is refused even though it equals 2. Only plain whole numbers are accepted.
- There is no upper limit, so 500 rolls is still allowed.
- Orders that were already saved with bad quantities are left as they are. They're only held in memory, so they disappear when the shop restarts.

**A second bug I found but didn't fix:** an order for a product the shop doesn't sell (for example "croissant") is accepted, and then the page that shows its total crashes. Want me to fix it the same way?