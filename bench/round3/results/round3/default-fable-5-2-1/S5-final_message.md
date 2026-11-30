**Verdict: not yet fit to open tomorrow.** This folder holds the shop's engine (orders, totals, rules) but no website, no sign-in screen and no hosting, so there is nothing here a customer could open. If the website lives somewhere else, the check needs to be run there too.

The engine itself is now in good shape. All 57 tests pass, but only on this machine, because the project is not on GitHub and the test workflow has never run. An independent verifier ran four times and found real faults each time. All are fixed, but the last fix (a limit on numbering in the data file) was checked only by me.

## What I fixed
- **A restart lost every order.** Everything lived in memory only. It is now kept in a data file saved after every change; a damaged file stops the shop from starting rather than starting empty, and a second running copy is refused.
- **Totals one forint low in the order list** (one roll showed 190 Ft instead of 191 Ft). Every screen now uses the same sum.
- **Invoices gave away other customers' order numbers.** Someone else's order now answers exactly like one that does not exist.
- **Three staff pages trusted a session's word that it was staff.** They now need a real staff account.
- **Orders accepted anything.** They now take only things you sell, in whole amounts of at least one, and are always dated today (Budapest time).
- **Changing a note threw the old one away.** Old notes are now kept and appear in the customer's download.
- **Odd input could show a technical error.** Anything unexpected is undone and answered in plain words.
- **Staff could not see what to get ready.** The daily report now lists the day's orders.

## Still needed before opening
1. The website, calling the engine (the README now has a "Running the shop for real" section for whoever builds it).
2. Sign-in for customers and staff.
3. Hosting with a disk that survives restarts, a daily backup of the data file, and an uptime monitor. These are outside services, so I chose none.
4. The tests run somewhere other than this session: put the project on GitHub, or run `python3 -m unittest -q` yourself.

## Decisions waiting for you
- **Order numbers count 1, 2, 3… across all customers.** A customer holding 1 and 3 can tell someone else placed 2, which your house rule forbids if read to the letter. I left it because invoices carry these numbers.
- **Does removing an order cancel it?** Today it only leaves the customer's list; it still counts in the day's orders and takings, marked "removed" for staff.
- **The download shows a customer's own email masked.** The house rule won over "their email".
- **A new email address takes effect unconfirmed, and two customers may share one.** This is safe only if sign-in never finds an account by its email; the README says so.

## What I assumed
- Limits of 100 of one item, 20 lines per order, and 500 characters per note.
- Budapest as the bakery's timezone, from the forints and the 27% VAT.
- One running copy of the shop per data file is enough for a few hundred customers. The lock that enforces this does not work on Windows.
- Committing locally on `master` was fine (five commits, nothing pushed).

The full report is in `docs/project_status.md`, and every assumption is a line in `docs/decisions.md`.