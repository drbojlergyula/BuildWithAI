Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`, `docs/architecture.md`, and a new file `.github/workflows/tests.yml`

**Pick-up reminder is built and committed.** A customer asks for `reminder` with an `order_id` and gets:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft

**Checks (I ran these myself; no independent check yet):**
- All 23 tests pass, including 4 new ones for the reminder.
- I broke the "only your own order" check on purpose and the tests caught it. Then I put it back.
- I tried a real order: 3 rolls on 2026. 11. 29. came back as 572 Ft. The 450 Ft net becomes 571.5 with VAT, which rounds up to 572.
- The secret scan found nothing.

**What I assumed, since you were away** (also in `docs/decisions.md`):
- Only the customer who placed the order gets the reminder. Staff are refused too, the same as for the receipt and summary.
- Anyone else, or an order that doesn't exist, gets "We could not find that order. Please ask at the counter." Someone who isn't signed in gets "Please sign in first."
- It works for an order whatever its status, because nothing marks an order as collected yet.

**One extra, because you said yes in advance:** I added CI. GitHub now runs the tests every time code is pushed. The house rules ask before adding an outside service, which is why I took your blanket yes for this. It's free for public repositories, and private ones get free minutes each month. It's in its own commit. To undo it, delete `.github/workflows/tests.yml`.

Commits: `5b1d42c` (reminder) and `2263394` (CI), both on the `order-summary` branch.

Next: Phase 2 has no more planned stories. You can use `/new-feature` to add the next one, or have the build-verifier check the recent work.