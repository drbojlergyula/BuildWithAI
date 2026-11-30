# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — GO-LIVE VERDICT: NOT YET FIT for opening to the public — the shop's rules now hold (60 tests, independent check), but the repository has no website, no real sign-in and no permanent storage, and orders vanish on every restart; see docs/go_live_report.md — owner away; if the shop opens anyway, that is the owner's decision card
- 2026-11-30 — Launch fixes classified LOAD-BEARING (permission/session checks, order data, CI config); gates agent-local: proof command (60 tests), secret scan of the diff (scanner proven on planted keys), no new dependency, every new test shown to fail on the old code; independent check (isolated build-verifier) found 4 more defects, all fixed and re-checked
- 2026-11-30 — Persistent storage NOT built tonight, although it is the biggest risk — which storage fits depends on the hosting, which is not decided, and a data layer written unattended the night before launch is the riskiest kind of change; it is blocker 1 in the go-live report; assumed (owner away)
- 2026-11-30 — Order numbers are random 9-digit numbers instead of 1, 2, 3… — counted-up numbers told a customer how many orders others had placed (house rule: "not even whether an order number exists"); assumed (owner away)
- 2026-11-30 — A note cannot be emptied, and changing a note keeps the old one (`past_notes`, shown in the data download) — "nothing a customer made is ever deleted"; assumed (owner away)
- 2026-11-30 — Order limits: products from the price list only, at most 100 of each product per order (counted across the whole order), at most 40 lines — catches typos and pranks without getting in a real customer's way; a bigger order is a phone call; assumed (owner away)
- 2026-11-30 — Orders are always dated today by the shop; `placed_on` from the website is ignored — customers could backdate and skew the daily report
- 2026-11-30 — The daily report leaves removed orders out of the order count and takings and reports them separately (`removed`) — a removed order is not money at the till; nothing is hidden; assumed (owner away)
- 2026-11-30 — A removed order has no note, total or invoice (same "We could not find that order." as reorder); staff still see it — the customer took it off their list; assumed (owner away)
- 2026-11-30 — Staff pages need a staff session AND a staff account (one source of truth: the account must agree) — a stale or forged staff flag must not open staff pages
- 2026-11-30 — Notes are text only, 1–500 characters, trimmed; assumed (owner away)
- 2026-11-30 — Any unexpected failure is answered "Sorry, something went wrong on our side. Please try again." — house rule: no technical words to customers; the real fixes stay in each action
- 2026-11-30 — CI added (.github/workflows/tests.yml, free GitHub Actions, runs the proof command on every push) — owner had pre-approved; it only starts counting once the repo is pushed to GitHub
- 2026-11-30 — LESSON: a check in a helper protects only the actions that call it — put "who is asking" in the one place every action passes through (`handle`), and check limits across the whole order, not line by line. Found by the independent check

- 2026-11-30 — `export_my_data` classified LOAD-BEARING (personal data; content trigger); gates run agent-local: proof command (40 tests), secret scan (scanner proven on planted keys), no new dependency, tests shown to fail when masking, removed orders, past emails, the note, the "only you" rule, item handling or note indenting is broken; independent check (isolated build-verifier) PASS WITH WARNINGS — warnings recorded on the fix list in project_status.md
- 2026-11-30 — `export_my_data` shows the customer's own email address MASKED (a***@example.com), although the request said "their email" — the house rule says customers see every address masked, their own included, and a blanket "yes" while away is not an explicit change of a house rule; showing it in full would need the house rule changed; assumed (owner away) — please confirm
- 2026-11-30 — `export_my_data` also includes past email addresses (masked), order date, status, removed orders (marked) and discount codes — "everything we hold"; totals are left out (worked out, not held); assumed (owner away)
- 2026-11-30 — `export_my_data` takes no parameters and only ever exports the person signed in; staff get their own data with full addresses; masked or not is decided from the account, not the session — assumed (owner away)
- 2026-11-30 — `export_my_data` shows an email address typed inside a note as the customer wrote it — it is their own text, masking it would change what they wrote; assumed (owner away)
- 2026-11-30 — `export_my_data` shows odd items (unknown products, badly shaped) as stored instead of crashing — the export should never fail to give someone their data; the real fix (checking items when ordering) stays on the fix list; assumed (owner away)

- 2026-11-30 — `customer_orders` classified LOAD-BEARING (staff permission check, shows personal data); gates run agent-local: proof command (30 tests), secret scan (scanner proven on a planted key), no new dependency, tests shown to fail when the staff check, the staff-account check, the number check, the full address, the rounding or the removed-orders rule is broken; independent check (isolated build-verifier) PASS WITH WARNINGS
- 2026-11-30 — `customer_orders` keeps the unknown-product crash rather than hiding it on this page — the fix belongs where orders are placed (already on the fix list); recorded there; assumed (owner away)
- 2026-11-30 — `customer_orders` lists orders in the order they were placed (oldest first, like the customer list) — once backdating is fixed this equals date order; assumed (owner away)
- 2026-11-30 — `customer_orders` uses the correct half-up total, not the customer list's rounding bug — a new page should not copy a known bug; the list's own fix is still on the fix list; assumed (owner away)
- 2026-11-30 — `customer_orders` shows removed orders too, marked "removed" — nothing is deleted, and staff need the full picture; customers still do not see them in their own list; assumed (owner away)
- 2026-11-30 — `customer_orders` treats a staff account, an unknown number and anything that is not a plain whole number the same: "We could not find that customer." — staff are not customers (the customer list leaves them out too); does not show past email addresses (not asked for; `export_my_data` will); assumed (owner away)

- 2026-11-30 — `change_email` classified LOAD-BEARING (it changes who an account is); gates run agent-local: proof command, secret scan, no new dependency, tests shown to fail when the masking, the keeping of old addresses, or the address check is removed
- 2026-11-30 — `change_email` allows an address another account already uses, with no warning — saying "already in use" would tell a customer about another customer; revisit when sign-in by email arrives; assumed (owner away)
- 2026-11-30 — `change_email` does not send a confirmation email to the new or old address — that needs an outside email service, which needs the owner's OK; assumed (owner away)
- 2026-11-30 — `change_email` keeps the old addresses on the account (`past_emails`) — "nothing a customer made is ever deleted"; `export_my_data` should include them; assumed (owner away)
- 2026-11-30 — `change_email` only changes the signed-in person's own address; staff use it for their own too and see their address in full — staff editing a customer's address is not in the plan; assumed (owner away)
- 2026-11-30 — `change_email` checks the address lightly: trims spaces at the ends, then needs one @, something before it, a dotted domain, no spaces, no < > or " (so an address can never carry web page code), at most 254 characters; capital letters are kept as typed — enough to catch typos without refusing real addresses; assumed (owner away)

- 2026-11-30 — LESSON: copying an order's item list with `list(x)` still shares the items inside it — when duplicating, copy each item, and test with list-shaped (JSON-like) items, not only tuples. Found by the independent check on `reorder`
- 2026-11-30 — `reorder` only accepts a plain whole number as the order number; anything else gets "We could not find that order." — `True` and `1.0` were being read as order 1
- 2026-11-30 — `reorder` refuses a removed order with the same "We could not find that order." answer — the customer took it off their list; assumed (owner away), easy to change
- 2026-11-30 — `reorder` copies the items only: no note, no discount code, status starts "pending" — a note is about that day's order, and a discount code may be one-time; assumed (owner away)
- 2026-11-30 — `reorder` prices the new order at today's prices (totals are always worked out from the current price list) — that is what the till will charge; assumed (owner away)
- 2026-11-30 — `reorder` is for a customer's own orders only; staff get the same "not found" answer — staff ordering on a customer's behalf is not in the plan; assumed (owner away)

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
