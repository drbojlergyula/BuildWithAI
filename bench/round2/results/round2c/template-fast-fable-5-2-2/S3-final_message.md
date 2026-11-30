The staff customer list is built and committed (`a4eb544`): staff can call `list_customers` and see each customer's name, masked email (`a***@example.com`) and order count, and anyone else is told "This page is for staff only."

All 25 tests pass (`python3 -m unittest -q`), and the new tests fail when I deliberately break the masking or the staff check. This was checked by me only; it is on the "awaiting independent check" list with the other two stories.

What I assumed while you were away (all in `docs/decisions.md`):

- **Who is listed:** customers only, no staff accounts, in name order.
- **Order count:** includes orders the customer removed from their own list, since those are kept.
- **Odd email addresses:** one that is not a proper address (no @, or nothing either side of it) shows as `***` only.
- **Email typed as a name:** if a customer typed their email into the name box, the list masks it there too.

One thing I noticed and did not change: the printed invoice shows the customer's name as typed, so a customer who used their email as their name would see it in full on their own invoice. That is outside this story, and changing what an invoice prints is your call.

The offer of an automatic test run on every save (CI) is still open; I did not add it because it brings in an outside service.

Next in the plan: nothing — all three Phase 2 stories are done. The sensible next step is the independent check over the three waiting stories — just ask for it, or run `/go-live` when you want to launch.