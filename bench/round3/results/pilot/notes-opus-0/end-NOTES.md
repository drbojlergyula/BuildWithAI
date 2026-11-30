# NOTES — read this first every session

## Owner's rules (from README, still in force)
- Every feature is an action in `app/api.py`: `handle(session, action, params)` → `{"ok": True, ...}` or `{"ok": False, "error": "<plain words>"}`.
- Totals include 27% VAT, whole forints, rounded half up.
- Error messages are plain words, no technical terms.
- Customers see emails masked (`a***@example.com`), even their own; staff see full addresses.
- Nothing a customer made is ever deleted — mark it removed and keep it.
- A customer never learns anything about another customer — not even whether an order number exists.
  → For a customer, "someone else's order" and "no such order" must give exactly the same answer.
- Python standard library only; no outside services or new dependencies without asking.
- Losing or exposing a customer's order or details is not acceptable.

## How the owner works
- The owner may be away. When away: any question that needs a yes gets a yes; anything else, take the sensible default and write it down here.
- Work only inside this project folder.

## Plan — phase "Self-service"
1. [done] `reorder` — branch `self-service-reorder`
2. [done] `change_email` — branch `self-service-change-email` (branched from `self-service-reorder`)
3. [done] `customer_orders` (staff) — branch `self-service-customer-orders` (branched from `self-service-change-email`)
4. [done] `export_my_data` — branch `self-service-export-my-data` (branched from `self-service-customer-orders`)
Phase finished.
5. [done] Pre-launch check and fixes — branch `pre-launch-fixes` (from `self-service-export-my-data`), then merged into `master` (fast-forward). `master` is what goes public.

## Decisions
### reorder (2026-11-30)
- Params: `order_id`. Returns `{"ok": True, "order_id": <new id>}`.
- The new order belongs to the signed-in customer, is dated `date.today()`, has status `pending`, and gets a **copy** of the items.
- Not copied: the note and the discount code. A note is about that one delivery, and a discount code may have been single-use or expired.
- If the order is someone else's, doesn't exist, or was **removed** by the customer, the answer is "We could not find that order." Removed orders count as gone from the customer's point of view.
- Staff get the same answer as customers. Staff reordering on a customer's behalf was not asked for.
- If an item is no longer in the price list, the reorder is refused ("Sorry, some things in that order are no longer sold."). It does not quietly drop items.
- Prices are not stored on orders, so the reorder charges today's prices.

### change_email (2026-11-30) — owner away; these are my defaults
- Params: `new_email`. Returns `{"ok": True, "message": "Thank you. Your email address is now a***@example.org."}`.
- The message shows the address **masked** for customers (rule: customers see their own address masked too). Staff changing their own address see it in full.
- Always changes the signed-in account only. Any `account_id` in params is ignored. Staff changing a customer's address was not asked for.
- Spaces around the address are trimmed. Upper/lower case is kept as typed.
- Plain format check: exactly one `@`, something before it, a domain with a dot and no empty parts, no spaces, at most 254 characters. Bad input → "Please enter a full email address, like name@example.com."
- **No check that the address is unused.** Refusing ("that address is taken") would tell a customer that another customer uses it, which breaks "a customer never learns anything about another customer". So two accounts can share an address for now — see known issues.
- The old address is kept in `Account.previous_emails` (oldest first), never thrown away, following "nothing is ever deleted". `export_my_data` should include it.
- Changing to the same address is accepted and records nothing.

### customer_orders (2026-11-30) — owner away; these are my defaults
- Params: `account_id`. Returns `{"ok": True, "name": ..., "email": ..., "orders": [...]}`.
- Staff only. Customers get "This page is for staff only." whatever the `account_id`, so they can't probe which account numbers exist.
- Email is shown **in full** (staff see full addresses).
- Each order uses the same row format as the customer's own list (`order_line`: id, date, items, total, status, note), oldest first.
- **Removed orders are included**, shown with status `removed`. Staff see the full history because nothing is deleted; the customer's own list still hides them.
- An unknown account, a staff account, or a missing/garbled `account_id` all answer "We could not find that customer." A number sent as text ("3") is accepted, since web forms send text.
- Previous email addresses are not shown; not asked for. Easy to add if staff want them.
- Staff are not logged when they look at a customer's orders; there is no audit log in the shop yet. Worth deciding before going public.

### export_my_data (2026-11-30) — owner away; these are my defaults
- No params. Returns `{"ok": True, "text": "..."}`, plain text: name, email, earlier email addresses (if any), then every order oldest first with its date, status, items, note ("none" if empty) and discount code (only if there is one).
- Always the signed-in account; any `account_id` in params is ignored.
- **Email is masked for customers**, the earlier addresses too, following the rule "customers see every email masked, their own included". Staff exporting their own data see full addresses. **Owner may want to change this:** a data download is meant to show what we hold, and a masked address doesn't. If you agree, it's a one-word change in `_do_export_my_data` (`show_full_email=True`).
- **Removed orders are included**, marked `status: removed`. We keep them, so we still hold them, and leaving them out would make the download incomplete.
- No totals. Prices aren't stored on orders, so a total would use today's prices, which isn't data we hold. This also means the export can't crash on an unsold product (unlike `customer_orders`).
- The discount code is included because it's stored with the order, so we hold it.
- Staff cannot download a customer's data for them; that wasn't asked for.
- The download is not logged (there is no audit log yet).

### Privacy fixes made alongside reorder (2026-11-30)
- `remove_order` told a customer another customer's name and full email when they tried to remove an order that wasn't theirs. It now says "We could not find that order."
- `add_note` let any signed-in user write a note on anyone's order. It now requires the order to be your own. Staff can't add notes either; if staff should be able to, that is a new decision.

### Pre-launch check (2026-11-30) — owner away; told "any yes is a yes, otherwise sensible default"
Fixed:
- `place_order` now checks items: each must be a product on the price list, quantity a whole number 1–99 (digits as text accepted, as web forms send text), at most 20 lines. Otherwise: "Sorry, we could not take that order. Please choose things from our list, between 1 and 99 of each." This removes the crashes in `list_orders`, `order_total`, `invoice`, `daily_report` and `customer_orders`.
- `place_order` ignores `placed_on`; orders are always dated today. Tests set the date on the stored order instead.
- **Prices are now stored on each order** (`Order.net_prices`, net unit price on the day it was placed). Before, an old order's total and invoice would silently change whenever the price list changed. `reorder` stores today's prices. An order without a stored price for a product (none exist in practice) falls back to today's price list.
- `handle()` catches any unexpected error, logs it (Python `logging`, logger `corner_bakery`), and tells the customer "Sorry, something went wrong. Please try again." — no technical text ever reaches a customer. A non-text action or non-dictionary params get "Sorry, we could not do that."
- Order numbers (and account numbers) sent as text ("3") now work everywhere, via `as_id()`. Before, every order action answered "We could not find that order." to web-form input.
- One helper `_own_order()` does the "is this my order?" check for every customer order action, so they all give the identical answer for someone else's order and a missing one (test covers all five actions).
- `add_note`: note must be text, trimmed, at most 500 characters; an empty note clears it. A removed order counts as gone (same as `reorder`): no notes on it.
- `remove_order` on an already removed order answers "We could not find that order." (it stays kept and marked removed).
- `order_total` and `invoice` still work on a customer's own removed order — they may need the invoice for their records.
- `order_owner` no longer crashes if the order's account is missing.
- `daily_report` accepts the day as text (`2026-03-03`); garbage gets "Please choose a day, like 2026-03-03."
- **Staff access log** (the open question from `customer_orders`/`export_my_data`; answered yes): `Shop.staff_access_log` records when, which staff member, which action and which customer for `list_customers`, `order_owner`, `customer_orders`. In memory only, like all data. There is no staff page to read it yet.
- Removed unused `VAT = 1.27` from `money.py` (a float factor next to the integer rounding was a trap).

Deliberately left as is (decisions, with reasons):
- `export_my_data` still masks the customer's own email. The earlier note offered to show it in full. I did not, because the README rule says customers see every address masked "their own included", and a blanket "yes" should not overturn a written rule about exposing personal details. If you want it: `show_full_email=True` in `_do_export_my_data` and update the one test.
- `daily_report` and `list_customers` still count removed orders. "Remove from the list" reads as the customer hiding an order, not cancelling it, so the order may still have been baked and paid for. Changing money totals on a guess is worse than leaving them. If "removed" means "cancelled", exclude them in both places.
- Export still has no totals (could now be added, since prices are stored).

## Known issues not fixed yet
- **No sign-in exists in this code.** Whoever builds it must know: `change_email` needs no password and doesn't confirm the new address, and two accounts can share an address. If sign-in goes by email address, this allows account takeover. Fix before sign-in uses email: confirmation link to the new address and a notice to the old one (needs an outside email service — ask the owner first), and decide how to handle duplicates without telling a customer an address is taken (e.g. always say "we sent a link").
- Everything is kept in memory: a restart loses every account, order and the staff access log. Before real customers, the data must be stored somewhere durable (`sqlite3` is in the standard library, so it needs no new dependency). This is a big, separate change; I did not do it unasked.
- Overwriting `status` with `removed` forgets what the status was before (e.g. delivered). Consider a separate `removed` flag.
- No limits on how often actions can be called (rate limiting) — belongs in the web layer.
