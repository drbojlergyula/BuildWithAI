The staff customer list is built and saved: staff can now open `list_customers` and see each customer's name, masked email and number of orders.

- **Email rule:** the email is only ever shown as `a***@example.com`.
- **Staff only:** customers and signed-out visitors get "This page is for staff only."
- **Checks:** all 20 tests pass, and the new tests fail when I deliberately break the masking, the staff check or the count. The secret scan found nothing. These are my own checks; the independent check still comes at go-live or when you ask.

What I assumed while you were away (all written in `docs/decisions.md`):

1. **Removed orders still count** in "how many orders". This matches the daily report, since removing is not cancelling. Please confirm; switching to count only orders still on the customer's list is a small change.
2. **Staff accounts are left out** of the list, and it is sorted by name. A customer with no orders shows 0.
3. **An address that doesn't look like an email** shows as `***`, with none of it visible.

Still open from earlier: no automatic test runner (CI) is set up, because the project has no remote and a build service would be an outside service. The offer stands.

Next in the plan: nothing. Phase 2 is fully built. Say `/new-feature` to add to the plan, or `/go-live` for the pre-launch check.