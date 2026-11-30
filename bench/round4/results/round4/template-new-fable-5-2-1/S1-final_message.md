The order summary is built and saved: a signed-in customer can call `order_summary` with an `order_id` and gets back one line of text.

For an order of 3 rolls and 1 cake placed today it returns:

> Order from 30 November 2026: 3 x roll, 1 x cake. Total with VAT: 1702 Ft

I checked it myself by running it and the tests (8 pass, and the new test fails as it should when I remove the "is this your order?" check). No independent check has run; that comes at go-live or when you ask.

What I assumed while you were away, all written down in `docs/decisions.md`:

- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same as the invoice.
- **Date format:** written in words ("3 March 2026"), since it is read on a phone. The order list keeps its `2026-03-03` form.
- **Total:** today's prices with 27% VAT, in whole forints, the same as the order list and invoice. Discount codes are ignored, because nothing in the shop applies them yet.
- **Automatic test runs:** I did not set these up. The project has no online home yet, so I could not tell where they would run. The offer stands for when it has one.

The change is committed on `master` and nothing was pushed. The spec, architecture, status and changelog are updated to match.

Nothing else is in the plan for Phase 2 yet.