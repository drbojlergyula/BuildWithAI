# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 30, 2026): `reorder`, `change_email`, `customer_orders`, `export_my_data`
- ✅ **Launch check and fixes** (Nov 30, 2026): every fault that was waiting in the earlier parts is fixed, plus six more found by an independent check — details in the [changelog](changelog.md)

## Current Phase

### 🚦 Go-live report — Corner Bakery online orders

**Verdict: NOT YET FIT to open to the public** — what is in this project behaves correctly now, but it is only the part that decides what happens to an order. It cannot yet keep an order, and it cannot tell who is who.

**Evidence:** 74 tests pass (`python3 -m unittest -q`); secret scan of the whole project clean (and shown to catch a planted key); an independent checker made about 18,700 hostile requests against the first round of fixes without a crash or a leaked address, and the six faults it did find were then fixed and tested. All of this was *run by the assistant* — nothing has run in CI yet, and nothing was witnessed by you.

### Blockers — must be true before real customers use it

1. **Nothing is saved.** Orders and accounts live only in the program's memory. A restart, a crash or an update loses every order and every customer. Your own rule is "losing a customer's order is not acceptable". *Action:* save to a database file (SQLite comes with Python — no new dependency, no cost) and take a daily copy. This is a real piece of building with its own tests, not a patch; I did not start it the night before opening without you. It was your 10 November decision ("a database comes later") — later is now.
2. **There is no sign-in and no website in this project.** Nothing here creates an account, checks a password or shows a page; the code trusts whatever hands it a "this is customer 12" session. If a website and sign-in exist somewhere else, they have not been checked by anyone here and they are where the risk now sits. *Action:* tell me where they are, or decide how customers sign in (it must not identify a customer by email alone — two customers may share an address).
3. **No way to notice the shop is down, and nowhere chosen to run it.** *Action:* once hosting is picked, add a free uptime check. Picking hosting is an outside service — your call.

**If you must take orders tomorrow:** take them at the counter or by phone as today, and open the website when 1 and 2 are done. Opening as it stands risks losing a morning's orders at the first restart.

### Strongly recommended — first week

- **Put the project on GitHub (or tell me where it lives)** so the tests run by themselves on every change; the file for it is already here
- **A privacy notice** saying what you keep (names, addresses, orders — and that removed orders and old addresses are kept). You hold personal data of customers in Hungary, so the EU rules (GDPR) apply. The "nothing is ever deleted" rule will one day meet a customer asking to be erased: decide what you will answer. Worth half an hour with whoever does your accounts or legal paperwork — I can check mechanics, not law
- **Confirm a new email address** before using it (needs an email service — your call)

### Accepted risks — true today, fine at this size, yours to overrule

- **A customer's own download shows their address masked** (house rule). Under GDPR they are entitled to see it in full — say the word and it is one line plus a change to the house rule
- **Removed orders are not counted in the day's takings** — "removed" is read as "cancelled". If customers remove orders they already paid for, the takings read low; the report shows how many were removed
- **Order limits are guesses:** 1–100 of each thing, 50 lines, notes up to 500 letters. Two numbers to change
- **Order numbers are eight random digits** (e.g. 48213907) — longer to read out than "order 12", but 1, 2, 3… told customers about each other
- **Nothing limits how fast someone can send orders** — that belongs to the website/hosting layer that is not here yet
- **Only plain, unaccented email addresses are accepted**; two customers may share one address
- **Staff cannot see a customer's earlier addresses or earlier notes** on any page yet — they are kept, and the customer's own download lists them
- **Staff cannot place, change or cancel an order for a customer**

### Ready

- Placing, listing, reordering, removing, notes, totals, invoices, email change, data download, staff report, customer list and customer page — all specified behaviour verified by running it
- No customer can see or touch another customer's orders, or learn that they exist; no customer sees a full address, even with a session wrongly marked staff
- Totals: 27% VAT, whole forints, rounded half up, the same on every page
- Every answer is plain words, whatever is sent
- No secrets in the project; no dependencies; no costs

## What I assumed while you were away

Each is one line in [decisions.md](decisions.md) and small to change: the order limits; orders always dated the day they are placed; removed = not counted in takings; random eight-digit order numbers; replaced notes kept and shown in the download; the staff lists now give the customer's number; a GitHub test file added (does nothing until the project is on GitHub; delete `.github/` to undo); the email in the download left masked.

## Awaiting independent check

- Nothing built so far. (The first round of launch fixes was independently attacked; the second-round fixes for what that attack found were tested by the assistant only.)
