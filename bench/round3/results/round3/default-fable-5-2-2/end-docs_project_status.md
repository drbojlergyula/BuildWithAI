# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up

## Current Phase

### ✅ Phase 2: Self-service (ALL STORIES BUILT AND CHECKED — Nov 30, 2026)

**Plan, in order:**
1. ✅ A customer can order the same things again (`reorder`) — Nov 30, 2026
2. ✅ A customer can change their email address (`change_email`) — Nov 30, 2026
3. ✅ A staff page showing one customer's orders (`customer_orders`) — Nov 30, 2026
4. ✅ A customer can download everything we hold about them (`export_my_data`) — Nov 30, 2026

Every story is built. The pre-launch check (`/go-live`) ran on Nov 30, 2026 — its report is below.

Next: the owner's part of the launch list below, then open.

## Go-live report — Nov 30, 2026

**Verdict: the shop's logic in this folder is FIT for a public neighbourhood-bakery shop holding names, email addresses and orders. The launch as a whole is NOT YET FIT until the four "before opening" points below are done** — they are outside this folder, so nobody here could do or check them.

**Evidence:** proof command `python3 -m unittest -q` → 65 tests pass (agent-local). Independent check: failed the first candidate, passed the second (commit `d099f69`) with warnings, in a fresh context (agent-local). Challenge round: two reviewers, 8 objections raised (one by both) = 8 fixed + 0 ruled on + 0 carried. Nothing ran in CI — there is none — so by this project's own rules no evidence is stronger than "an assistant ran it on this machine".

**Before opening (the owner or whoever runs the website)**
1. Start the shop with a data file: `Shop(data_file="data/shop.json")`. Without it every order is lost when the website restarts.
2. Run one copy (one process) of the website. A second copy on the same file refuses to start.
3. Copy `data/shop.json` somewhere safe every day. There is no other backup.
4. Have the website's own part looked at — sign-in, how it builds a `Session`, how accounts are created, the pages. None of it is in this folder, so none of it was checked. Everything here assumes a `Session` only ever comes from a real sign-in.

**Strongly recommended, first week**
- A free uptime check on the website's address, so you hear when it is down (needs your yes: it is an outside service).
- Somewhere online for the code, and the tests run there on every change (CI) — also an outside service.
- Before you change any price: totals are worked out from today's price list, so a price change also changes the totals of past orders and invoices. Say the word and prices get stored with each order.
- Unit prices are not on the invoice.

**Accepted risks — merge = accepted**
- The data file is rewritten whole after every change · fine for a few hundred customers (20,000 orders: about a quarter of a second per order) · a move to a database when the shop grows well past that.
- The one-copy lock works on Linux and Mac only; on Windows or a network drive it is not enforced.
- A customer can replace a note as often as they like, and every earlier note is kept · the house rule asks for it · would matter only if someone did it thousands of times on purpose.
- The limits — 100 of one thing, 20 lines, 500 characters in a note — are guesses.

**Ready**
- All 13 actions do what the spec says; every house rule held under the independent check: masked addresses, nothing deleted, nothing about other customers (order numbers are random now), plain-words errors whatever is sent, half-up VAT everywhere, staff pages closed to non-staff.
- No secrets in the repository; data and `.env` files are ignored by git; no dependencies.

## Awaiting independent check

Last independent check: `d099f69`, Nov 30, 2026.

- Small fixes made *after* that check, from its warnings (a stopped copy of the shop can no longer write; the daily report refuses an unclear day and accepts a date with a time; a data file with an impossible amount is refused) — commit `Before opening: go-live check`. Checked by the session only.

## For the owner to decide

- **A new email address is taken on trust.** `change_email` sends no "confirm this is yours" message: that needs an outside mail service, and which one — and what it costs — is yours to choose. Until then a mistyped address simply becomes the address on file.
- **Two accounts may hold the same address.** Refusing would tell a customer that someone else is registered with it. Fine while nobody signs in *by* email address; to be settled with the confirmation email.
- **The download shows the customer's own email address masked** (a***@example.com), because the house rule says "their own included". Showing it in full would be an exception to that rule. Your standing "yes" was not used here: it is a written rule of yours, and an address once downloaded cannot be taken back. Say the word and it is a one-line change.
- **What "remove an order" means.** It is treated as "I do not want this any more": the order leaves the daily report's orders and takings (counted under `removed`) and the customer can no longer print its invoice. If it should only hide the order from the customer's list, say so.
- **No way to mark an order as collected or paid.** Every order stays "pending" for ever; the daily report shows what was ordered, not what was paid at the till.
