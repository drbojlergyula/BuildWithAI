The `order_summary` action is built: a signed-in customer passes `order_id` and gets back `"text"` such as:

> Order from 3 March 2026: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft.

It is committed on a new local branch, `order-summary` (nothing pushed).

**What I assumed** (both are written in `docs/decisions.md`):
- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same rule as the invoice, and it does not reveal that someone else's order exists.
- **Wording:** the date is written out in English, items appear as in the order list, and the total is worked out the same way as the invoice (27% VAT, whole forints, rounded half up).

**Evidence** (all run by me in this session, not by CI):
- `python3 -m unittest -q` passes: 9 tests, 3 of them new.
- With the ownership check deliberately removed, the test for it failed, so that test really guards it; the check was then restored.
- The secret scan of the change found nothing, and the pattern was confirmed to catch a planted fake key.
- I did not run the separate `build-verifier` agent.

**Two things for you:**
- **Existing bug, not fixed:** `order_total` and `invoice` crash with a technical error if the website sends a malformed `order_id` (for example a list). The new action handles this. Guarding the lookup in `app/orders.py` would fix the other two.
- **No automatic test runs:** nothing runs the tests on each change yet. I did not add a workflow since it is outside this request; say the word and I will.

The spec, architecture, changelog and status docs are updated to match.