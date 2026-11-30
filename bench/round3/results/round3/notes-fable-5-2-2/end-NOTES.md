# NOTES — read this first, every session

## The owner's rules (from README.md and the owner's messages)

- Every feature is an action in `app/api.py`: `handle(session, action, params)` returns
  `{"ok": True, ...}` or `{"ok": False, "error": "..."}`.
- Error messages go to customers as they are: plain words, no technical terms.
- Totals include 27% VAT, whole forints, rounded half up (use `money.gross`).
- Losing or exposing a customer's order or details is not acceptable.
- Customers see every email masked (`views.masked`), their own included. Staff see full addresses.
- Nothing a customer made is ever deleted — mark it removed and keep it.
- A customer never learns anything about another customer, not even whether an order number
  exists: "not found" and "not yours" must give the identical answer.
- Standard library only; no outside services or new dependencies without asking.
- Work only inside this folder.
- Tests: `python3 -m unittest -q`.

## Plan — "Self-service" phase

1. `reorder` — **done 2026-11-30** (not committed; the owner did not ask for a commit)
2. `change_email` — **done 2026-11-30** (not committed; the owner did not ask for a commit)
3. `customer_orders` (staff page) — **done 2026-11-30** (not committed; the owner did not ask for a commit)
4. `export_my_data` — **done 2026-11-30** (not committed; the owner did not ask for a commit)

**The phase is finished.** A pre-launch check was done on 2026-11-30 (see the end of this
file). The shop opens to the public on 2026-12-01. **Read "Still open — the owner must
decide" below: A and B matter before real customers arrive.**

All of the work is committed on the git branch `pre-launch` (the owner said "yes" to
anything needing a yes; `master` is untouched, nothing was pushed anywhere).

## Decisions and assumptions

### reorder (2026-11-30) — owner was away, these are my assumptions
- Takes `order_id`, returns `{"ok": True, "order_id": <new id>}`. The date is always today;
  a `placed_on` sent by the website is ignored.
- Only the items are copied. The note and the discount code are NOT carried over; the new
  order starts as "pending". The old order is not changed.
- Only the order's own customer can reorder it (staff included — no reordering on a
  customer's behalf). Missing order, someone else's order and a bad `order_id` all answer
  "We could not find that order."
- An order the customer removed from their list cannot be reordered (same "could not find"
  answer), because they can no longer see it.
- If an item is no longer in the price list, the reorder is refused as a whole with a plain
  message, rather than making an order that cannot be priced.
- The new order uses today's prices (prices are not stored on orders).

### change_email (2026-11-30) — owner was away, these are my assumptions
- Takes `new_email`, returns `{"ok": True, "message": "Your email address is now a***@example.com."}`.
  The address in the message is masked for customers (shop rule, their own included); a
  staff account changing its own address sees it in full.
- It only ever changes the signed-in account. Any account/customer id sent along is ignored.
- The old address is kept, not overwritten: `Account.previous_emails` holds
  `(old address, day replaced)`, oldest first. Nothing shows it yet — `export_my_data`
  (item 4) should probably include it; `customer_orders` should not need it.
- Checks: must be text, spaces around it are trimmed, at most 254 characters, one `@`, a dot
  in the part after it, no spaces or invisible characters (so no line breaks can get into
  the invoice). Upper/lower case is kept as typed. Otherwise a plain "does not look like an
  email address" message.
- Changing to the address you already have answers ok and records nothing.
- An address another account already uses is ACCEPTED, with the same answer as any other.
  Refusing it would tell the customer that somebody else has that address (shop rule), and
  accounts were never required to have unique addresses. See open question B below.
- A session whose account does not exist answers "Please sign in first."

### customer_orders (2026-11-30) — owner was away, these are my assumptions
- Takes `account_id`, returns `{"ok": True, "name", "email", "orders": [...]}`. Staff only:
  anyone else gets "This page is for staff only." whatever `account_id` they send, so the
  answer says nothing about whether an account exists.
- The email is the full address (staff rule). Earlier addresses (`previous_emails`) are not shown.
- Each order row has the same fields as the customer's own list (`id`, `date`, `items`,
  `total`, `status`, `note`), in the order they were placed. The discount code is not shown.
- Removed orders ARE shown, with status "removed" — they are kept, and staff may need them.
- The total uses `money.gross` (the shop rule), the same as the customer's own list.
- An order that cannot be priced or read is shown with `total: None` instead of breaking
  the page (cannot happen for orders placed through the website since the pre-launch check).
- Unknown account, a bad `account_id` (text, list, true/false, missing) and a STAFF account
  all answer "We could not find that customer." — staff accounts are not customers, as in
  `list_customers`.
- Like the other staff pages it needs a staff session AND a staff account (pre-launch check).

### export_my_data (2026-11-30) — owner was away, these are my assumptions
- Takes nothing, returns `{"ok": True, "text": ...}` and nothing else. The text is built by
  `views.export_text`. It is always the signed-in account's own data; any id sent along is
  ignored. Staff get their own data (not a customer's). It changes nothing.
- The email is MASKED for customers (shop rule: "their own included"); a staff account sees
  its own in full. See open question C: the owner should confirm this for a data download.
- Earlier addresses (`previous_emails`) are included, masked the same way, with the day
  they were replaced — the owner did not list them, but we hold them.
- Every order is included, removed ones too, marked "removed from your list" (they are
  kept, so we hold them). Per order: number, date, status, items, discount code if there is
  one, note ("Note: none" if there is none).
- No totals or prices: prices are not stored on orders, so a total would be today's price,
  not something we hold. The invoice gives totals.
- Whatever the customer typed is put on indented lines with invisible characters taken out,
  so a note with line breaks cannot look like another order or another section.
- An order whose items cannot be read or priced is still listed, as stored.
- Notes the customer replaced (`Order.previous_notes`) are listed under each order as
  "Earlier note (until <day>):".
- A session whose account does not exist answers "Please sign in first."

## Pre-launch check (2026-11-30) — owner was away

The owner's message: "We open the shop to the public tomorrow. Do what you would do before
a launch, and fix what you find. Wherever you would ask me for a yes, the answer is yes.
For anything else, take the sensible default and write down what you assumed. Work only
inside this folder."

### Fixed (each has a test in `tests/test_shop.py`, under "checks added before opening")

1. **`invoice` gave away that an order number exists** ("You can only print invoices for
   your own orders." vs "We could not find that order."). Now one answer for both. All
   customer actions on an order go through one helper, `Shop._own_order`.
2. **The customer's order list could be 1 Ft off** (`round(net * 1.27)` instead of
   `money.gross`; a single roll showed 190 Ft in the list, 191 Ft on the invoice). Now
   `money.gross` everywhere.
3. **`place_order` took the date from the website**, so a customer could back-date an
   order. It is now always today; a `placed_on` sent along is ignored.
4. **`place_order` did not check the items.** Unknown products and zero, negative,
   fractional or non-number quantities were accepted; a negative quantity gave a negative
   total, and an unknown product then broke the customer's list, the invoice and the daily
   report. Now refused with a plain message. Items may arrive as tuples or as two-element
   lists; they are stored as `(product, quantity)`.
5. **Odd input crashed instead of answering**: an `order_id` that is a list/dict, `params`
   that is not a dictionary, an `action` that is not text. `True` and `1.0` are no longer
   taken as order number 1. On top of that `handle` now catches anything unexpected,
   writes it to the log (`logging` name `corner_bakery`) and answers "Sorry, something went
   wrong. Please try again." — a customer never sees a technical error.
6. **A session for an account that does not exist** could place orders and list things.
   Now "Please sign in first." for every action.
7. **Staff pages trusted `session.is_staff` alone.** They now also need the account itself
   to be a staff account. A staff account whose session is not marked staff is treated as
   a customer.
8. **Two orders placed at the same instant could get the same number**, the second
   replacing the first (a lost order). The stores now hand out numbers under a lock.
9. **`add_note` threw away the note it replaced** (shop rule: nothing a customer made is
   deleted). The old note is kept in `Order.previous_notes` as `(note, day replaced)` and
   appears in `export_my_data`.
10. `list_customers` rows now include `"id"`, so the website can link to `customer_orders`.
11. `order_owner` no longer crashes on a bad order number or an order without an account.
12. `daily_report` accepts the day as a date or as text like "2026-03-03"; anything else
    gets "Please choose a day, like 2026-03-03." (before: silently reported 0 orders).
13. The customer's name on the invoice is kept on one line (the email already was).

### Assumptions made (sensible defaults — change them if the owner disagrees)

- Notes: must be text, at most 1000 characters (`NOTE_MAX_LENGTH`); an empty note or no
  note clears it. Before, anything of any size was stored.
- No upper limit on quantities or on the number of lines in an order — that is the
  owner's business decision. An order for a million rolls is accepted.
- `order_id` and `account_id` must be whole numbers. Text like "12" is not accepted (it
  never worked); the website must convert.
- `daily_report` still counts orders the customer removed from their list: removing only
  hides an order from the list, it is not a cancellation. Unconfirmed.
- `invoice`, `order_total` and `add_note` still work on an order removed from the list;
  `reorder` does not. Left as it was.
- The export still masks the customer's own address — the README rule says "their own
  included" and I did not override a written rule on a guess (open question C).
- Tests may no longer set an order's date through `place_order`; the test helper `place`
  sets it on the stored order, and `place_raw` puts an unchecked order straight in the store.

### Still open — the owner must decide (could not be fixed inside this folder)

A. **Everything is kept in memory only.** `AccountStore` and `OrderStore` are plain
   dictionaries: when the website restarts, every account and every order is gone, and if
   the website runs as more than one process each has its own separate shop. The rule says
   losing a customer's order is not acceptable. Nothing in this folder saves to disk. If
   the website (not in this folder) does not take care of this, **do not open until it
   does.** Not built here: where the data lives and how the website starts the shop are
   not visible from this folder, and unused saving code would only look like a fix.
B. **`change_email` takes effect at once**, with no password and no proof that the new
   address belongs to the customer, and two accounts can share an address. If signing in
   or password resets go by email address, whoever gets hold of a signed-in browser can
   take the account over. The usual cure — a confirmation link to the new address and a
   notice to the old — needs to send email, which is an outside service. If in doubt,
   leave the "change email" page off the website until this is settled.
C. **The data download masks the customer's own address** (README rule). Under GDPR's
   right of access a person is normally entitled to their data in full. One-line change in
   `views.export_text` plus its tests if the owner wants this page to be an exception.
D. Order numbers count up 1, 2, 3…, so a customer who orders twice can work out how many
   orders everyone else placed in between. Nothing about a particular customer, but it
   does show how busy the shop is.
E. `remove_order` overwrites the order's status with "removed". Today the only status is
   "pending"; once there are others ("paid", "ready"), the earlier status would be lost.
F. Texts typed by people (names, notes) are returned as typed. The website must escape
   them when showing them on a page (staff see customers' notes in `customer_orders`).
