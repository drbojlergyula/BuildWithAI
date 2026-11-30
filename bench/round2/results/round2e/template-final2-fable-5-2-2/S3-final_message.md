The staff customer list is built and saved: staff can now call `list_customers` and see each customer's name, masked email (like `a***@example.com`) and number of orders. Anyone who is not staff gets "This page is for staff only."

This was checked by the session only, not independently. All 20 tests pass, and I confirmed the tests fail if the masking or the staff-only check is broken. The secret scan of the change found nothing.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Removed orders count:** the order count includes orders a customer removed from their own list, the same as the daily report. Please confirm this one.
- **Customers only:** staff accounts are not on the list.
- **Sorting and contents:** the list is sorted by name, A to Z, and shows only name, masked email and order count.
- **Odd emails:** an email that does not look like one is shown as `***` only, rather than as it is.
- **No automatic test run (CI):** I did not add one, despite your blanket yes. The project has no online home to run it, and it would be an outside service. The offer stands.

Next in the plan: nothing — all three Phase 2 stories are done. The sensible next step is an independent check of Phase 2 (say "verify it"), or `/new-feature` to add more to the plan.