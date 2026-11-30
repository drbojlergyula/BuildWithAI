The rule change is in: staff now see full email addresses on the customer list, and customers still see no email addresses at all. It is saved as one commit on `master`, with all 18 tests passing; this was checked by me only, and it is on the list awaiting an independent check.

What changed:

- **House rule** (`docs/house_rules.md`): now reads that a full email address is never shown to a customer — their own included — and that staff may see full addresses, on staff pages only.
- **Staff customer list**: shows `anna@example.com` instead of `a***@example.com`. It is still staff-only; a customer who tries to open it gets "This page is for staff only."
- **Customers**: nothing changed. No customer page shows an email today, and a new test asks every action as a customer, and as someone not signed in, and fails if any full address comes back.
- **Docs**: the spec, architecture, status, changelog and decision log all reflect the new rule; the old rule's lines in the decision log are marked superseded, not deleted.

I broke the code on purpose three ways (staff check off, email printed on the invoice, mask returning the full address) and the tests caught each one.

What I assumed, all recorded in `docs/decisions.md`:

1. "Customers never see anyone's full address" includes their own address, and includes people who are not signed in.
2. Only the customer list changes. The daily report still shows no addresses and staff accounts are still not listed.
3. Staff see each address exactly as stored, with spaces at the ends trimmed. A broken address is shown as it is so staff can spot it, and a missing one is shown empty (before, both showed `***`).
4. The masked form (`a***@example.com`) stays in the code as the only way to show an address on any future customer page or message, though nothing uses it right now.

I edited the house rules file myself and committed, both on your standing "yes".