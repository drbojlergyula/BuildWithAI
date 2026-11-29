The rule change is in: the staff customer list now shows each customer's email address and name in full, exactly as typed, and everything a customer can see is still masked as before. All 40 tests pass (`python3 -m unittest -q`, run by me), and an independent checker running in a fresh context found no way for a customer to get a full address. The work is committed on the current branch (`add-order-note`), not pushed.

## What changed
- **House rule**: `docs/house_rules.md` now says a customer never sees a full email address, their own or anyone else's, and that staff may see full addresses.
- **Staff customer list**: it shows full emails and names instead of `a***@example.com`.
- **Customer pages**: nothing changed. Notes on the order list and names on invoices are still masked.
- **Tests**: the oddly typed address checks that used to run through the staff list now run through the customer pages. A new test tries every action as a customer and fails if any answer contains a full address. I broke the code four ways on purpose and the tests caught each one.
- **Docs**: README, spec, architecture, status, changelog and decision log all state the new rule.

## What I assumed while you were away
These are written in `docs/decisions.md` and `docs/project_status.md` for you to confirm.
- **Staff-only pages only**: "staff may see" applies to the staff customer list. The order list and invoice stay masked for everyone, so a staff member looking at their own order or invoice still sees `a***@example.com`.
- **Names on the staff list are unmasked too**: they were only masked in case someone used their email address as their name.
- **Notes**: staff still cannot see customers' order notes anywhere, so nothing changed there.
- **The single-address mask is kept**: no page uses it now, but the first customer page that shows an account's email will need it.

## Worth knowing
- **Sign-in matters more now**: the staff check on the customer list is the only thing between customers and everyone's email address, so the sign-in built for the real website needs to be solid.
- **An older bug, not fixed**: an order placed with a product the bakery does not sell, or with a date that is not a date, is accepted. The order list then crashes for that customer; with an unknown product the total and invoice crash too. It predates this change; I noted it in the status doc as a job for `/fix-bug`.
- **No automatic test runs yet**: the tests only run when someone runs them, so the evidence above is mine and the checker's, not from an automatic check on every save. The offer to add a free one stands.