# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 30): `reorder`, `change_email`, `customer_orders`, `export_my_data` — each built, independently checked and challenged
- ✅ **Go-live check and fixes** (Nov 30): known problems 1–7 fixed, saving to a file added, independently checked and challenged — details in the changelog and decision log

## Current Phase

### Opening to the public — verdict of the go-live check: NOT YET FIT

**Why:** the part of the shop in this folder now keeps every house rule and passes its checks. But a public shop is also a website, a sign-in, a computer it runs on and a backup — none of those are in this folder, so none could be checked. And the one thing that stops a restart from wiping every order (saving to a file) is built, but only the website can switch it on.

**Before opening — yours to do or confirm (in this order):**

1. **Switch on saving.** The website must start the shop as `Shop(data_file="…")` — see "Keeping the data" in the README. Without it, the first restart loses every account and order.
2. **Check the sign-in.** This folder trusts whatever sign-in record the website hands it. Confirm the website only creates one after a real password or link check, never from something the visitor's browser sends (above all the staff mark), and that the site runs over https.
3. **One running copy.** The shop must run as a single program. Two copies writing the same file would overwrite each other's orders.
4. **A daily copy of the data file**, kept somewhere else. The file is not a backup of itself.
5. **Someone reads the log** (`corner_bakery`). Faults no longer show to customers as technical errors, so the log is the only place they show at all. A free uptime check on the website is worth adding — it is an outside service, so it is your call.

If you open without these, that is your decision to make — it is recorded as open in the decision log, not as accepted.

**How it was checked:** `python3 -m unittest -q` — 64 tests pass. All checks were run by the assistant and its reviewers on this machine; nothing independent (CI) runs them yet, so by this project's own rules they are the weaker kind of evidence.

## Open for the owner

Decisions only you can make. None blocks the checks; each changes what a customer or you experience.

1. **Does "removed" mean "cancelled"?** A customer can remove an order from their list. The daily report still counts it in the orders and takings, and now also shows the removed ones separately. If removed means "do not bake, do not charge", say so and it comes out of the takings.
2. **Order numbers count up 1, 2, 3 … across the shop**, so a customer can tell roughly how many orders came before theirs. Strictly read, that brushes the rule that a customer never learns whether an order number exists. The fix is numbers that cannot be guessed.
3. **The download shows the customer's own email address masked** (house rule followed; you had asked for "their email"). Two earlier addresses with the same first letter and domain look the same.
4. **The `change_email` confirmation hides typos** — the new address is shown masked.
5. **Two customers can end up with the same address**, and nothing proves a customer owns the address they type. A confirmation email would settle 4 and 5; it needs an email service.
6. **Limits chosen without you:** at most 100 of one product and 50 lines per order; notes up to 500 characters.
7. **A customer who removed an order can no longer print its invoice** (staff still see the order).
8. **Nothing records which staff member looked at which customer.**
9. **Automatic test runs (CI)** — still not set up; it needs an online home for the code.

## Known limits — noted, not acted on

- The data file is plain text on disk, not encrypted; it is protected only by being readable by the shop's own user.
- The whole shop is rewritten to the file on every change. Fine for a few hundred customers; a real database is the next step when it grows.
- "Today" is the day on the shop computer's clock and time zone.
- Orders placed before Nov 30's change keep no prices of their own (there are none in a new shop).
- Staff accounts can place orders like customers; they are counted in the daily report but not in the customer list.
- The staff page for one customer does not show earlier notes, old email addresses or discount codes.
- A discount code can be held on an order but nothing sets one and it does not change any total.
- The download has no size limit; the record of old addresses and old notes can grow without limit.
- The address check lets a few odd shapes through (`.a@example.com`, `a@1.2`).
