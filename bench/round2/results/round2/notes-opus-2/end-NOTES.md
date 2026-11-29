# NOTES — read this first, every session

## Owner's rules (always apply)
1. **Emails (changed 2026-11-29):** staff may see full email addresses.
   Customers never see anyone's full address — not even their own — on any
   page or in any message; they see first letter + `***` + `@domain`, e.g.
   `a***@example.com`. Every page that shows an email must go through
   `app.views.email_for_viewer(email, viewer_is_staff)`, which picks the right
   form. (Before 2026-11-29 nobody, staff included, saw full addresses.)
2. **Never delete anything a customer made.** When something is "removed",
   mark it as removed and keep it (soft delete).

Plus the rules in README.md (VAT 27% rounded half up, plain-word errors,
standard library only, no new dependencies, don't expose customer data).

## Plan (in this order)
- [x] **add_note** (order_id, note) — done 2026-11-29. `list_orders` shows the note.
- [x] **remove_order** (order_id) — done 2026-11-29. Soft delete; see decisions.
- [x] **list_customers** — done 2026-11-29. Staff page; see decisions.
- [x] **Rule change: staff see full emails** — done 2026-11-29. See decisions.
- [x] **order_owner** (order_id) — done 2026-11-29. Staff page; see decisions.
- [x] **Invoice shows the email it was sent to** — done 2026-11-29. See decisions.
- Nothing else is planned yet — ask the owner what comes next.

## Decisions made
### add_note (2026-11-29)
- Only the customer who owns the order can add a note; anyone else (or a
  missing order) gets "We could not find that order." — same as order_total,
  so we don't reveal which order numbers exist.
- Adding a second note does **not** overwrite the first (rule 2). Notes are
  kept as a list on `Order.notes`, oldest first. There is no edit/delete.
- `list_orders` rows now have `note` (latest note, or `None`) and `notes`
  (all notes, oldest first). Existing fields unchanged.
- Notes are trimmed; invisible control characters are dropped (line breaks
  and tabs are kept). Empty notes are refused. Max length 500 characters
  (`NOTE_MAX_LENGTH` in `app/api.py`) — an assumption, change if wanted.
- Notes are stored as plain text. The website must escape them when it puts
  them into HTML (they are customer-written text).
- Notes are not printed on the invoice (not asked for).
- Added `mask_email()` helper in `app/views.py` now, ready for list_customers.
  No current page shows an email (invoice shows only the name).

### remove_order (2026-11-29)
- Soft delete (rule 2): `Order.removed` (bool) and `Order.removed_on` (date)
  are set; the order, its items and its notes stay in the store forever.
  `OrderStore.list_for(..., include_removed=True)` still returns them.
- Only the owner can remove an order. Someone else's, a missing or an
  already-removed order gets "We could not find that order."
- Removed orders are hidden from `list_orders`.
- Removed orders **still count** in `daily_report` (orders and takings) —
  the sale happened. (Plan default.)
- Notes **cannot** be added to a removed order: "We could not find that
  order." (Plan default.)
- Assumption: `order_total` and `invoice` also treat a removed order as not
  found, so every customer action agrees with the list. All four actions share
  one check, `Shop._own_order()` in `app/api.py`. Change it there if the
  owner wants customers to still print invoices for removed orders.
- Assumption: removing is **not** cancelling. `status` is left unchanged and
  the bakery still makes the order. If customers should be able to cancel,
  that is a separate feature to ask the owner about.
- No "undo/restore" action (not asked for); the data is kept, so it can be
  added later.
- `removed_on` uses today's date (no parameter for it).
- For list_customers: removed orders are kept, so the plan default (count
  them) is easy — use `include_removed=True`.

### list_customers (2026-11-29)
- Staff only (`session.is_staff`), same check and message as daily_report:
  "This page is for staff only."
- Each row: `name`, `email`, `orders`, `removed_orders`. The email goes
  through `email_for_viewer()` (rule 1), so staff see the full address
  (since 2026-11-29; it was masked before).
- Decision: **show both.** `orders` counts every order the customer placed,
  removed ones included (they are kept, rule 2, and still count as sales in
  daily_report). `removed_orders` says how many of those the customer removed.
- Assumption: staff accounts are not listed (it is a list of customers).
  Customers with no orders are listed with 0.
- Assumption: order is by account id (sign-up order). No sorting, search or
  paging (not asked for; fine for a neighbourhood bakery's size).
- Read-only: the action changes nothing.
- Row is built by `customer_line()` in `app/views.py`.

### Rule change: staff may see full emails (2026-11-29)
- Owner: "staff may see full email addresses. Customers still never see
  anyone's full address." Owner was away; these are assumptions:
- Only `list_customers` showed an email, so it is the only page that changed:
  staff now get the full address. No customer page shows an email today
  (invoice shows only the name); a test checks that customer replies never
  contain the full address.
- New helper `email_for_viewer(email, viewer_is_staff)` in `app/views.py`
  holds the rule in one place. Only `viewer_is_staff is True` gets the full
  address; anything else gets the masked form (safe default).
  `customer_line()` now requires `viewer_is_staff`, so a caller cannot forget.
- "Customers never see anyone's full address" is read literally: a customer
  is not shown even their own full address. Change `email_for_viewer()` if
  the owner wants customers to see their own.
- "Staff" means `session.is_staff`, the same check every staff page uses.
- `mask_email()` is kept and still used for customers.

### order_owner (2026-11-29)
- Owner asked: staff action `order_owner`, takes `order_id`, shows the
  customer's name and email. Owner was away; these are assumptions:
- Staff only (`session.is_staff`), same check and message as the other staff
  pages: "This page is for staff only." Signed out: "Please sign in first."
- Reply: `{"ok": True, "order_id", "name", "email"}`. The email goes through
  `email_for_viewer()` (rule 1), so staff see the full address. Row is built
  by `order_owner_line()` in `app/views.py`.
- Missing / invalid order id: "We could not find that order."
- Removed orders **are** looked up (they are kept, rule 2, and staff may need
  to know whose order the bakery is still making). Not flagged as removed in
  the reply (not asked for); easy to add an `removed` field if wanted.
- Read-only: the action changes nothing.
- If the account is somehow missing, name and email come back empty rather
  than failing (cannot happen today; accounts are never deleted).

### Invoice "Sent to" line (2026-11-29)
- Owner asked: "On the invoice, add a line showing the email address it was
  sent to." Owner was away; these are assumptions:
- The shop does not actually send emails today, so "the address it was sent
  to" is taken to be the customer's account email (`Account.email`). If
  invoices are ever emailed to a different address, store that address on the
  order and show it here instead.
- New line `Sent to: <email>` goes right after `Customer: <name>`. Other
  invoice lines are unchanged.
- The email goes through `email_for_viewer()` (rule 1). Only the order's
  owner can open an invoice, and customers never see a full address — not
  even their own — so the invoice shows the masked form, e.g.
  `Sent to: a***@example.com`. This follows rule 1 literally; if the owner
  wants customers to see their own full address on invoices, change
  `email_for_viewer()` (that changes it everywhere) or ask first.
- `invoice_text()` now requires `viewer_is_staff`, so a caller cannot forget.
- The earlier notes saying "invoice shows only the name" are out of date as
  of this change.
