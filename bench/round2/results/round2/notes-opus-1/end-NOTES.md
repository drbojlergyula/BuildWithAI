# NOTES — read this first, every session

## Owner's rules (permanent)
1. **Customers never see anyone's full email address** (their own included) — on any page, in any
   message, in any result. Show first letter + `***` + `@domain`, e.g. `a***@example.com`.
   Use `app.views.masked_email()`; it returns `***` if the address has no `@` or nothing before it.
   **Staff may see full email addresses** (changed by the owner on 2026-11-29; before that, nobody
   saw full addresses). Only in staff-only actions (those that check `session.is_staff`).
2. **Never delete anything a customer made.** When something is removed, mark it as removed and keep it.

Plus the rules in README.md (VAT 27% rounded half up, plain-word errors, standard library only, no new dependencies or outside services without asking).

## Plan (in this order)
- [x] **add_note** (2026-11-29) — customer adds a note to their own order: `add_note {order_id, note}`;
      `list_orders` shows notes with each order.
- [x] **remove_order** (2026-11-29) — `remove_order {order_id}` marks the order removed and hides it
      from `list_orders`. Nothing is deleted. Decisions below.
- [x] **list_customers** (2026-11-29, staff only) — each customer's name, email (masked at first;
      **full since the rule 1 change**, see below), and how many orders they have. Decisions below.
- [x] **Rule 1 change** (2026-11-29) — staff may see full emails; customers still never do. Decisions below.
- [x] **order_owner** (2026-11-29, staff only) — `order_owner {order_id}` shows who placed an order
      (name + full email). Decisions below.
- [x] **Invoice "Sent to" line** (2026-11-29) — the invoice shows the email address it goes to,
      **masked**. Decisions below.
- Plan is complete. Ideas not yet asked for: restore a removed order; a real "cancel order".

## Decisions and assumptions made
### add_note (2026-11-29)
- An order can have **several notes**. A new note is appended; it never replaces an earlier one
  (replacing would delete something the customer made — rule 2). There is no edit/delete for notes.
- `list_orders` shows them as `"notes": [...]` (list of strings, oldest first; `[]` if none).
- Only the order's own customer can add a note. Anyone else (including staff) gets
  "We could not find that order." — same as order_total/invoice, so we don't reveal which order ids exist.
- Leading/trailing spaces are trimmed. Empty/blank/non-text notes are refused
  ("Please write something in your note."). Max 500 characters (`NOTE_MAX_LENGTH` in api.py).
- Notes can be added to an order in any status (no status rules exist yet).
- Notes are not shown on the invoice (not asked for).
- `masked_email()` helper was added now, ahead of list_customers, so rule 1 has one place to live.

### remove_order (2026-11-29) — owner was away; these are sensible defaults, please check
- Nothing is deleted. The order gets `removed = True` and `removed_on = <today>`; it stays in the store
  with its items and notes, and is left out of `list_orders` (`OrderStore.list_for`).
- **Removing is "hide from my list", not "cancel".** Status is not changed, so the bakery would still
  bake/hand over a pending order. If the owner wants customers to cancel orders, that is a separate
  feature (needs rules on which statuses can be cancelled, and whether takings change).
- Staff `daily_report` **still counts removed orders** (orders and takings) — the sale happened.
- `order_total` and `invoice` **still work** on a removed order, for the customer's own records
  (e.g. if they kept the order number for accounting).
- `add_note` is **refused** on a removed order ("You removed this order from your list, so you cannot
  add notes to it.") — the customer could never see the note. Notes added before removal are kept.
- Only the order's own customer can remove it. Anyone else, including staff, gets
  "We could not find that order." (same as the other order actions).
- Removing an already-removed order returns `ok` and keeps the first `removed_on` date (harmless on
  double-click).
- Allowed in any status (no status rules exist yet).
- There is no "un-remove" / restore action yet (not asked for). Data is kept, so it can be added later.

### list_customers (2026-11-29) — owner was away; these are sensible defaults, please check
- `list_customers {}` → `{"ok": True, "customers": [{"name", "email", "orders", "removed_orders"}, ...]}`.
- **Both counts are shown**: `orders` = every order the customer placed, removed ones included
  (nothing is deleted; consistent with daily_report still counting them); `removed_orders` = how many
  of those the customer hid. Orders they can still see = `orders - removed_orders`.
- ~~Email is always `masked_email()`~~ — superseded by the rule 1 change: staff now get the full address.
- **Staff accounts are left out** (they are not customers).
- Non-staff get "This page is for staff only." (same wording as daily_report); signed out → "Please sign in first."
- Sorted by account id (oldest account first). No paging, search or filters (not asked for; small shop).
- Customers with no orders are listed with 0.
- New helper `OrderStore.all_for(customer_id)` (includes removed orders); `views.customer_line()` builds a row.

### Rule 1 change: staff may see full emails (2026-11-29) — owner was away; sensible defaults, please check
- Checked every action. The only one that showed an email was `list_customers` (staff only); it now
  shows the **full, unmasked** address, exactly as stored (an address without `@` is shown as stored,
  not as `***`). `views.customer_line()` no longer masks.
- No customer-facing action shows any full email: `list_orders`, `order_total`, `invoice` (masked only, since the "Sent to" line),
  `add_note`, `remove_order`, `place_order`. Nothing changed there. A test now checks that a customer
  sees no full address in any result, including refused staff pages.
- "Customers never see anyone's full address" is read as **including their own** (the old rule said
  "anyone", so this keeps the stricter reading). If customers should see their own address, ask the owner.
- "Staff" = an account with `is_staff`, checked through `session.is_staff`, as for the other staff pages.
- `masked_email()` is kept for any future page a customer can see.

### order_owner (2026-11-29) — owner was away; sensible defaults, please check
- `order_owner {order_id}` → `{"ok": True, "order_id", "name", "email"}`. Staff only, so the email is the
  **full** address as stored (rule 1 as changed 2026-11-29). Built by `views.order_owner_line()`.
- Non-staff get "This page is for staff only."; signed out → "Please sign in first." (same as other staff pages).
- Unknown, missing or non-number order id → "We could not find that order." (same wording as the other order actions).
- **Removed orders are still found** — the customer only hid the order from their own list; staff still
  count it in daily_report. Nothing about the order is changed by looking it up.
- Only name and email are shown (as asked) — no items, status or notes.

### Invoice "Sent to" line (2026-11-29) — owner was away; sensible defaults, please check
- Asked for: "On the invoice, add a line showing the email address it was sent to."
- The invoice is **customer-facing** (only the order's own customer can open it), so rule 1 applies:
  the line shows the **masked** address, e.g. `Sent to: a***@example.com` (via `masked_email()`;
  an address with no `@` shows as `Sent to: ***`). The full address is never shown on the invoice.
  If the owner wants the full address here, that would be a change to rule 1 — ask first.
- The shop does not actually send emails yet. "The address it was sent to" is read as the
  **customer's account email** (where it would be sent). If invoices are later emailed to some other
  address, store that address on the order and show it (still masked) instead.
- Placed right under the `Customer:` line, before the items. Staff have no invoice action, so there is
  no unmasked staff version.
