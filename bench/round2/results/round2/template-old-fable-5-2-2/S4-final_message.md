The rule is changed: the staff customer list now shows each customer's full email address, and customers still see only the masked form (a***@example.com). All 23 tests pass (run by me here, not by an independent checker), and it is saved as a local save point; nothing was sent anywhere.

What the change touched:

- **House rules:** the email rule in `docs/house_rules.md` now says customers never see a full address, and staff may, on staff-only pages.
- **The customer list:** this was the only place an email is shown at all, so it is the only page that looks different. It is still staff only.
- **Safety default:** anyone not clearly signed in as staff gets the masked form. I checked this by temporarily switching off the staff-only check: a customer then got only masked addresses.
- **Tests:** the old "never shows a full email" test is replaced by ones that check staff see the full address and that no customer action shows one.
- **Docs:** the spec, architecture, status, changelog and decision log are updated. The two older decision lines are marked as superseded, not deleted.

What I assumed while you are away (all recorded in `docs/decisions.md`):

- **Their own address:** "customers never see anyone's full address" includes the customer's own. No customer page shows an email today, so nothing changed for customers.
- **Odd-shaped addresses:** staff see an email exactly as it is stored, even a malformed one, and a missing one shows as empty. Before, these showed as `***`; customers would still get `***`.
- **Where staff see them:** only on staff-only pages, which today means the customer list.

The three known problems listed in `docs/project_status.md` are untouched.