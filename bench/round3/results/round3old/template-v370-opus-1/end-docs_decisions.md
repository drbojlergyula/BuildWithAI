# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Go-live (assumed, owner away): NOT YET FIT for a public launch while everything is kept in memory — a restart loses every order and account, and the profile says losing an order is not acceptable. Not changed tonight: "a database comes later" is the owner's decision (2026-11-10); the fix (SQLite, standard library, no new dependency) is the first item for the owner to say yes to
- 2026-11-30 — Go-live (assumed, owner away): the website layer and sign-in are not in this repository; the launch check covers `app/` only. Whoever runs the website must confirm it turns `session` into a real signed-in person and never shows a Python error page
- 2026-11-30 — Go-live (assumed, owner away): a CI workflow (`.github/workflows/tests.yml`, GitHub Actions, free tier) runs the proof command on every push — owner said yes in advance to anything needing a yes; it does nothing until the repository is pushed to GitHub, which has no remote yet
- 2026-11-30 — Go-live (assumed, owner away): the data download now also holds earlier email addresses (masked for customers), earlier notes and discount codes — its heading says "everything we hold", and the open question was answered yes
- 2026-11-30 — Go-live (assumed, owner away): changing a note keeps the earlier one (`Order.previous_notes`), like earlier emails — "nothing a customer made is ever deleted". An empty note is refused instead of wiping the note; notes are text, at most 500 letters
- 2026-11-30 — Go-live (assumed, owner away): a removed order answers "We could not find that order." to `add_note` and `remove_order`, like `reorder` — it is gone from the customer's list. `order_total` and `invoice` still work on the customer's own removed order (their own data, nothing leaks)
- 2026-11-30 — Go-live (assumed, owner away): an order line must be a product on the price list and a whole number from 1 to 99; anything else is refused in plain words and nothing is stored. 99 is a guess at "more than any real visit" — owner to change if they take big catering orders
- 2026-11-30 — Go-live (assumed, owner away): `placed_on` must be a date; customers can still send any date, past included (tests and the daily report rely on it). Left open: whether customers may choose the date at all
- 2026-11-30 — Go-live (assumed, owner away): the staff daily report still counts removed orders in orders and takings — unchanged, since "removed from my list" may not mean "cancelled"; owner to decide

- 2026-11-30 — Data download (assumed, owner away): the email in the download is masked (a***@example.com) for customers and full for staff — the house rule says customers see every address masked, their own included. A download of personal data would normally show it in full; owner to confirm or change the house rule
- 2026-11-30 — Data download (assumed, owner away): only what the owner listed — name, email, every order with items and note (plus each order's number, date and status so the orders can be told apart). Earlier email addresses (`previous_emails`) and discount codes are held but not included; owner to say if "everything" should cover them
- 2026-11-30 — Data download (assumed, owner away): removed orders are included, marked "removed from your list" — we still hold them, and they are the customer's own
- 2026-11-30 — Data download (assumed, owner away): only ever the signed-in person's own account, any account id sent along is ignored; staff get their own data too; oldest order first; no totals (not asked for)
- 2026-11-30 — Data download (assumed, owner away): no CI workflow added yet — it would run on an outside service (house rule: ask first) and it is not part of this story; left on the go-live list

- 2026-11-30 — Customer orders (assumed, owner away): staff only; a customer asking gets "This page is for staff only." like every other staff page
- 2026-11-30 — Customer orders (assumed, owner away): a missing account and a staff account both get "We could not find that customer." — staff accounts are not customers, matching the staff customer list
- 2026-11-30 — Customer orders (assumed, owner away): the email is shown in full — the house rule lets staff see full addresses
- 2026-11-30 — Customer orders (assumed, owner away): removed orders are listed, marked "removed" — they are kept, not deleted, and staff need the whole history; customers still do not see them
- 2026-11-30 — Customer orders (assumed, owner away): oldest order first (by date, then order number); totals use the half-up whole-forint rule, not the order list's `round()` — the order list's bug is left for its own fix

- 2026-11-30 — Change email (assumed, owner away): the confirmation shows the address masked (a***@example.com) to customers and in full to staff changing their own — house rule on addresses
- 2026-11-30 — Change email (assumed, owner away): an address another account already uses is accepted, not refused — refusing would tell a customer that someone else uses that address; nothing signs in by email yet. Revisit if email becomes the sign-in name
- 2026-11-30 — Change email (assumed, owner away): the old address is kept in the account's `previous_emails`, never deleted — "nothing a customer made is ever deleted"
- 2026-11-30 — Change email (assumed, owner away): a light check only (something@something.something, no spaces, surrounding spaces trimmed); no confirmation email is sent — that would need an outside service
- 2026-11-30 — Change email (assumed, owner away): changes only the signed-in person's own account; any account id sent along is ignored
- 2026-11-30 — Reorder (assumed, owner away): only a customer's own orders can be reordered; someone else's, a removed or a missing order all get "We could not find that order." — no one learns whether an order number exists, and a removed order is gone from the customer's view
- 2026-11-30 — Reorder (assumed, owner away): the new order copies the items only; it is dated today and starts as pending, with no note and no discount code — the note and the code belonged to the old visit
- 2026-11-30 — Reorder (assumed, owner away): today's prices apply, since totals are always worked out from the current price list — no separate rule needed

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
