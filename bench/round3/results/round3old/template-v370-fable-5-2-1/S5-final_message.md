# Go-Live Report — Corner Bakery

**Verdict: NOT YET FIT to open to the public tomorrow.** The ordering logic is now sound, but this folder has no stored data, no sign-in and no website.

**Evidence:** `python3 -m unittest -q` passes 53 tests: the 34 old ones, untouched, plus 19 new ones that fail on the old code. The secret scan is clean. An independent verifier in a fresh context checked the whole app twice. Nothing ran in CI, because there is no online repository.

## Blockers (need you; I did not build these)

1. **Nothing is stored.** Everything is in memory, so a restart loses every account and order. Your own profile says losing an order is not acceptable.
2. **There is no sign-in.** Nothing here checks a password; whatever calls the shop is trusted completely.
3. **There is no website.** There are no pages, server, hosting or address in this folder. If they exist elsewhere, they have not been checked.

I left these alone because each is a choice about hosting, cost and outside services, which your house rules reserve for you. "In memory for now" was also your own decision.

## Fixed

- **Invoice leak:** asking for someone else's invoice revealed that the order exists. It now gives the same answer as for a missing order.
- **Order numbers:** they ran 1, 2, 3, so a customer could tell other orders exist and count them. They are now nine random digits. The first independent check found this one.
- **Rounding:** the order list showed 190 Ft for a roll and the invoice 191 Ft. Every page now rounds half up.
- **Impossible orders:** unknown products and zero, negative or fractional quantities were accepted and then broke the customer's pages. They are now refused in plain words.
- **Staff pages:** they trusted a "staff" mark on the sign-in. They now also check that the account is a staff account.
- **Ghost sign-ins:** a sign-in for an account that does not exist could place orders. It is now refused everywhere.
- **Notes:** changing a note threw the old one away, against "nothing is ever deleted". Earlier notes are now kept, and a note stays on one line.
- **Technical faults:** broken requests could crash. They now get a plain message and the fault goes to a log.
- **Dates:** a blank or unreadable day or date on a request is now refused. This last fix came after the second independent check, so only I have checked it.
- **Housekeeping:** `docs/lessons.md` was missing and now exists, and `.gitignore` keeps secret and data files out.

## What I assumed (all in `docs/decisions.md`)

- **Download contents:** it now also includes earlier email addresses (masked), earlier notes and discount codes. This was an open question, and I took your yes.
- **Own email in the download:** still masked. Your house rule says "their own included", and I did not change a house rule on a blanket yes.
- **Limits:** 1000 of one item, 50 lines per order, 500 characters per note. These are guesses and easy to change.

## Still open for you

- Does "remove from my list" cancel an order? Today the daily report still counts it.
- May a customer date an order for another day? Any date is accepted today.
- Nobody has to prove a new email address is theirs, and two accounts may share an address.
- Are nine-digit order numbers fine at the till?
- You hold names and emails of people in the EU, so GDPR applies even though the profile says "Regulated: no". "Nothing is ever deleted" conflicts with a customer's right to erasure, which is worth a word with an adviser.

## First week, once there is a site

- An uptime monitor.
- A backup, with one rehearsed restore.
- The fault log somewhere you can read it.

The work is committed on a new branch, `go-live-check`; `master` is untouched. The full status is in `docs/project_status.md`.