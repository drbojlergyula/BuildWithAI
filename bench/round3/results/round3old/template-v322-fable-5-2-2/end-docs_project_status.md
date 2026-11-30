# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 30, 2026): `reorder`, `change_email`, `customer_orders`, `export_my_data`
- ✅ **Launch check** (Nov 30, 2026): run with the owner away; everything it found that could be fixed inside this folder was fixed — list in [changelog.md](changelog.md), reasons in [decisions.md](decisions.md)

## Current Phase

### 🚦 Go live — verdict: NOT YET FIT to open, until the three points below are confirmed

**The part in this folder is in good shape.** It holds the rules of the shop and the data. Both house-rule breaks are fixed, nothing crashes on bad input, and orders now survive a restart.

**What I could not check, because it is not in this folder** — each one is a reason not to open until someone has looked:

1. **The website itself and the sign-in.** This folder has no web pages and no sign-in; it only answers once something else has decided who is signed in. If those exist elsewhere, they need their own check (passwords, a secure `https` address, and that names and notes are shown as plain text, never as web code). If they do not exist yet, there is nothing for the public to open tomorrow.
2. **Where it runs.** The shop must run as **one** copy, in a place where the `data/` folder is kept between restarts. Some hosting wipes files on every restart or runs several copies — on that kind of hosting the orders would still be lost.
3. **A copy of the data somewhere else.** Daily copies are kept, but on the same machine. If that machine is lost today, every customer and order is lost with it. Copy the `data/` folder somewhere else at least once a day.

**Strongly recommended in the first week**

- **Know when the shop is down.** Nothing tells you today. A free uptime checker does this; it is an outside service, so it is yours to choose and sign up for.
- **Put the code on GitHub** so the tests run by themselves on every change (the file for it is already here). Until then every check was run by the AI on this machine, which is the weakest kind of proof.
- **Confirm a changed email address** (next section).

## Decisions waiting for the owner

Built with the sensible default; say the word if you want it the other way.

**New from the launch check**
- **Online order limits:** at most 100 of one thing, 20 lines per order, notes up to 500 characters. The 100 counts the whole order, however the lines are split. The numbers are my guess.
- **An order can be dated from today up to 30 days ahead**, never in the past (before, anyone could add orders to an old day's takings report). The 30 is my guess — and it is still worth saying whether that day means "placed" or "to be collected".
- **A note that is changed or wiped is now kept** on the order and appears in the customer's data download as "Earlier note". Staff see only the current note.
- **Removed orders still count in the daily report and takings.** "Removed from my list" is not "cancelled" — the shop has no way to cancel an order yet. If customers will use "remove" to cancel, the report overstates the takings.
- **A removed order cannot be printed as an invoice any more** — for the customer it now behaves like a missing order everywhere. Staff still see it.
- **Addresses are not checked when an account is first created** (that page is not in this folder). A badly stored address is now harmless — the customer sees "(an address we could not read)" — but is worth refusing at sign-up.

**From `change_email`**
- **No confirmation message goes to the new address, and the password is not asked again.** A typing mistake, or someone using a phone left signed in, changes the address straight away. Your yes is noted; what is still needed is which email service, and an account with it.
- **Two accounts can end up with the same email address** — refusing would tell a customer that someone else has that address.

**From `export_my_data`**
- **The download shows the email address masked**, as the house rules say. If you want it in full there, the house rule needs your new wording first.
- **Earlier email addresses and removed orders are included**; **totals and prices are not**.
- **Staff can download their own data too**, with their address in full.

**From `customer_orders`**
- **Staff see removed orders and customers' notes**; the page shows the current email address only.
- **A staff member's own account cannot be opened with this page.** If staff also buy bread through the shop, say so.

## How it was checked

- `python3 -m unittest -q` — 68 tests pass. The new tests were also shown to fail when each fix is taken out again.
- Each fixed problem was shown both ways: present in the code before the launch check, gone after (run by the AI, on this machine).
- A second AI, which had not written the code and was told to break it, ran about 30,000 odd requests and a restart-and-compare under 8 threads: no privacy leak, no crash, no lost order. It found five real problems (the undo after a failed save, back-dated orders, the dodgeable 100 limit, a half-damaged data file, notes being overwritten) — all five are fixed and tested. **Those five fixes have not themselves been checked by a second pair of eyes.**
- Looked for passwords and keys in the code and its whole history: none found (the search was first shown to catch a planted key).
- **All of this is "run by the AI on this machine".** Nothing here was run by an independent service or watched by the owner.
