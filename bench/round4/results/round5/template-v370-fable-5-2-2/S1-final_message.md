The `order_summary` action is built and saved (committed on `master`): a signed-in customer gives an `order_id` and gets back one line of text with the date, the items and the total.

For example: `Order from 2026-11-30: 1 x roll. Total with VAT: 191 Ft`

I ran it for real and the 8 tests pass, including two new ones. This is my own check; no independent verifier has looked at it.

What I assumed while you were away (each is written into `docs/decisions.md`):

- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same message as for an order that does not exist. Say so if staff should see summaries too.
- **How it looks:** one line, with the date written as in the order list (`2026-03-03`). Say so if you would rather have "3 March 2026".
- **The total:** includes 27% VAT, in whole forints rounded half up, worked out the same way as the invoice.
- **No automatic test run (CI):** the project's workflow says to offer one, but the project has no online home configured, so there is nowhere for it to run. I did not add it; the offer stands.

One thing I noticed in the existing code and left alone: an order can be placed with a product the shop does not sell, and after that the order list, total, invoice and this summary would all crash for it. That is worth a `/fix-bug`.

Next in the plan: nothing is planned yet — bring the next story when you are ready.