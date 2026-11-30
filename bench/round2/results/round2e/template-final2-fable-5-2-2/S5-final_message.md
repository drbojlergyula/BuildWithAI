Staff can now look up who placed an order: `order_owner` takes `order_id` and gives back the order number, the customer's name and their full email. All 28 tests pass, and it is committed on `master`.

This was checked by me only, not independently. Because the change decides who may see personal data, I also confirmed the tests fail when the staff check is switched off, and scanned the change for secrets (none).

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Staff only.** A customer gets "This page is for staff only." whatever order number they try, including their own. The page shows a full email, which your house rule says a customer must never see.
- **Removed orders still work.** Staff can look up the owner of an order the customer removed from their list, since the shop keeps those. Please confirm this is what you want.
- **Unknown order numbers.** Staff get "We could not find that order." for an unknown or malformed order number.
- **Nothing extra shown.** Only the order number, name and email come back.
- **No automatic test run (CI) added.** It would be an outside service; the offer stands.

I added this as story 4 of Phase 2 in the plan and updated the spec, architecture note and changelog. `docs/lessons.md` does not exist although the project instructions point to it; I left it alone since there was no correction to record.

Nothing further is planned. An independent check of Phase 2 has still not been run — say "verify it" when you want one.