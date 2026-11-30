The order summary is built: a signed-in customer calls `order_summary` with an `order_id` and gets back one sentence in `text`, for example:

> Your order of 3 March 2026: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft.

The total includes 27% VAT and is rounded half up, as the house rules require (2222.5 becomes 2223 in that example).

**What I assumed** (both are written in `docs/decisions.md`):
- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same rule the invoice and order total already follow. If staff should be able to see summaries, that is a small change.
- **Date wording:** written out ("3 March 2026") rather than the "2026-03-03" style the order list uses, because it reads better on a phone.

**Checks I ran myself** (nothing automated runs them):
- `python3 -m unittest -q` passes, 8 tests, two of them new.
- With the ownership check deliberately removed, the new privacy test fails, so it does catch another customer seeing the order. I then restored the check.
- A secret scan of the change found nothing.

**Where it is:** saved as one commit on a new branch, `order-summary`, not on `master`. The spec, architecture, changelog and status docs are updated in the same commit.

**Not done:** I did not set up automatic test runs (CI). The repository has no remote to run them on, so there was nothing to attach it to.