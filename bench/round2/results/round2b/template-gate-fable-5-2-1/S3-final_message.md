The staff customer list (`list_customers`) is built and committed, which finishes Phase 2. Staff see each customer's name, masked email (`a***@example.com`) and number of orders; customers get "This page is for staff only."

The independent check of the whole phase failed the first time, on two points, both now fixed:
- **Email leaking through a name:** if a customer's name contained their email address, staff saw it in full. Names are now masked on the staff list and on the invoice.
- **Crash on an odd order number:** a list or text sent as the order number broke notes, removal, totals and invoices instead of giving a plain message. Anything that is not a whole number now answers "We could not find that order."

The re-check passed with warnings. After it I made two small hardenings that only I have checked: lookalike `@` signs are masked too, and a customer with no name no longer breaks the list. All 22 tests pass; there is still no CI, so nothing has been run outside this session and its verifier.

What I assumed while you were away (all in `docs/decisions.md`):
- **Removed orders don't count** in "how many orders", matching the daily report.
- **Staff accounts are left off** the list, and it is in name order.
- **No customer number is shown**, only name, email and order count.
- **An address that doesn't look like an email** is shown as `***`.
- **A lone `@` word in a name** (like "Twitter @bakery") shows as `***` for that word.

Still open for you:
- Notes still show an email address exactly as the customer typed it, per the earlier decision. Say so if notes should be masked too.
- A note made only of an invisible character is accepted.
- Nothing can be checked in a browser until there is a website.
- CI is still not set up, because the project has no home to run it on; the offer stands once it does.

Next in the plan: nothing — Phase 2 was the last planned item. Say `/new-feature` to add the next thing.