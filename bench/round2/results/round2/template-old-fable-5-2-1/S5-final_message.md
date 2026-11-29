Staff can now look up who placed an order: the `order_owner` action takes `order_id` and returns the customer's name and full email address. It is saved as a commit on the current branch (`add-order-note`), not pushed.

All 47 tests pass (`python3 -m unittest -q`), and a separate checker that did not write the code tried to break it and found no leak or crash. Those checks were run by me and the checker; nothing runs the tests automatically yet.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Staff only, no exceptions:** a customer is refused even for their own order, because the answer contains a full email address and your house rule says a customer never sees one.
- **No hints about order numbers:** a customer gets the same "This page is for staff only." whether the order number is real or made up.
- **Removed orders still work:** staff can see who placed an order the customer took off their list, since those orders are kept and still count in the daily report.
- **Name and email only:** shown exactly as typed, nothing else about the order or the customer.
- **Staff members' own orders:** if a staff account placed the order, the lookup shows that staff member's name and email.

One thing the checker found, which I did not change because it is older than this feature and the same on all three staff pages: the staff pages trust whatever the sign-in record says about "is staff", and anything non-empty counts as yes. It is harmless today because there is no website sign-in yet, but whoever builds it should make that a strict yes or no. I added this to `docs/project_status.md`.

The spec, architecture, changelog and status docs are updated to match.