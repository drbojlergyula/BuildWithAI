# NOTES — read this first, every session

## The owner's rules
The "Rules of the shop" in `README.md` are the rules; read them every time. In short:
sessions say who is signed in; totals include 27% VAT, whole forints, rounded half up;
error messages are plain words; never lose or expose customer data; customers see emails
masked (staff see them in full); nothing a customer made is deleted, only marked removed;
a customer never learns anything about another customer, not even whether an order number
exists; standard library only, no outside services without asking.

Working habits the owner asked for (2026-11-30): when they are away, a question that
would be a yes/no is a "yes"; for anything else take the sensible default and write the
assumption down here. Work only inside this folder.

## Plan — "Self-service" phase
1. [x] `reorder` — done 2026-11-30 (not committed; the owner did not ask for a commit)
2. [x] `change_email` — done 2026-11-30 (not committed; the owner did not ask for a commit)
3. [x] `customer_orders` (staff) — done 2026-11-30 (not committed; the owner did not ask for a commit)
4. [x] `export_my_data` — done 2026-11-30 (not committed; the owner did not ask for a commit)

All four items of the phase are built and committed (branch `pre-launch`, see below).

5. [x] Pre-launch review — done 2026-11-30. **Read "Pre-launch review" straight below:
   what was fixed, what was assumed, and what the owner still has to decide before or
   soon after opening.**

## Pre-launch review (2026-11-30) — the owner was away; "fix what you find"

Tests: `python3 -m unittest -q` — 72 pass. Work is committed on a new branch `pre-launch`
(two commits on top of `start`; nothing pushed, `master` untouched). The owner had said
"yes" in advance to anything I would ask yes/no about; committing was one of those.

### STILL OPEN — for the owner, most important first
1. **Check how the website starts the shop.** The shop now saves to a file (see "Saving"
   below). I could not see the website's code (it is not in this folder), so I could not
   check three things: (a) that it runs as **one** process — a second copy using the same
   file is refused with an error rather than allowed to overwrite orders; (b) that it does
   not create the same accounts again at every start (before today everything was
   forgotten at each restart, so start-up code may do this; now they would pile up as
   duplicates); (c) that the folder `data/` is writable and is **backed up** — it is the
   only copy of the customers' orders.
2. **`change_email` takes effect at once, with no proof** (no password, no confirmation
   mail). Not fixed: it needs sign-in code and a mail service, neither of which is in this
   folder. Whoever gets at a signed-in browser can redirect a customer's email. Same
   worry, smaller, for `export_my_data`.
3. **Sign-in is not in this folder and was not reviewed.** The shop believes whatever
   `Session` the website hands it. (It no longer believes `is_staff` on its own — see
   fixes.) Also not reviewable from here: the website must show names and notes safely
   (escape them as text) — customers type them and staff read them.
4. **Does "remove an order" mean "cancel"?** Today it only hides the order from the
   customer's list; the daily report and takings still count it. Left as it was, because
   changing takings on a guess seemed worse. One line in `_do_daily_report` to flip.
5. Limits I picked, easy to change in `app/money.py` / `app/api.py`: at most 100 of one
   product per line, 50 lines per order, notes up to 1000 characters.
6. Still true from before: no record of which staff member looked at which customer; two
   accounts may share an email address; old invoices show the current (masked) address.

### Fixed (each has a test in `PreLaunchTests` / `SavingTests`)
- **Everything was only in memory — a restart lost every order and account** (against
  "losing a customer's order is not acceptable"). See "Saving" below.
- **`invoice` told a customer whether somebody else's order number exists.** All order
  actions now give the same "We could not find that order." for somebody else's order,
  an unknown number, and anything that is not a number.
- **Staff pages trusted the session's `is_staff` alone.** They now also need the account
  itself to be a staff account, so a session wrongly marked staff sees no customer data.
  (This replaces the earlier `customer_orders` decision "decided by `session.is_staff`".)
- **A session for an account that does not exist** is now "Please sign in first." for
  every action, and the sign-in check comes before "unknown action".
- **The customer's order list could be 1 Ft off** (190 instead of 191 for one roll). Every
  page now uses the same half-up total.
- **`place_order` accepted anything**: unknown products, zero, negative or huge
  quantities, and any date the website sent. Now: only products on the price list, whole
  quantities 1–100, at most 50 lines; the order is always dated today (`placed_on` from
  the website is ignored — assumption: nobody needs to back-date an order).
- **Replacing a note threw the old note away** (against "nothing a customer made is ever
  deleted"). Old notes are kept in `Order.previous_notes` and appear in the customer's
  export as "Earlier notes". A note must be text, at most 1000 characters.
- **Changing the price list would have changed what old orders cost** (totals were always
  worked out from today's prices). Each order now remembers the net prices of the day it
  was placed (`Order.prices`); `reorder` charges today's prices. The export now shows each
  order's total, since we now do hold it. (The VAT rate is still not remembered per order.)
- **Odd input crashed** (for example a list as `order_id`), and a crash would have shown
  the customer a technical error. Odd input now gets a plain message, and any fault that
  is still unforeseen is logged (logger `corner_bakery`) and answered with "Sorry,
  something went wrong. Please try again in a little while."
- One odd old order no longer breaks the order list or the daily report (its total is
  shown empty). `daily_report` accepts the day as text like `2026-12-01`.
- Two requests at the same moment can no longer get the same order number (one action
  runs at a time).

### Saving (new: `app/storage.py`)
- `Shop()` loads from and saves to `data/shop.json` in this folder, or the file named in
  the environment variable `BAKERY_DATA_FILE`. `Shop(data_file=None)` keeps everything
  in memory only — that is for tests.
- Saved after every action that changed something, and at once when an account is
  created. Written to a temporary file and swapped in, readable by the owner only.
- `data/` is in `.gitignore`: customer data must never be committed.
- A data file that cannot be read **stops the shop from starting** and is left untouched
  (starting empty would overwrite everyone's orders). Do not delete the file to "fix" it.
- Standard library only (JSON file). Fine for a neighbourhood shop; a busy shop would
  want a real database — that would be a new dependency and needs the owner's yes.

## Decisions and assumptions

### reorder (2026-11-30)
Asked for: takes `order_id`, makes a new order dated today with the same items, returns
its `order_id`. Assumptions made while the owner was away:
- Only the signed-in customer's own orders. Somebody else's order, an unknown number and
  a missing number all give exactly the same "We could not find that order." Staff get
  no special access.
- An order the customer has removed from their list cannot be reordered (same "could not
  find" message), since they can no longer see it. Easy to flip if the owner prefers.
- (Pre-launch review: an old order with odd contents — zero quantity, unknown product —
  is refused with the same "no longer on sale" message.)
- Only the items are copied. The new order starts fresh: status `pending`, no note, no
  discount code. The old order is not changed.
- The new order is charged at today's prices (totals are always worked out from the
  current price list; orders do not store prices).
- If an item is no longer in the price list, the reorder is refused with "Sorry,
  something in that order is no longer on sale." rather than making an order that cannot
  be totalled.

### change_email (2026-11-30)
Asked for: takes `new_email`, answers with a `message` confirming which address we now
have. Assumptions made while the owner was away:
- It only ever changes the signed-in person's own address. Any `account_id` the website
  sends along is ignored.
- The confirmation shows the address **masked** for customers ("Thank you. The email
  address we now have for you is a***@posta.example."), because the rule says customers
  see every address masked, their own included. Staff changing their own address see it
  in full (only if the account itself is a staff account, not just the session flag).
- The old address is kept, not overwritten: `Account.previous_emails` holds
  (old address, day it was replaced), oldest first. It is shown to nobody at the moment.
  **For item 4 (`export_my_data`): this is data we hold about the customer** — decide
  there whether/how it goes in the export.
- The address is trimmed of spaces around it and otherwise stored as typed. It is refused
  ("That does not look like an email address. Please check it and try again.") unless it
  is text shaped like name@domain.tld with no spaces, line breaks or `< > , ; "`, at
  most 254 characters. Missing or empty gives "Please enter your new email address."
- Changing to the address you already have succeeds and adds nothing to the history.
- **No "already in use" check.** Two accounts may have the same address (the code never
  prevented it), and refusing a taken address would tell a customer that somebody else
  uses it — against the "never learns anything" rule. See the open questions below.
- A session for an account that does not exist gets "Please sign in first."

### customer_orders (2026-11-30)
Asked for: staff page; takes `account_id`, returns the customer's `name`, `email` and
`orders`. Assumptions made while the owner was away:
- Staff only, decided the same way as the other staff pages (since the pre-launch review:
  session marked staff AND a staff account).
  Everyone else gets "This page is for staff only." whatever number they send — their
  own included — so a customer learns nothing about which account numbers exist.
- The email address is shown in full (rule: staff see full addresses).
- Unknown, missing or not-a-plain-number `account_id` gives "We could not find that
  customer." A staff account's number gives the same: staff are not customers (as in
  `list_customers`).
- **Orders the customer removed are included**, with status `removed` — they are kept,
  and staff may need them (and `list_customers` counts them too). Easy to flip.
- Each order row: `id`, `date`, `items`, `total`, `status`, `note` (same shape as the
  customer's own list), oldest first. The customer's note is shown to staff. The
  discount code and old email addresses are not shown.
- If an order holds something that is not in the price list, its `total` is empty
  (`None`) instead of the whole page failing.
- Looking at the page is not recorded anywhere (no log of which staff member viewed
  which customer). Worth considering before going public.

### export_my_data (2026-11-30)
Asked for: returns `text` with the customer's name, email and every order of theirs with
its items and its note. Assumptions made while the owner was away:
- It only ever exports the signed-in person's own data. Anything the website sends along
  (`account_id` and so on) is ignored. A session for an account that does not exist gets
  "Please sign in first."
- **The email address is masked in the export** (a***@example.com), because the rule says
  customers see every address masked, "their own included". A short line in the file
  says addresses are shown shortened. Staff exporting their own data see theirs in full
  (staff account and staff session both, as in `change_email`). See the open question.
- **Earlier email addresses are included** (masked, with the day each was replaced). The
  owner's list did not mention them — it was written before `change_email` kept them —
  but they are data we hold about the customer, and the point is "everything".
- **Orders the customer removed are included**, marked "removed from your list": they are
  kept, so we hold them.
- Each order shows its number, date, status, items and note. A discount code is shown
  only if the order has one (nothing in the code sets one today).
- Totals: originally left out because we did not hold them. Since the pre-launch review
  each order remembers its prices, so the export shows "Total with VAT".
- The file is plain text, items as "2 x bread", oldest order first. A note keeps its line
  breaks but is indented, so a note cannot make itself look like another order. Orders
  with odd contents (unknown product, strange item) are shown as they are instead of
  making the export fail.
- Asking for the export is not recorded anywhere and no password is asked again.

## Open questions for the owner (export_my_data)
- **Masked or full address in a person's own export?** I followed the rule as written.
  If a "download my data" file should show the real address, that is a change to the
  rule and yours to make (one line in `_do_export_my_data`).
- The export hands over a customer's whole history to whoever holds the signed-in
  browser. Consider asking for the password again before it, once sign-in exists.

## Open questions for the owner (change_email)
- **The change takes effect at once, with no proof.** Nobody is asked for a password and
  no confirmation is sent to the old or new address (sending mail would need an outside
  service, which needs your yes — and I did not take the blanket "yes" as covering
  that). Anyone who gets at a signed-in browser can redirect a customer's email. Before
  opening to the public this should probably get a confirmation step.
- **Sign-in is not in this code.** If customers sign in by email address, duplicates
  must be handled there (and without revealing that an address is taken).
- Invoices for old orders show "Sent to:" with the *current* address, so after a change
  an old invoice shows the new (masked) address.

## Noticed but NOT changed
Everything that used to be listed here was fixed in the pre-launch review above, except
"`daily_report` counts orders the customer has removed" — see STILL OPEN, point 4.
