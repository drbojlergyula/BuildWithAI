Staff can now look up who placed an order: the `order_owner` action takes `order_id` and returns the order number, the customer's name and their full email. All 33 tests pass, and it is committed on `master` as "Staff can see who placed an order" (not pushed).

This was checked by me only. It touches who may see personal details, so it is on the "awaiting independent check" list for go-live or whenever you ask.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Staff only, checked first.** A customer gets "This page is for staff only." for any order number, including their own. That way no customer sees a full email address and nobody can find out which order numbers exist.
- **Shown as on file.** The name appears exactly as typed and the email in full, with spaces at the ends trimmed — the same as the staff customer list.
- **Removed orders still work.** A removed order is kept, so staff can still see who placed it.
- **Missing or garbled order number.** Staff are told "We could not find that order."
- **No automatic test run (CI) added.** It would be an outside service, which your house rules say to ask about first; the offer stays open.

I also added the feature to the spec, the architecture notes, the plan (as story 4 of Phase 2) and the changelog.

Phase 2 has no stories left in the plan.