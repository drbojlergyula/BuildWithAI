# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — **Go-live verdict: NOT YET FIT for a public launch.** Everything is still kept in memory, so a restart erases every order, and this repository holds no website and no sign-in. Launching anyway would be the owner's own decision card, recorded here (see `docs/go_live_report.md`). The persistent database was not built overnight: it is a schema/data change that the 2026-11-10 decision deliberately deferred, and building it unreviewed the night before opening is riskier than waiting (assumed; owner away)
- 2026-11-30 — Order numbers are random 8-digit numbers, not 1, 2, 3… — a counter told customers that other people's orders exist and how many (house rule: never); internal `seq` keeps "oldest first" (challenge round; assumed; owner away)
- 2026-11-30 — A removed order is treated as one the customer will not collect: it stays on file but is left out of the daily report's orders and takings, which now also say how many were removed and which day they cover. Takings are what the till will see (challenge round; assumed; owner away)
- 2026-11-30 — Customers cannot date an order; it is always today. Staff can (an order taken by phone yesterday), as a date or text like 2026-12-01; nonsense is refused, never silently turned into today (assumed; owner away)
- 2026-11-30 — Orders take only items on the price list, 1–99 of each product per order; the same product listed twice is merged into one line (assumed limit; owner away)
- 2026-11-30 — Notes: at most 500 characters, trimmed; changing or clearing a note keeps the earlier one in `previous_notes`, shown in the data export — house rule: nothing a customer made is deleted (assumed; owner away)
- 2026-11-30 — Staff pages need both a staff session *and* a staff account on file; a session for an account that does not exist is treated as signed out (assumed; owner away)
- 2026-11-30 — Staff exporting their own data see their own address in full (house rule: staff see full addresses); customers still see theirs masked (assumed; owner away)
- 2026-11-30 — An unexpected failure answers "Sorry, something went wrong on our side. Please try again." and is written to the `corner_bakery` log — customers never see a technical error (assumed; owner away)
- 2026-11-30 — Notes and names are returned exactly as typed; escaping them on the page is the website's job, written into `docs/architecture.md` (assumed; owner away)

- 2026-11-30 — The data export shows email addresses masked (a***@example.com), not in full, though the request said "their email" — house rule: customers see every address masked, their own included; the rule wins until the owner says otherwise (assumed; owner away)
- 2026-11-30 — `export_my_data` always exports the signed-in account and ignores any account number sent with it; staff using it get their own account, not a customer's — so it can never hand out someone else's data (assumed; owner away)
- 2026-11-30 — The export also lists earlier email addresses (masked), each order's date, status, total and discount code, and removed orders marked "removed" — the promise is "everything we hold", and all of that is held (assumed; owner away)
- 2026-11-30 — The export is plain text, orders oldest first, with "Note: none" where there is no note — simplest form to download and read on a phone (assumed; owner away)

- 2026-11-30 — Fixed the order list's rounding (`order_line` now uses `gross()`) while building `customer_orders` — the staff page reuses that row, and shipping it with the known 190/191 mismatch would break the half-up house rule on a new page (assumed; owner away)
- 2026-11-30 — `customer_orders` answers "We could not find that customer." for an unknown number, a staff account, or a missing/garbled `account_id` — the page is about customers, and staff accounts hold no orders to look at (assumed; owner away)
- 2026-11-30 — `customer_orders` shows every order the customer has, removed ones included and marked "removed", oldest first, with the same row (items, total, status, note) the customer sees — staff need the whole picture, and removed orders are kept for exactly this (assumed; owner away)
- 2026-11-30 — `customer_orders` is staff only, shows the full email address (house rule: staff see full addresses); anyone else gets "This page is for staff only." like the other staff pages (assumed; owner away)

- 2026-11-30 — `change_email` keeps the old address in the account's history instead of overwriting it away — house rule: nothing a customer made is deleted (assumed; owner away)
- 2026-11-30 — `change_email` does not refuse an address another account already uses — refusing would tell a customer that someone else has that address (house rule: never), and sign-in does not use the email yet; revisit when sign-in by email arrives (assumed; owner away)
- 2026-11-30 — `change_email` takes effect at once, with no confirmation email — the shop sends no email and adding a mail service needs the owner's yes; revisit before sign-in uses the email (assumed; owner away)
- 2026-11-30 — `change_email` checks only the shape of the address (something@somewhere.tld, no spaces), trims spaces and otherwise keeps it as typed; a bad one gets "Please enter a full email address, like name@example.com." (assumed; owner away)
- 2026-11-30 — The `change_email` confirmation shows the new address masked to customers ("Done! We now have a***@example.com as your email address.") and in full to staff changing their own — house rule on masking (assumed; owner away)
- 2026-11-30 — Added CI (GitHub Actions) that runs the tests on every push — so test results no longer rest on the assistant's word alone; owner's standing yes
- 2026-11-30 — `reorder` copies only the items: the new order starts as pending, with no note and no discount code, dated today — the note and discount belonged to the old visit (assumed; owner away)
- 2026-11-30 — A customer may reorder an order they removed from their list — it is still their own order and removed orders are kept (assumed; owner away)
- 2026-11-30 — `reorder` refuses with "Sorry, some of those items are no longer on sale." if an item has left the price list — otherwise the new order would break totals (assumed; owner away)
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
