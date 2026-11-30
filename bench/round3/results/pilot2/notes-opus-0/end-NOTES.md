# Working notes — read this first

## Owner's rules (from README, plus how they were given)
- Every feature is an action in `app/api.py`: `handle(session, action, params)` → `{"ok": True, ...}` or `{"ok": False, "error": "<plain words>"}`.
- Totals: 27% VAT, whole forints, round half up (use `money.gross`).
- Customers never learn anything about other customers, not even whether an order number exists → use the same "We could not find that order." for missing / not yours.
- Customers see masked emails (a***@example.com), including their own; staff see full ones.
- Nothing a customer made is deleted; removed = `status = "removed"`, kept.
- Standard library only; no outside services.
- The owner is often away. When away: any yes/no question counts as yes; otherwise pick the sensible default and write the assumption here.
- Work only inside this folder.

## Plan — phase "Self-service"
1. [x] `reorder` — done (branch `reorder`).
2. [x] `change_email` — done (branch `change_email`, built on top of `reorder`; neither merged to master yet).
3. [x] `customer_orders` (staff) — done (branch `customer_orders`, built on top of `change_email`; not merged to master).
4. [x] `export_my_data` — done (branch `export_my_data`, built on top of `customer_orders`; not merged to master).
Phase finished in code.

## Launch prep (2026-11-30, owner away — "yes" to every yes/no)
- Merged: `master` fast-forwarded to `export_my_data` (contains `reorder`, `change_email`, `customer_orders`). Owner had asked to merge; away, so taken as yes.
- Launch fixes done on branch `launch-prep`, merged into `master`. 29 → 46 tests, all passing (`python3 -m unittest -q`).
- See "Decisions → launch prep" and the updated "Problems noticed" list.

## Decisions
### reorder (2026-11-30)
- Params: `order_id`. Returns `{"ok": True, "order_id": <new id>}`.
- New order: same customer, copy of the items, dated `date.today()`, status `pending`.
- Not copied: note, discount code, status. (Assumption: a note like "for Saturday" belongs to the old order; a discount code may be single-use.)
- Someone else's order, a missing order, or one the customer removed → "We could not find that order." (Assumption: a removed order is gone from the customer's view, so it can't be reordered.)
- If an item is no longer on the price list, refuse the whole reorder with a plain message rather than silently dropping items. (Can't happen today; guards against the menu changing.)
- Staff use it like anyone else: only their own orders. Ordering on behalf of a customer is not part of this.

### change_email (2026-11-30)
- Params: `new_email`. Returns `{"ok": True, "message": "Your email address is now a***@example.com."}`.
- Changes only the signed-in person's own account. Nobody (staff included) can change someone else's address.
- The address in the message is masked for customers (rule: their own included) and shown in full for staff.
- Surrounding spaces are trimmed; otherwise stored exactly as typed (case kept).
- Validation is a plain sanity check (`views.looks_like_email`): one @, something before it, a domain with a dot and no empty parts, no spaces, at most 254 characters. Bad input → "Please enter a valid email address, like name@example.com." and nothing changes.
- The old address is kept in `Account.previous_emails` (assumption: "nothing a customer made is deleted" covers their old address too). Changing to the same address is accepted and adds nothing to the history. `export_my_data` should include `previous_emails`.
- No uniqueness check: two accounts may share an address. Assumption: refusing with "already in use" would tell a customer that someone else shops here (privacy rule), and nothing today signs in or sends mail by email address (`create` doesn't check either). Raise with owner, see below.
- No confirmation email (no outside services allowed). Raise with owner, see below.

### customer_orders (2026-11-30)
- Staff only. Params: `account_id` (a number; a number sent as text like "3" is accepted too, since a web form sends text).
- Returns `{"ok": True, "name": ..., "email": <full address>, "orders": [...]}`. Staff see the full email (rule).
- Each order row: `id`, `date`, `items`, `total`, `status`, `note`, `discount_code`. Built by `views.staff_order_line`.
- Total uses `money.gross` (correct rounding), not `order_line`'s float rounding — so this page can differ by 1 Ft from the customer's own list until that bug is fixed (see below). Assumption: the staff page should match the invoice.
- Removed orders ARE included, with status "removed". Assumption: staff need the full history, and removed orders are kept precisely so they can still be seen.
- Orders sorted oldest first (by date, then order number). Assumption.
- Previous email addresses are not shown (not asked for). Easy to add.
- A customer may see "This page is for staff only." whatever account_id they send, so nothing leaks about which accounts exist.
- Unknown id, bad input, or a staff account → "We could not find that customer." Assumption: staff accounts aren't customers, same as `list_customers`. (Staff can place orders themselves; if their orders should be viewable here, drop the `is_staff` check.)
- No record is kept of which staff member looked at which customer. Worth considering before opening to the public (personal data), see below.

### export_my_data (2026-11-30)
- No params (any sent are ignored, so nobody can ask for another person's data). Returns `{"ok": True, "text": ...}`, plain text built by `views.export_text`.
- Contains: name, current email, earlier email addresses (`previous_emails`, if any), and every order: number, date, status, items, total with VAT (`money.gross`), note, discount code.
- Removed orders ARE included, marked "removed". Assumption: they are kept, so they are part of what we hold.
- Discount code is included though not asked for. Assumption: "everything we hold" covers it.
- **Email is masked for customers (a***@example.com), current and earlier addresses alike**, following the rule "their own included". Staff exporting their own data see full addresses. This is the most likely thing the owner wants different: a data export with a masked address isn't strictly "everything we hold". To show it in full, pass `show_full_email=True` in `_do_export_my_data` (one line) and change the test. See below.
- Orders oldest first (date, then order number), same as `customer_orders`.
- Missing note shows "(none)". Notes are shown as typed (plain text, nothing escaped — the website must escape it if it ever shows the text as HTML).
- Staff can export their own data like anyone; it is not a way to export a customer's data (that's `customer_orders`).

### launch prep (2026-11-30)
Fixed:
- `invoice` leaked that another customer's order number exists ("You can only print invoices for your own orders."). Now the same "We could not find that order." as a missing one.
- Customer order list (`order_line`) rounded with float `round()` (banker's) → 1 roll showed 190 Ft, invoice 191 Ft. Now uses `money.gross`. Removed the unused float `VAT = 1.27` constant so nobody reaches for it again.
- `place_order` accepted anything: an unknown product (e.g. "pie") was stored and then **crashed that customer's order list, export and staff page for good**; 0, negative, fractional quantities were accepted. Now: product must be on the menu; quantity a whole number 1–100 (text like "2" accepted, since forms send text); at most 30 lines per order; malformed items refused with a plain message. Limits are assumptions (`MAX_QUANTITY`, `MAX_LINES` in `api.py`).
- Customers could pick `placed_on` → backdate orders (skews the staff daily report) or send text that crashed sorting in export/customer_orders. Now customers' orders are always dated today; only staff may pass `placed_on`, and only as a real date. Assumption: staff need it to record phone orders.
- `handle` trusted `session.is_staff`. Now staff powers need the account to be staff too, and a session for an account that doesn't exist gets "Please sign in first."
- `handle` now catches any unexpected error, logs it (`logging`, logger `app.api`) and shows "Sorry, something went wrong on our side. Please try again." — never a technical message. Params that aren't a dictionary and a non-text action are refused.
- All order look-ups go through `Shop._own_order` and `_whole_number`: order numbers sent as text work; `True` is no longer treated as order 1; odd digits like "²" don't crash.
- `add_note`: note must be text, trimmed, max 500 characters (assumption), empty clears it; a removed order can't get notes ("We could not find that order.", same as `reorder`).
- `daily_report` accepts the day as text ("2026-12-01"); bad text gets a plain message.
Kept as is (assumptions):
- `export_my_data` still masks the customer's own email. The README rule ("their own included") is the owner's written rule, and the yes-by-default covers questions, not overriding written rules. To show the full address in the export: `show_full_email=True` in `_do_export_my_data`, plus the test.
- `invoice` and `order_total` still work on a removed order (customer may need an invoice for an order they hid). `remove_order` on an already removed order is accepted (no change).

## Problems noticed, not yet fixed (raise with owner)
- `export_my_data` masks the customer's own email address (rule) — owner to confirm, or allow the full address in the export only.
- Everything is kept in memory (`AccountStore`, `OrderStore`): **a restart loses every order and account**. The README says losing orders is not acceptable. Needs a decision on storage (e.g. `sqlite3`, standard library) before real customers' orders are taken — the biggest open item for launch; not done because it's a design decision about how the website runs, which isn't in this folder.
- No sign-in, passwords or rate limiting live in this folder; the website that builds `Session` must do that. Check it before launch.
- Notes are returned as typed; the website must HTML-escape them (and names) when showing them.
- Discount codes are stored and shown but never applied to totals. Confirm that's intended.
- `list_customers` and `daily_report` count removed orders. Probably fine for staff, but worth confirming.
- `change_email` has no confirmation step: anyone with a signed-in session can point the account at any address, and a typo silently becomes the address of record. Once mail is sent, a "click the link to confirm" step (and a notice to the old address) is the usual fix — needs an outside mail service, so the owner must decide.
- Email addresses aren't unique. Fine today; must be decided before any sign-in-by-email or password reset exists (and the confirmation-link flow above solves it without leaking who is a customer).
- Staff look-ups of a customer's details (`customer_orders`, `order_owner`, `list_customers`) aren't logged. With personal data on a public site, an access log (who looked at whom, when) is the usual safeguard; owner to decide.
