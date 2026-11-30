# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up

- ✅ **Phase 2 — Self-service** (Nov 30, 2026): order the same again, change your email address, the staff page for one customer, download everything we hold about you

## Current Phase

### 🚧 Phase 3: Opening to the public — NOT YET FIT (pre-launch check, Nov 30)

The shop's engine is in order and was checked independently. What is missing is everything around it: **this folder holds no website** — no pages, no sign-in screen, nothing a customer could open on a phone, and nowhere it is hosted. Until that exists and has been checked, there is nothing here to open tomorrow.

**Plan, in order:**
1. ⬜ The website itself: pages for customers and staff, calling the actions in `app/api.py` (README, "Running the shop for real")
2. ⬜ Sign-in — how customers and staff prove who they are (passwords or sign-in links are a decision for you; sending email needs an outside service, which the house rules reserve for you)
3. ⬜ Hosting, with the data file on a disk that survives restarts, a daily backup of `data/shop.json`, and a free "is it up?" monitor (each is an outside service: your yes needed, none chosen yet)
4. ⬜ `/go-live` again, on the whole thing

If the website already exists somewhere else, point the next session at it and run `/go-live` there — this check could only see this folder.

## Go-Live Report — Corner Bakery online orders (Nov 30, 2026)

**Verdict: NOT YET FIT** for a public website holding customers' personal data — there is no website, sign-in or hosting in this folder to launch. The engine underneath is fit for that use, with the open points below.

**Evidence:** proof command `python3 -m unittest -q` — 57 tests pass (33 before tonight); secret scan clean (and shown to catch a planted key); standard library only. All of it **agent-local**: nothing ran in CI, because the project is not on GitHub and the test workflow has never run. The independent verifier ran four times in fresh contexts; each of the first three found real faults, all fixed. **The fix for the fourth pass's one finding (a hand-made data file with absurdly large numbering) was checked by the building session only.**

**Fixed tonight (were blockers)**
- A restart lost every order: everything lived in memory only. Now kept in a data file, saved after every change; a change that cannot be saved is refused and undone; a damaged file stops the start instead of starting empty; a second running copy is refused
- The order list showed totals one forint low (190 instead of 191 Ft for one roll) — house rule on totals
- An invoice request with someone else's order number gave away that the order exists — house rule
- Three staff pages trusted a session's word that it was staff
- Orders accepted things we do not sell, zero or negative amounts and any date; such an order then broke the totals and the daily report
- Changing a note threw the old note away — house rule: nothing a customer made is ever deleted
- Odd input could show a customer a technical error — house rule on plain words
- Staff could not see what to get ready: the daily report now lists the day's orders
- Orders are dated by the bakery's day (Budapest), not the computer's

**Still to do before opening (blockers)**
- The website, sign-in and hosting — the plan above
- Somewhere agent-independent to run the tests: put the project on GitHub (the workflow is ready) or run `python3 -m unittest -q` yourself and see "OK"

**Your decisions (I did not guess these)**
- **Order numbers count 1, 2, 3… across all customers.** A customer holding numbers 1 and 3 can tell somebody else placed number 2. Read to the letter, the house rule "not even whether an order number exists" forbids that. I left it: invoices carry these numbers, and gapless invoice numbering may matter more. Say the word and customers get numbers that give nothing away
- **Does removing an order cancel it?** Today it only takes it off the customer's list; staff still see it (marked "removed") and it still counts in the day's orders and takings
- **The download shows your own email address masked** — the house rule won over "their email". A one-word change if a download of your own data should show it in full
- **A new email address takes effect at once**, unconfirmed, and two customers may hold the same address. Safe only as long as sign-in never finds an account by its email — the README says so in bold for whoever builds the sign-in
- **The limits I picked:** 100 of one item and 20 lines per online order, notes of 500 characters

**Accepted risks at this size (merge = accepted)**
- One data file, one running copy, the whole file rewritten on every change — fine for a few hundred customers; a real database is the step after that
- The one-copy lock does not work on Windows; there it is only a rule in the README
- A data file edited by hand to hold numbering near a billion billion would stop new orders (refused and logged, nothing lost). Do not edit the file by hand
- No limit on how fast one customer can place orders; that belongs to the website
- The data file is not encrypted; whoever can read the server's disk can read names and email addresses

**Ready**
- All ten "Built" stories in the spec work, including the unhappy paths (verified by running, independently)
- Every house rule holds on every action: masking, nothing deleted, nothing learned about another customer through any answer, plain-word errors, totals identical on every screen
- No secrets in the repository; `data/` and `.env` are ignored
- README has "Running the shop for real" for whoever builds the website

**Challenge round:** two reviewers (data and safety · promise), each alone. 9 objections raised = 8 fixed + 1 for you to rule on (order numbers) + 0 notes carried. One fixed objection (the daily report) leaves a question with you: whether removed orders should count in the day's orders and takings. Honest limit: reviewers and builder are the same model family and share blind spots.

## Awaiting independent check

Last independent check: `2c7e9e1`, November 30, 2026 (verdict FAIL on one finding, fixed in the next commit).

- The numbering limit in the data file check (`app/storage.py`, `ID_LIMIT`) — commit `Pre-launch check: report, and a limit on numbering in the data file`
