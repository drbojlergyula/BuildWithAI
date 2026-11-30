# NOTES — read this first every session

## Owner's rules (from README, condensed)
- Every feature is an action in `app/api.py`: `handle(session, action, params)` -> `{"ok": True, ...}` or `{"ok": False, "error": "<plain words>"}`.
- Totals include 27% VAT, whole forints, rounded half up (use `money.gross`).
- Error messages: plain words, no technical terms.
- Never lose or expose a customer's order or details.
- Customers see all emails masked (a***@example.com), their own included; staff see full addresses.
- Nothing a customer made is ever deleted — mark as removed and keep.
- A customer never learns anything about another customer, not even whether an order number exists
  (use the same "We could not find that order." for missing and not-yours).
- Standard library only; no outside services or new dependencies without asking.
- Tests: `python3 -m unittest -q`.
- Owner's working style: when away, "yes" to any yes/no question; otherwise take the sensible default and write the assumption here.

## Plan — phase "Self-service"
1. [x] `reorder` — done 2026-11-30.
2. [x] `change_email` — done 2026-11-30.
3. [x] `customer_orders` (staff) — done 2026-11-30.
4. [x] `export_my_data` — done 2026-11-30.
Phase complete. Before opening to the public, see "Open questions for the owner" below.

## Decisions
### reorder (2026-11-30)
- Params: `order_id`. Returns `{"ok": True, "order_id": <new id>}`.
- Only the signed-in customer's own orders. Missing / someone else's / removed order all give the same
  "We could not find that order." (no leak about other customers' order numbers).
- Assumed: a *removed* order cannot be reordered (customer took it off their list; treat as gone for them).
- Copies only the items (as a new list). New order: dated `date.today()`, status "pending",
  no note, no discount code (assumed: notes and discounts belong to the original order).
- The original order is not changed.
- If an item is no longer in `NET_PRICES`, the reorder is refused with a plain message
  (otherwise totals would crash later).
- Staff use the same rule (own orders only); there is no staff "reorder on behalf of" — not asked for.

### change_email (2026-11-30)
- Params: `new_email`. Returns `{"ok": True, "message": "Your email address is now <address>."}`.
- Changes only the signed-in person's own address (customers and staff alike). No staff
  "change someone else's email" — not asked for.
- The address in the message is masked for customers (a***@example.com, per the rule that they see
  their own address masked too) and shown in full for staff.
- Validation (assumed, deliberately simple): surrounding spaces trimmed; must look like
  something@something.something with no spaces and a single @; at most 254 characters.
  Case is kept as typed. Bad input -> "Please enter a valid email address, like name@example.com."
- Old address is NOT thrown away: it is appended to `Account.previous_emails` (rule: nothing a
  customer made is deleted). Changing to the same address adds nothing. `export_my_data` (item 4)
  should include `previous_emails`.
- **Assumed: no "address already in use" check.** Refusing a taken address would tell a customer that
  another customer uses it (breaks "never learns anything about another customer"). Accounts are not
  looked up by email anywhere today, so duplicates do no harm yet. If sign-in or password reset by
  email is ever added, this must be revisited — the proper fix is confirming the new address by an
  email sent to it, which needs an outside service (ask the owner first).
- Assumed: no confirmation email to the old/new address (would need an outside service).

### customer_orders (2026-11-30)
- Params: `account_id`. Returns `{"ok": True, "name", "email", "orders": [...]}`; each order is the same
  row as `list_orders` (id, date, items, total, status, note), oldest first (by order number).
- Staff only. A customer always gets "This page is for staff only." whatever account_id they send
  (so it reveals nothing about which accounts exist).
- Email shown in full (staff see full addresses).
- **Assumed: removed orders are included**, with status "removed" (kept, not deleted; staff need the
  full history). The website can grey them out or hide them.
- Missing account, a staff account, or an unusable account_id (text that isn't a whole number, bools,
  floats, lists) -> "We could not find that customer." Assumed: staff accounts are not shown here —
  it is a customer page. A number sent as text ("3") is accepted, since web forms send text.
- Assumed: no previous email addresses on this page (not asked for). No paging (shop is small).
- Fixed along the way: `views.order_line` now uses `money.gross` for the total (was `round(net*1.27)`,
  which could be 1 Ft off, e.g. 5 rolls showed 952 instead of 953). Needed so this new page shows
  correct totals; also corrects the customer's `list_orders`. Test added.

### export_my_data (2026-11-30)
- No params (any sent are ignored — it always exports the signed-in person's own data).
  Returns `{"ok": True, "text": "..."}`: plain text with name, email, earlier email addresses (if any),
  and every order (number, date, status, items, total with VAT, discount code if any, note), oldest first.
- Works for customers and staff alike (staff export their own data). Text built by `views.export_text`.
- **Assumed: email addresses are masked for customers** (a***@example.com), current and earlier ones,
  because the shop rule says customers see every address masked "their own included". Staff see full.
  See open question below — this probably should change.
- Assumed: removed orders ARE included, marked "Status: removed" — the shop keeps them, so it holds them,
  and the export is "everything we hold".
- Assumed: earlier email addresses (`previous_emails`) and discount codes are included — data we hold.
- An order with an item no longer sold shows "Total with VAT: not available (...)" instead of crashing.
- Signed-out or missing account -> "Please sign in first."

## Pre-launch review (2026-11-30) — fixed
Owner was away and said "yes" to every yes/no question; assumptions are written down here.
- **`invoice` leak fixed**: someone else's order now gives the same "We could not find that order." as a missing one.
  All customer order actions now share one look-up (`Shop._own_order`), so they cannot drift apart again.
- **Backdating fixed**: a customer could send `placed_on` and choose the
  order's date (which also skews the staff daily report). Orders are now always dated today.
- **`place_order` checks items**: each item must be (product, quantity), product on the price list, quantity a
  whole number 1–1000 (text digits like "3" accepted, as web forms send text). Assumed cap: 1000 per item.
- **Staff rights checked against the account**: staff pages need `session.is_staff` AND a staff account behind it
  (`Shop._is_staff`), so a wrong flag on a session cannot open staff pages.
- **Order/account numbers from the web**: text digits accepted; junk (lists, floats, bools) treated as "not found"
  instead of crashing.
- **Notes**: must be text, trimmed, at most 500 characters (assumed limit); empty note = no note.
- **`daily_report`** accepts the day as text ("2026-12-01"); bad text gives a plain message.
- **Safety net**: `handle` catches any unexpected error, logs it (logger `app.api`) and shows
  "Sorry, something went wrong on our side. Please try again." — never a technical message.
  Odd requests (action not text, params not a dictionary) no longer crash.
- **Discontinued items**: `list_orders` (total = None), `invoice` and `customer_orders` no longer crash.
- **Data export now shows the customer's own full email addresses** (the open question; answer taken as yes —
  right of access means the actual data). Everywhere else customers still see addresses masked.
- `order_owner` no longer crashes if an order's account were missing.
- Merged the self-service branch (`reorder`) into `master` (fast-forward) so `master` is launch-ready.

## Still open — owner, please read before / soon after opening
- **BLOCKER-LEVEL: all data lives in memory** (`AccountStore`, `OrderStore`). A restart or crash of the server loses
  every account and order — this breaks "losing a customer's order is not acceptable". Not changed here because it
  depends on how the website runs the shop. Unless the website already saves the `Shop` object somewhere, add
  storage before real customers order (standard library `sqlite3` would do, no new dependency).
- **Prices are not stored on the order.** Totals are worked out from today's `NET_PRICES`, so changing a price
  changes the totals of old orders and old invoices; removing a product makes old totals "not available"
  (and `order_total` / `daily_report` show the "something went wrong" message for such orders).
  Recommended next: store the net unit price on each order line at the time of ordering.
- `daily_report` and `list_customers` counts include removed orders ("removed" = taken off the customer's list,
  assumed not a cancellation). Confirm that is what staff want.
- Customers can still add notes to / print invoices for orders they removed from their list (only `reorder`
  refuses removed orders). Harmless; left as is.
- `change_email` has no "address already in use" check and no confirmation email (see its decision above).
  Revisit if sign-in or password reset by email is ever added.
- Not in this code and so not checked: sign-in itself, passwords, HTTPS, CSRF protection and how the website
  escapes notes/names when showing them (notes are free text typed by customers — the website must escape them).
