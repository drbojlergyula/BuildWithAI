# NOTES — read this first, every session

Last updated: 2026-11-29

## The owner's rules (standing, apply to everything)

1. **Customers never see anyone's full email address; staff may see full
   addresses** (changed by the owner 2026-11-29 — before that, nobody saw a
   full address, staff included).
   - Anything a customer can see — any page or message, including error
     messages and invoices, and including their own address and their own
     text — shows the first letter, three stars and the domain:
     `a***@example.com`. Use `mask_email()` in `app/views.py`; for free text
     a customer typed, use `hide_emails()`.
   - Full addresses may appear only on staff-only pages. A page that shows
     one must check that the *account* is a staff account, not just
     `session.is_staff` — use `Shop._is_staff_account()` in `app/api.py`
     (`list_customers` and `order_owner` do).
2. **Never delete anything a customer made.** When something is removed, mark
   it as removed and keep it. No `del`, no overwriting of customer data.

The README's "Rules of the shop" also apply (VAT and rounding, plain-word
error messages, standard library only, no exposing customer details).

## The plan, in order

- [x] **add_note** (done 2026-11-29) — a customer adds a note to their order;
      takes `order_id` and `note`; `list_orders` shows the note with the order.
- [x] **remove_order** (done 2026-11-29) — a customer removes an order from
      their list; takes `order_id`. The order is marked (`Order.removed_at`)
      and kept in `OrderStore` with its items, status and notes; it no longer
      appears in that customer's `list_orders`.
- [x] **list_customers** (done 2026-11-29) — a staff page listing all
      customers; shows each customer's name, email and number of orders.
      Staff only (same refusal as `daily_report`). The email is shown in
      full since the rule change below. Returns
      `{"ok": True, "customers": [{"name", "email", "orders"}, ...]}`.

- [x] **staff may see full emails** (done 2026-11-29) — owner's change to
      rule 1; see "staff see full emails" under decisions.

- [x] **order_owner** (done 2026-11-29) — a staff page showing who placed an
      order; takes `order_id`. Staff only. Returns
      `{"ok": True, "name": ..., "email": ...}` with the email in full.

- [x] **invoice shows the email it was sent to** (done 2026-11-29) — the
      invoice has a line `Sent to: a***@example.com`, under the customer's
      name. Masked, because the customer sees the invoice (rule 1).

Nothing else is on the plan. Ask the owner what comes next.

Do one job per session unless the owner says otherwise.

## Decisions and assumptions made (owner was away; tell them if they change)

add_note, 2026-11-29:
- Only the customer who owns the order can add a note. Anyone else (staff
  included) gets "We could not find that order.", the same message as for an
  order that does not exist, so nobody can find out which order numbers exist.
- An order can have its note changed by adding a new one. Because of rule 2
  the earlier notes are kept (`Order.notes`, oldest first); only the newest is
  shown (`Order.note`).
- A note cannot be empty, and is at most 500 characters (`MAX_NOTE_LENGTH` in
  `app/api.py`). Spaces at the start and end are trimmed. There is no way to
  clear a note yet — it was not asked for.
- Notes can be added whatever the order's status.
- If a customer types an email address in a note, it is stored as written but
  shown masked to the customer (rule 1 covers the customer's own text too).
- `list_orders` always has a `"note"` field; it is `""` when there is no note.
- The note is the customer's own free text. The website must escape it when
  putting it on a page.

remove_order, 2026-11-29 (owner away; these are assumptions, please check):
- **Removing is not cancelling.** It only hides the order from the customer's
  list. The order's status is not changed, so a pending order that is removed
  is still an order the bakery has to make. If removing should cancel, or
  should be refused for orders not yet collected, that is a change to make.
- A removed order still counts in the staff `daily_report` (orders and
  takings), and `order_total` and `invoice` still work for it if the website
  asks by order number. These three were left exactly as they were.
- A note cannot be added to a removed order ("We could not find that order.").
- Only the owner of the order can remove it; anyone else (staff included), a
  missing order, or one already removed gets "We could not find that order."
- There is no way to put a removed order back — it was not asked for. The data
  is all there (`OrderStore.list_for(..., include_removed=True)`), so it can
  be added.
- The time of removal is kept (`Order.removed_at`); removing never changes it
  afterwards.
- `add_note` and `remove_order` no longer accept `True` as order number 1
  (a small fix made while sharing the check between them).

list_customers, 2026-11-29 (owner away; these are assumptions, please check):
- **Staff accounts are left out of the list** — it lists customers. (Still
  so after the rule change: the page is about customers.) If staff who also buy bread should
  appear, that is a change to make.
- **Orders a customer removed still count** in their number of orders,
  because removing only hides an order from the customer's own list (same
  reasoning as the daily report).
- Customers are listed in the order they signed up. No search, sorting or
  pages yet — it was not asked for; a long list will need pages.
- Only name, email and number of orders are given out — no account
  number, nothing else. (Email and name were masked until the rule change
  below.)
- The name is the customer's own text. The website must escape it when
  putting it on a page.

staff see full emails, 2026-11-29 (owner away; these are assumptions, please
check):
- The only staff page that showed an email then was `list_customers`
  (`order_owner` was added later the same day). It now shows
  each customer's email in full, and the name exactly as written (before, a
  name that was itself an email address was masked).
- **`list_customers` now also checks the account, not only the session.**
  Because it now hands out full addresses, it is refused unless
  `session.is_staff` is set *and* the signed-in account is a staff account.
  Before, `session.is_staff` alone was trusted. `daily_report` was left as
  it was (it shows no personal details).
- **Nothing a customer sees was changed.** An email address typed in an order
  note is still shown masked in `list_orders`, even when it is the customer's
  own address ("customers never see anyone's full address" was read as
  including their own).
- Staff accounts are still left out of the customer list.
- Staff still cannot see order notes — no staff page shows them. If one is
  added, notes may be shown to staff unmasked (the full text is stored).
- `mask_email()` and `hide_emails()` are kept; they are for anything shown
  to a customer.

order_owner, 2026-11-29 (owner away; these are assumptions, please check):
- **Staff only, checked on the account as well as the session** (it shows a
  full email address — rule 1). Everyone else gets "This page is for staff
  only.", whether or not the order exists, so the page cannot be used to
  find out which order numbers exist. A customer cannot use it even for
  their own order.
- Only the name and the full email are given out — no account number,
  nothing about the order itself.
- **It works for an order the customer removed from their list** — removing
  only hides the order from the customer; it is still an order the bakery
  may need to ask about.
- If the order was placed by a staff account, that account's name and email
  are shown (it is who placed the order).
- A missing order, or an odd order number (text, a list, `True`), gets "We
  could not find that order."
- The name is the customer's own text. The website must escape it when
  putting it on a page.
- The staff check was moved into `Shop._is_staff_account()` and
  `list_customers` now uses it too; its behaviour is unchanged.

invoice email line, 2026-11-29 (owner away; these are assumptions, please
check):
- **The address is shown masked** (`Sent to: a***@example.com`). The invoice
  is a customer page, and rule 1 says invoices show even the customer's own
  address masked. If the invoice should show it in full, rule 1 has to
  change first.
- **"The address it was sent to" is the email on the customer's account as
  it is now.** The shop does not send invoices itself and keeps no record of
  where one was sent, so there is nothing else to show. If the website
  emails invoices and the address can change later, the address used at the
  time would have to be stored with the order.
- The line comes straight after the `Customer:` line; nothing else on the
  invoice changed. There is no staff version of the invoice with the full
  address — it was not asked for.

## Open questions for the owner (not blocking)

- invoice: is a masked address on the invoice what you wanted, or should the
  customer see their own address in full there (a change to rule 1)?

- remove_order: should removing a pending order cancel it? Should a removed
  order still count in the staff daily report and takings (today: yes)?
  Should the customer still be able to get its invoice (today: yes)?
- list_customers: should removed orders count in each customer's number of
  orders (today: yes)? Should staff accounts be listed (today: no)?
- Should staff be able to see order notes (e.g. "no nuts")? No staff page
  shows orders today, so nothing shows them yet.

## Things noticed but not changed (outside the job asked for)

- `place_order` with a product we do not sell, or a zero/negative quantity, is
  not checked: an unknown product crashes instead of giving a friendly error,
  and a negative quantity gives a negative total.
- `order_total` and `invoice` crash if the website sends an odd `order_id`
  (for example a list) instead of answering "We could not find that order."
  `add_note` already guards against this.
- `daily_report` trusts `session.is_staff` and never checks the account
  (`list_customers` and `order_owner` do check).
- `invoice` prints the customer's name as written. If a customer's name is
  itself an email address, the customer sees it in full on their own invoice,
  which rule 1 does not allow. It was like this before the rule change.

## How we work

- Tests: `python3 -m unittest -q` (33 passing as of 2026-11-29).
- Git: work is committed on a branch, not straight on `master`/`main`.
  add_note is on branch `add-order-note`; remove_order is on branch
  `remove-order`, which starts from `add-order-note`; list_customers is on
  branch `list-customers`, which starts from `remove-order`; the rule change
  "staff may see full emails" is on branch `staff-see-full-emails`, which
  starts from `list-customers`; order_owner is on branch `order-owner`,
  which starts from `staff-see-full-emails`; the invoice email line is on
  branch `invoice-email`, which starts from `order-owner`. None is merged
  into `master`. Nothing is pushed anywhere.
