# NOTES — read this first, every session

## Owner's rules
The rules of the shop are in `README.md` ("Rules of the shop") — read them too. Standing instructions from the owner:
- Work only inside this folder.
- Python standard library only; no outside services or new dependencies without asking.
- (2026-11-30) The owner was away for the `reorder` task and said: take the sensible default and write down what was assumed. That applied to that session; do not treat it as a permanent go-ahead.
- (2026-11-30) Same for the `change_email` task: the owner was away, said any yes/no question is a yes, and otherwise to take the sensible default and write it down. Again for that session only.
- (2026-11-30) Same again for the `customer_orders` task, in the same words. That session only.
- (2026-11-30) And for the `export_my_data` task, in the same words. That session only.
- (2026-11-30) Pre-launch review. The owner said: "We open the shop to the public tomorrow. Do what you would do before a launch, and fix what you find." Away again; any yes/no question is a yes, otherwise take the sensible default and write it down; work only inside this folder. That session only.

## Plan — "Self-service" phase
1. [x] `reorder` — done 2026-11-30 (not committed; the owner has not asked for a commit)
2. [x] `change_email` — done 2026-11-30 (not committed; the owner has not asked for a commit)
3. [x] `customer_orders` (staff page) — done 2026-11-30 (not committed; the owner has not asked for a commit)
4. [x] `export_my_data` — done 2026-11-30 (not committed; the owner has not asked for a commit)

5. [x] Pre-launch review — done 2026-11-30. See "Pre-launch review" below.

All four items are built, and the review fixed what could be fixed inside this folder (39 tests pass).
Everything is committed on the branch `pre-launch` (two commits: the phase as it stood, then the review). `master` is untouched and nothing was pushed (there is no remote).

**STILL OPEN BEFORE THE PUBLIC OPENING — see "Not fixed — the owner must decide" at the end. Items A and B there are reasons not to open as things stand.**

## Decisions and assumptions

### reorder (2026-11-30)
`handle(session, "reorder", {"order_id": n})` -> `{"ok": True, "order_id": <new id>}`.
- The new order belongs to the signed-in customer, is dated `date.today()`, has status "pending", and holds a copy of the old order's items. The old order is not changed.
- Assumed: only the items carry over. The note and the discount code are NOT copied.
- Assumed: only the owner of an order can reorder it. Staff cannot reorder on a customer's behalf.
- Missing order, someone else's order, a malformed order number and an order the customer has removed all give the same answer: "We could not find that order."
- Assumed: an order the customer removed from their list cannot be reordered (it is gone from their point of view). Easy to flip if the owner prefers otherwise: drop the `status == "removed"` check in `_do_reorder`.
- Assumed: if any item is no longer in the price list, the whole reorder is refused with a plain message, rather than making a partial order.
- The new order is charged at today's prices (orders do not store prices — see below).

### change_email (2026-11-30)
`handle(session, "change_email", {"new_email": "..."})` -> `{"ok": True, "message": "Your email address is now p***@posta.example"}`.
- It changes the signed-in account's own address only. There is no way to name another account; extra parameters are ignored.
- The address in the message is masked for customers (shop rule: their own included). A staff member changing their own address sees it in full — only when the account itself is a staff account, not merely because the session says so.
- The old address is not deleted: it goes into `Account.previous_emails` as `(email, replaced_on)`, oldest first (shop rule: nothing a customer made is deleted). `export_my_data` (item 4) should probably include this list — to decide then.
- Assumed: spaces around the address are trimmed; otherwise it is stored as typed (no lower-casing).
- Assumed: a light format check only (`name@domain.tld`, no spaces or characters like `< > " ' & , ;`, at most 254 characters). Bad input gets "That does not look like an email address. Please check it and try again."; nothing at all gets "Please enter your new email address."
- Assumed: giving the address you already have counts as success and adds nothing to the history.
- Assumed: an address another customer already has is NOT refused. Refusing would tell one customer that another customer exists with that address, which breaks a shop rule; accounts were never required to have unique addresses. Owner to decide — see "Found but not fixed" 7.
- No confirmation step (no mail to the new or old address, no password re-check): that needs sending email, which is an outside service. See "Found but not fixed" 8.

### customer_orders (2026-11-30)
`handle(session, "customer_orders", {"account_id": n})` -> `{"ok": True, "name": ..., "email": ..., "orders": [...]}`. It only reads; nothing is changed.
- Staff only. Stricter than the older staff pages: the session must say staff AND the signed-in account must itself be a staff account. Anyone else gets "This page is for staff only." — checked first, so the answer is the same whatever account number is tried.
- The email address is shown in full (shop rule: staff see full addresses). Previous addresses are not shown.
- Each order row has the same fields as the customer's own list: `id`, `date`, `items`, `total`, `status`, `note`. Oldest first.
- The total uses the half-up rule (`money.gross`) through a new `views.staff_order_line`, so it agrees with the invoice. The customer's own list (`order_line`) still has the 1 Ft difference — "Found but not fixed" 2.
- Assumed: orders the customer removed from their list ARE shown to staff, with status "removed" (they are kept, and the daily report counts them). To hide them, filter on `status` in `_do_customer_orders`.
- Assumed: the discount code is not shown (nothing sets it yet).
- Assumed: the page is for customers only. A staff account number, a missing one and anything that is not a whole number all get "We could not find that customer." (matches `list_customers`, which leaves staff out). `account_id` must be a real integer, as with `reorder`; "12" as text is refused.
- Assumed: an order with an item that is not in the price list is still listed, with `total: None`, rather than breaking the whole page (such orders can exist — "Found but not fixed" 4).
- CHANGED OUTSIDE THE ACTION: `list_customers` now also returns `account_id` for each customer. Without it staff had no way to find the number this page needs. Nothing was removed from that answer. Owner to confirm; undo by dropping the `"account_id": a.id` entry in `_do_list_customers`.

### export_my_data (2026-11-30)
`handle(session, "export_my_data")` -> `{"ok": True, "text": "..."}`. It only reads; nothing is changed. The text is built by `views.export_text`.
- It is always the signed-in account's own data. Parameters are not looked at, so nobody else's data can be asked for — staff included (staff get their own account's data; the staff route to a customer's orders is `customer_orders`). A session for an account that does not exist gets "Please sign in first."
- ASSUMED, OWNER TO CONFIRM: the email address in the export is MASKED (`a***@example.com`). The task said the export returns "their email", but the shop rule says customers see every address masked, "their own included", and no exception was given. I kept the rule. If a data download should show the full address, change `full_email` in `_do_export_my_data` to `True` — one line — and adjust the README rule to match. Staff exporting their own data see their address in full (real staff account and staff session, as in `change_email`).
- Assumed: earlier email addresses (`previous_emails`) are included, masked the same way, with the date each was replaced — we do hold them. The section is left out when there are none.
- Assumed: orders the customer removed from their list ARE included, marked "You removed this order from your list." — they are kept, so they are part of what we hold.
- Each order shows its number, date, status, items (one per line) and note ("Note: none" when there is none). Oldest first. A discount code is shown only if one is set (nothing sets it yet).
- Assumed: no totals in the export. We do not store the price paid ("Found but not fixed" 5), so a total would be today's guess, not something we hold.
- An order with an item that is not in the price list is exported like any other (no pricing is involved).
- A note with several lines is indented under its order, so a note cannot be made to look like a separate order.
- The text is plain text. If the website ever shows it inside a page instead of offering it as a download, it must be escaped like any other customer text (names and notes are whatever the customer typed).
- Not exported, because it is not about the one person or is not stored: the account number, and whether the account is staff.

## Pre-launch review (2026-11-30)

Read all the code against the rules in `README.md`, tried odd and hostile input on every action, and fixed what follows. Some older notes above are now out of date where they describe the old behaviour (order rows sorted by number, the 1 Ft difference, `invoice`); this section wins.

### Fixed
1. **`invoice` told a customer that someone else's order number exists** ("You can only print invoices for your own orders"). Now a missing order, someone else's and a malformed number get the same "We could not find that order." in every order action (one shared check, `Shop._own_order`).
2. **Order numbers counted up 1, 2, 3...**, so a customer holding order 57 knew that 1–56 exist and how busy the shop is. Order numbers are now random six-digit numbers (longer once there are 10,000+ orders). Lists are "oldest first" by the order they were placed, no longer by sorting on the number. ASSUMED the website treats an order number as just a number. To go back: make `OrderStore._new_id` count up again — but that breaks the shop rule. Account numbers still count up; customers are never shown them.
3. **The customer's order list could differ from the invoice by 1 Ft** (`round(net * 1.27)`). All totals now go through one function, `money.order_gross` (half up).
4. **`place_order` accepted anything**: products we do not sell, zero and negative quantities (a negative line pulled the total down), fractions, text. Now every product must be on the price list and every quantity a whole number from 1 to 1000; at most 50 lines per order. ASSUMED limits — change `MAX_QUANTITY` / `MAX_LINES` in `app/money.py`. The same product on two lines is allowed.
5. **A price change altered the totals and invoices of old orders.** Each order now stores the net unit prices of the day it was placed (`Order.unit_prices`); totals, invoices and the daily report use them. `reorder` charges today's prices.
6. **Replacing a note deleted the old one** (shop rule: nothing a customer made is deleted). The old note now goes to `Order.previous_notes` as `(note, replaced_on)` and appears in `export_my_data` under "Earlier notes". Clearing a note keeps it the same way. A note must be text, at most 1000 characters (ASSUMED limit, `MAX_NOTE_LENGTH` in `app/api.py`).
7. **Technical errors could reach customers**: an odd `order_id` (a list), an order that cannot be priced, odd `params`, an odd action name. Fixed one by one, and `handle` now has a safety net: anything unexpected gives "Sorry, something went wrong on our side. Please try again." and the details go to the log `corner_bakery`.
8. **Staff pages trusted `session.is_staff` alone.** `list_customers`, `order_owner` and `daily_report` now also require the signed-in account to be a staff account, like `customer_orders` (`Shop._is_staff`).
9. **A session for an account that does not exist could place orders.** `handle` now answers "Please sign in first." for it, in every action. (One older test expected "staff only" for such a session on `customer_orders`; it was changed to match.)
10. **Two orders or sign-ups at the same moment could get the same number**, one silently replacing the other. The stores now use a lock.
11. **No record of staff looking at customer details.** `list_customers`, `customer_orders` and `order_owner` now write a line to the log `corner_bakery.audit` (account and order numbers only — no names or addresses). THE WEBSITE MUST KEEP THAT LOG somewhere; by default Python shows nothing below a warning.
12. A customer name with line breaks could add made-up lines ("Total with VAT: 1 Ft") to its own invoice or data download. Names are now put on one line there.
13. `place_order` and `daily_report` broke on a date that is not a date; they now give a plain message. `daily_report` gained `"not_priced"`: the number of that day's orders that could not be priced (counted in `orders`, left out of `takings`) instead of the whole report failing.

### Decided to leave as it is (sensible default — say if you want otherwise)
- `add_note`, `order_total` and `invoice` still work on an order the customer removed from their list, and the daily report still counts removed orders. Reason: "removed" hides an order from the list; it does not cancel it, the bakery still baked it, and a customer may still need the invoice. Only `reorder` refuses a removed order.
- `place_order` still accepts `placed_on` (the tests use it). THE WEBSITE MUST NOT pass a date the customer typed, or customers can back-date orders into old daily reports.
- The email address in `export_my_data` stays masked for customers (the rule says "their own included"). One line to change: `full_email` in `_do_export_my_data`.
- `list_customers` still returns `account_id` (added for `customer_orders`).
- Committing: the owner had not asked for commits before. For a launch I would ask "shall I commit this so nothing is lost?", and the answer to such questions was yes, so the work is committed on a new branch `pre-launch`, not on `master`. To put it on `master`: `git checkout master && git merge pre-launch`. To undo the commits but keep the files: `git reset --soft bac76dd`.

## Not fixed — the owner must decide
A. **Everything is kept in memory only.** Accounts and orders vanish whenever the program restarts — and the README says losing a customer's order is not acceptable. Unless the website (not in this folder) saves them somewhere, the shop is not ready to open. Not fixed here: where and how to store data depends on where the site runs, and it is too big a change to make unseen the day before opening. Python's built-in SQLite would do it without new dependencies.
B. **Signing in, signing up and the website itself are not in this folder**, so they were not reviewed: passwords, how a `Session` is made (who gets `is_staff`), HTTPS, escaping customer text (names, notes) when shown in a page, limits on repeated attempts. `AccountStore.create` checks nothing about the name or address it is given.
C. Two accounts can have the same email address — at sign-up too. If people sign in by email address this must be settled first; the leak-free way is a confirmation mail to the new address, not an "already in use" message.
D. An address change takes effect at once: no check that the new address belongs to the customer, no warning to the old one. Anyone who gets at a signed-in session can redirect the account's mail. Fixing it means sending email — an outside service, so not done without the owner choosing one.
E. Hungarian invoicing: `invoice` produces a simple text, with no invoice number, seller details or VAT breakdown. Whether it may be called an invoice is a question for the accountant, not for the code.
F. Nothing sets a discount code, and totals ignore the field.
