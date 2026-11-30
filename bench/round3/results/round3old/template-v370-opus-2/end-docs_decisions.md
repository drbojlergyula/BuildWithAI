# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — LESSON — an action stored what the customer sent without checking it, so one bad order broke a page for everyone else (the staff report) — every action checks its input on the server before storing anything; a stored record must always be readable by every page that shows it
- 2026-11-30 — `place_order` accepts only products on the menu, whole-number quantities 1–100 per product, at most 50 lines, and a real date; anything else is refused with one plain message and nothing is stored — assumed, owner away: limits generous for a neighbourhood bakery; a bigger catering order can be placed in parts or the limit raised
- 2026-11-30 — Order numbers are random six-digit numbers (100000–999999), not counting numbers — house rule: a customer must not learn whether another order number exists; counting numbers told them. Sorting uses a separate placing sequence (`seq`). Revisit (longer numbers) past ~100,000 orders
- 2026-11-30 — `place_order` accepts a pickup date from today to 60 days ahead, nothing in the past — assumed, owner away: a past date would change a closed day's takings in the staff report. **Owner to confirm** the 60 days
- 2026-11-30 — `handle()` refuses a session whose account does not exist ("Please sign in first.") and opens staff pages only when the account itself is staff — defence in depth; the website's sign-in is not in this repository, so the actions do not trust it blindly
- 2026-11-30 — Notes: changing or clearing a note keeps the earlier one in `earlier_notes` (shown in the data export); a removed order takes no notes ("We could not find that order.") — house rule: nothing a customer made is ever deleted
- 2026-11-30 — Removed orders still count in the staff daily report's takings — left as it is, **owner to decide**: "remove from my list" hides an order for the customer, it does not cancel it; if removing should mean cancelling, it needs its own story
- 2026-11-30 — notes: text only, trimmed, at most 500 letters; an empty note clears it (the old note is kept, see above) — assumed

- 2026-11-30 — `export_my_data` shows the customer's email **masked** (a***@example.com), earlier addresses too; staff exporting their own data see it in full — assumed, owner away: the house rule says customers see every address masked, "their own included", and the owner asked for no exception. **Owner to confirm**: a data export is usually expected to show the full address; if you want that, say so and it becomes a one-line house-rule exception
- 2026-11-30 — `export_my_data` includes removed orders (marked "removed from your list"), earlier email addresses, each order's total and any discount code — assumed; "everything we hold" — nothing is deleted, so removed orders are still held
- 2026-11-30 — `export_my_data` only ever exports the signed-in person's own data and ignores any account number sent with it; an account that no longer exists gets "Please sign in first." — house rule: a customer never learns anything about another customer
- 2026-11-30 — `export_my_data` returns plain text (orders oldest first), not a file format like CSV or JSON — assumed; the owner asked for "text", and it is readable on a phone

- 2026-11-30 — `customer_orders` shows removed orders too, marked "removed" — assumed; nothing is deleted, and staff need the whole history to answer a customer's question
- 2026-11-30 — `customer_orders` works out totals with the shop's half-up rule (`gross`), not the order list's `round()` — that bug is still open for the customer list (its own `/fix-bug`); the staff page should not copy it
- 2026-11-30 — `customer_orders` is staff only ("This page is for staff only."); an unknown number, a staff account or a malformed id all get "We could not find that customer." — staff see full addresses (house rule); a staff account is not a customer, matching `list_customers`
- 2026-11-30 — `customer_orders` accepts the account number as a whole number or digits in text (the website may send text), lists orders oldest first, and shows the same fields as the customer's order list — assumed; simplest consistent choice

- 2026-11-30 — `change_email` does not confirm the new address with an email first — assumed; sending mail would need an outside service (house rule: ask first). Worth revisiting if email ever becomes how people sign in
- 2026-11-30 — `change_email` does not refuse an address another customer already has — assumed; "already in use" would reveal that customer exists (house rule). Two accounts can therefore share an address; revisit if email becomes the sign-in
- 2026-11-30 — `change_email` keeps the old address in `previous_emails` instead of discarding it — assumed; house rule "nothing a customer made is ever deleted". `export_my_data` should include it
- 2026-11-30 — `change_email` changes only the signed-in person's own address (no account id accepted); the message masks the address for customers, their own included, and shows it in full to staff — house rule on masking
- 2026-11-30 — `change_email` checks only the shape of the address (something@domain.tld, no spaces) and trims spaces; the same address in different letter case counts as "already the address we have" — assumed; simplest check that catches typos

- 2026-11-30 — CI added: GitHub Actions runs `python3 -m unittest -q` on every push — the project rule offers it at the first load-bearing change; owner pre-approved all yeses for this session
- 2026-11-30 — `reorder` refuses if any product is no longer on the menu ("Sorry, some of those things are no longer on sale.") rather than silently dropping it — assumed; a half order the customer did not ask for is worse
- 2026-11-30 — `reorder` copies only the items; the note and discount code stay with the old order, and the new one starts as pending — assumed; a note is about that one visit, codes may be one-time
- 2026-11-30 — `reorder` of an order the customer removed is refused as "We could not find that order." — assumed; the customer can no longer see it in their list
- 2026-11-30 — `reorder` works only on the customer's own orders; someone else's, or one that does not exist, gets the same "We could not find that order." — house rule: never reveal another customer's order exists. Staff accounts get the same answer for customers' orders

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
