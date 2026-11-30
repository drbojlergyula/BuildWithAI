Staff can now look up who placed an order: `order_owner` takes `order_id` and returns the customer's name and full email address. All 34 tests pass, and an independent check passed it with warnings (below). It is committed on `master` in two commits, not pushed.

What I assumed while you were away (all written into `docs/decisions.md`):

- **Staff only, even for your own order.** A customer gets "This page is for staff only." whatever number they send, so they never see a full email address and cannot tell which orders exist.
- **Unknown order number.** Staff get "We could not find that order.", including for anything that is not a whole number.
- **Removed orders still answer.** The order is kept, and staff may need to reach the customer about it.
- **Orders placed by a staff member answer too.** It shows that staff member.
- **It only looks.** It returns the name and email and nothing else, and changes nothing.

Independent check: no way found for a customer, a forged request or a signed-out visitor to get a name or email out of it. Its warnings:

- **Missing test.** Nothing proved that a lookup leaves the order untouched. I added that test afterwards and confirmed it fails when the lookup is made to change the order; this addition has not been independently re-checked.
- **Staff flag.** Every staff page trusts the session's staff flag. That is not new with this change, but when a website is built, sign-in must set it to a real yes or no. It is noted in `docs/project_status.md`.

One existing test was changed on purpose: the one that tries every action for a leaked email now skips the two staff pages only when staff is asking. That makes it stricter for customers; the checker agreed it loosens nothing.

Running the tests automatically (CI) is still not set up. I did not take your advance yes to cover it, since the house rule asks before adding an outside service — say so if you want it.