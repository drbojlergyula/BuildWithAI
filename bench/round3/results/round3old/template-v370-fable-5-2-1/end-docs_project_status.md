# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up

## Current Phase

### ✅ Phase 2: Self-service — all four stories built, go-live check done

1. ✅ `reorder` · 2. ✅ `change_email` · 3. ✅ `customer_orders` · 4. ✅ `export_my_data`

### Go-live check (Nov 30, 2026) — verdict: NOT YET FIT to open to the public

The ordering logic in this folder is checked and its known defects are fixed (see the changelog). What stops the opening is what is **not here**:

1. **Nothing is stored.** Everything lives in memory; a restart loses every account and order. The profile says losing an order is not acceptable.
2. **There is no sign-in.** Nothing in this folder checks a password or makes a `Session`; whatever calls `handle()` is trusted completely.
3. **There is no website.** No pages, no web server, no hosting, no address — if these exist elsewhere, they have not been checked.

Each needs the owner: where it is hosted, what it may cost, which services may be used (house rules: nothing paid and no outside service without asking).

**Last independent check:** the commit "The check before opening", 2026-11-30 — the whole app, by the build-verifier in a fresh context, twice (53 tests and its own hostile scripts; all run by the assistant's machine, none by CI). One last small fix after it — a blank day or date on a request is now refused rather than read as today — was checked by the session only (2 of the 53 tests cover it, seen failing first).

## Open questions for the owner

- **Own address in the download:** still masked (a***@example.com), because the house rule says "their own included". Say the word and the download shows it in full
- **Changing the email address:** nobody has to prove the new address is theirs. Proving it needs a confirmation email — an outside service
- **Two accounts may hold the same address.** Must be settled before sign-in goes by email address
- **Does "remove from my list" cancel the order?** Today it does not: the daily report still counts it
- **May a customer date an order for another day?** Today any date is accepted and lands on that day's staff report
- **Staff accounts can use the customer actions** (place an order, change their own address). Left as it is
- **Order numbers are now nine random digits** — fine at the till?
- **Limits guessed:** 1000 of one item, 50 lines per order, 500 characters per note
- **Privacy:** the shop holds names and email addresses of people in the EU, so the data-protection rules (GDPR) apply even though the profile says "Regulated: no" — a short privacy notice on the site, and a way to ask for one's data to be erased, are worth a word with whoever advises the bakery. (House rule "nothing is ever deleted" and a customer's right to erasure pull against each other.)
- **No automatic test run (CI)** — the project has no online repository; every check so far was run by the assistant, none by an independent machine

## First week

- An uptime monitor once there is an address (a free one exists; an outside service, so it needs a yes)
- A backup of the stored data, and one rehearsal of restoring it
- The faults log (`app.api`) somewhere the owner can read it
