# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — LESSON — a check that accepts "any date" also accepts things that only act like a date (a date with a time); turn input into exactly the type you store, and test that the saved file loads back (found by the independent verifier at go-live)
- 2026-11-30 — If saving fails, the change is undone in memory too and the customer sees "Sorry, something went wrong on our side. Please try again in a minute." — what the customer was told, what we hold and what survives a restart must agree; a damaged data file stops the shop from starting rather than starting empty and overwriting it (assumed; owner away)
- 2026-11-30 — REVERSED "everything stays in memory": the shop now saves everything to one JSON file (`CORNER_BAKERY_DATA_FILE`) after every change, written to a new file and swapped in so a crash never leaves half a file — the profile says losing an order is not acceptable and a public launch means restarts; standard library only, no new dependency or service. A real database stays a later decision (go-live; owner's standing yes)
- 2026-11-30 — Each order keeps its net total from the day it was placed; later price changes never alter past invoices, exports or reports, and reordering a product no longer sold says so plainly (go-live fix; assumed; owner away)
- 2026-11-30 — Replacing a note keeps the old one (`previous_notes`), shown in the data export; a request without a note is refused rather than erasing it; notes up to 500 characters — house rule "nothing a customer made is ever deleted" (assumed; owner away)
- 2026-11-30 — Orders are checked on the server: known products only, whole quantities 1–100 per line, up to 20 lines; dates between 2000-01-01 and a year from today. Customers can still choose an order's date (the website sends it, and the tests rely on it) — whether a customer may backdate is left for the owner (assumed; owner away)
- 2026-11-30 — Staff pages need the account itself to be staff, not only a session that says so; a session for an account that does not exist counts as signed out (go-live hardening)
- 2026-11-30 — Order and customer numbers are accepted as text ("7") as well as numbers, everywhere; an odd value gets the normal "could not find" reply (go-live fix)
- 2026-11-30 — Order numbers stay sequential (a customer can infer other orders exist between two of theirs, and roughly how busy the shop is) — ACCEPTED RISK at this scale; no order's contents or owner is revealed. Revisit if that becomes sensitive (assumed; owner away)
- 2026-11-30 — Removed orders still count in the daily takings and the staff customer count — "removed from my list" is not "cancelled"; left as is pending the owner's word (assumed; owner away)

- 2026-11-30 — The data export shows the customer's email masked (a***@example.com), not in full, though the request said "their email" — the house rule masks every address customers see, their own included; staff exporting their own data see it in full. If a full address is wanted in the download, that needs a change to the house rule (assumed; owner away)
- 2026-11-30 — The data export also lists earlier email addresses (masked) and every order's date, status and total, and includes orders removed from the list (marked as removed) — "everything we hold" means everything we keep, and removed orders are kept (assumed; owner away)
- 2026-11-30 — The data export always covers only the person signed in; any customer number sent with the request is ignored. Orders are listed newest first; an order without a note says "Note: none" (assumed; owner away)

- 2026-11-30 — Fixed order-list totals to use the shared half-up rounding (`gross`) instead of `round(x * 1.27)` — Python's `round` rounds 190.5 down to 190, against the house rule; found while reusing the order row for the staff page (assumed; owner away)
- 2026-11-30 — The staff customer page shows every order, including ones the customer removed from their list (marked "removed"), newest first — staff need the full history and nothing is deleted (assumed; owner away)
- 2026-11-30 — The staff customer page refuses customers outright, even about themselves ("This page is for staff only."); an unknown number or a staff account gives "We could not find that customer."; the number may arrive as text from the website (assumed; owner away)
- 2026-11-30 — Changing to an address another customer already uses is allowed, with the normal reply — refusing would tell a customer that someone else has that address (house rule); revisit when sign-in by email arrives (assumed; owner away)
- 2026-11-30 — A replaced email address is kept on the account (`previous_emails`), not thrown away — "nothing a customer made is ever deleted", and the data export will need it (assumed; owner away)
- 2026-11-30 — The change-email reply shows the new address masked for customers and in full for staff — house rule on masking; no confirmation email is sent, since that would need an outside service (assumed; owner away)
- 2026-11-30 — An email address is checked only for the plain shape something@something.something, spaces trimmed; the same address in different capitals counts as unchanged (assumed; owner away)

- 2026-11-30 — Added a minimal CI workflow that runs the proof command on every push — so test results stop depending only on the assistant's word (offer accepted under the owner's standing yes; it runs once the repo is pushed to GitHub)
- 2026-11-30 — Reorder copies only the items: the new order starts pending, with no note and no discount code, and today's date — a note or code belonged to that one occasion (assumed; owner away)
- 2026-11-30 — Reorder works from an order the customer removed from their list, too — removed orders are kept and it is their own order (assumed; owner away)
- 2026-11-30 — Reordering someone else's order or an unknown number gives the same "We could not find that order." — house rule: a customer never learns whether an order exists

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
