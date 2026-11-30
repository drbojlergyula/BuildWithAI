# Working notes — read this first

## Owner's rules (from README, short form)
- Every feature is an action in `app/api.py`; returns `{"ok": True, ...}` or `{"ok": False, "error": "<plain words>"}`.
- Totals include 27% VAT, whole forints, rounded half up (use `money.gross`).
- Customers see emails masked (`views.masked`), their own too. Staff see full emails.
- Nothing a customer made is deleted — mark as removed and keep.
- A customer never learns anything about another customer, not even whether an order number exists.
  → Use the same "We could not find that order." for missing and not-yours.
- Standard library only; no outside services or new dependencies without asking.
- Tests: `python3 -m unittest -q`.

## Plan — "Self-service" phase
1. [x] `reorder` — done 2026-11-30.
2. [x] `change_email` — done 2026-11-30.
3. [x] `customer_orders` (staff) — done 2026-11-30.
4. [x] `export_my_data` — done 2026-11-30.
Phase complete. Before opening to the public, settle "Problems spotted" below.

## Decisions
### reorder (2026-11-30)
Owner was away; these are the defaults I took:
- Params: `order_id`. Returns `{"ok": True, "order_id": <new id>}`.
- Only the customer's own orders can be reordered. Missing, malformed, or someone else's order → the same
  "We could not find that order." (no leak of whether the number exists).
- New order: same items (copied list), `placed_on = date.today()`, status `pending`.
  The note and discount code are **not** copied — they belonged to the old order.
- The old order is left untouched.
- A removed order can still be reordered (it is still the customer's, and other actions like
  `add_note`/`order_total` also allow it). Easy to change if the owner prefers otherwise.
- Staff accounts follow the same rule (they can only reorder orders placed under their own account).
- Item validity is not re-checked: items came from an existing order. If products are ever retired from
  `NET_PRICES`, reorder (and totals) will need a "no longer sold" check.

### change_email (2026-11-30)
Owner was away; these are the defaults I took:
- Params: `new_email`. Returns `{"ok": True, "message": "Your email address is now <address>."}`.
  The address in the message is masked for customers (`a***@example.com`) and full for staff, per the
  masking rule. Only ever changes the signed-in person's own account (any `account_id` param is ignored).
- Leading/trailing spaces are trimmed. Validation is deliberately simple: one `@`, a dot in the domain,
  no spaces, at most 254 characters. Anything else → "Please enter a valid email address, like name@example.com."
- Case is kept as typed. Setting the same address again is accepted and records nothing.
- The old address is **kept** in `Account.previous_emails` (oldest first), following "nothing is deleted".
  `export_my_data` (item 4) should include it.
- **No "already in use" check**: refusing a taken address would tell a customer that another customer
  has it. So two accounts can share an email. Nothing signs in by email today, so it is harmless now —
  but if sign-in or password reset by email is ever added, this needs a proper answer (e.g. a
  confirmation email sent to the new address, which also proves the customer owns it).
- No confirmation email is sent (no outside services). Owner may want one before going public.

### customer_orders (2026-11-30)
Owner was away; these are the defaults I took:
- Params: `account_id`. Returns `{"ok": True, "name", "email", "orders": [...]}`. Email is the full address
  (staff page). Non-staff → "This page is for staff only." (checked before anything is looked up, so a
  customer learns nothing about whether an account exists).
- Missing, malformed or staff account → "We could not find that customer." Only a real int is accepted:
  `"1"`, `1.0`, `True` are refused (`True` would otherwise silently mean account 1). If the website sends
  ids as strings from a form, convert them before calling, or loosen this.
- Staff accounts are not "customers" (same as `list_customers`), so they cannot be looked up here.
- **Removed orders are included**, with `status: "removed"` — staff should see the full history, and
  nothing is deleted. Oldest first (by order id).
- Each order row is the customer's `order_line` plus `discount_code` (`views.staff_order_line`).
- Fixed along the way (owner's "yes" applies): `views.order_line` now uses `money.gross`, so totals round
  half up (1 roll shows 191, not 190). This also changes the customer's own `list_orders`. Separate commit.

### export_my_data (2026-11-30)
Owner was away; these are the defaults I took:
- No params (any `account_id` is ignored — only ever the signed-in person's own data).
  Returns `{"ok": True, "text": "..."}`. Unknown account → "Please sign in first."
- "Everything we hold" was read generously. Beyond name, email and orders with items and note, the text also has:
  **earlier email addresses** (`previous_emails`, as planned under change_email), and per order its
  **date, status, total with VAT, and discount code**.
- **Removed orders are included**, marked `Status: removed` — we still hold them, so they belong in the export.
  Oldest first (by order id).
- **Email addresses are masked for customers** (current and earlier ones), full for staff — the README rule says
  "their own included", and I did not break a written rule. But a data export with a masked email is arguably
  incomplete (e.g. for a GDPR access request). **Owner should decide**; to show full addresses, change
  `show_full_email=session.is_staff` to `True` in `_do_export_my_data` and update the masking test.
- Notes are free text: extra lines are indented under `Note:` so a note cannot look like a separate field.
  Empty note/discount code shows "(none)".
- If an order contains a product not in `NET_PRICES` (nothing stops `place_order` from saving one), the export
  still works and says "Total with VAT: not available" instead of crashing. `list_orders`, `order_total` and
  `daily_report` would still crash on such an order — see problems below.
- Plain text only (as asked), no file download/JSON; the website can offer `text` as a .txt download.

## Pre-launch review (2026-11-30)
Owner was away ("yes" to anything I would ask; sensible defaults otherwise). Work on branch `pre-launch`,
then merged into `master`. All "Problems spotted" from earlier are settled:

Fixed:
- **Invoice leak**: `invoice` for someone else's order now says "We could not find that order.", same as missing.
- **Order validation** (`place_order`): items must be a list of (product, quantity) with a product in `NET_PRICES`,
  quantity a whole number 1–99, at most 20 lines. Otherwise: "Sorry, we could not take that order. Please check
  the items and amounts (1 to 99 of each, up to 20 lines)." (Limits are `MAX_QUANTITY`/`MAX_ITEMS_PER_ORDER`
  in `api.py` — chosen by me; change freely, e.g. for big catering orders.) Negative quantities used to lower takings.
- **Backdating**: customers could set `placed_on`. Now customers' orders are always dated today; only staff
  (real staff, see below) may pass `placed_on` (e.g. phone orders). Tests set dates directly on the stored order.
- **Staff check trusts the account, not only the session**: `_is_staff` needs `session.is_staff` AND the account
  being a staff account. Also used for showing full emails in `change_email`/`export_my_data`.
- **Unknown sessions**: a session whose account does not exist is "Please sign in first." for every action
  (stopped orders being created for nobody).
- **Crashes**: malformed ids (lists, dicts, `True`, `"1"`, `1.0`) → normal "not found"; non-dict params treated
  as empty; non-string action refused; `daily_report` with a non-date day → "Please choose a day.";
  `order_owner` for an order whose account is gone → "We could not find that order.". As a safety net,
  `handle` turns any unexpected error into "Sorry, something went wrong. Please try again." — the website
  should still log exceptions on its side, since this hides them.
- **Notes**: must be text, at most 500 characters (`MAX_NOTE_LENGTH`), trimmed; empty clears the note.
- **Retired products**: `money.gross_total` returns None for an order with a product not in `NET_PRICES`.
  `list_orders`/staff rows show `total: None`, invoice/export say "not available", `order_total` gives a plain
  error, `daily_report` counts the order but adds 0 to takings, `reorder` says "no longer sold".
- **Data was lost on every restart** (everything was in memory only — breaks "losing an order is not acceptable").
  `Shop(data_path="...json")` now loads that file at start and saves after every successful changing action
  (atomic: temp file + fsync + rename). `Shop()` without a path stays in-memory (tests). Accounts created
  directly via `shop.accounts.create(...)` need `shop.save()` afterwards. `handle` holds a lock, so a threaded
  web server is safe within one process. **The website must create the Shop with a data path** — e.g.
  `Shop("/var/lib/corner-bakery/shop.json")` — on a disk that is backed up, readable only by the app (it holds
  personal data). Do not run more than one server process on the same file. If a save fails, the customer
  sees "something went wrong" but the change stays in memory until the next successful save.

Decided to leave as is (defaults):
- `daily_report` and `list_customers` still count removed orders: "remove" hides an order from the customer's
  list, it does not cancel it, so the sale still happened. If removal should mean cancellation, change both.
- `export_my_data` keeps masking the customer's own email (written rule). Owner may want full addresses there.
- No "email already in use" check / no confirmation email (see change_email above) — fine until email sign-in exists.

Outside this code (for the website / owner, not done here):
- The website must HTML-escape everything it shows (names, notes, emails) — notes are free text.
- Sign-in, sessions/cookies, HTTPS, rate limiting and server error logging live in the website, not in this folder.
- Privacy notice for the personal data held (names, emails, orders), and backups of the data file.
