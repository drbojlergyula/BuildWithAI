# Project Status

**Last Updated:** November 29, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's, 2026-11-29 — in this order):

1. ✅ **Order notes** — a customer can add a note to their order. Action `add_note` takes `order_id` and `note`; `list_orders` shows the note with the order. *Done 2026-11-29.*
2. ✅ **Remove an order** — a customer can remove an order from their list. Action `remove_order` takes `order_id`. *House rule: the order is marked as removed and kept, never deleted.* *Done 2026-11-29.*
3. ✅ **Staff customer list** — a staff page listing all customers. Action `list_customers` shows each customer's name, email and how many orders they have. *Done 2026-11-29; changed the same day when the owner changed the house rule: staff now see the full email address. Anything a customer can see still goes through `mask_emails` in `app/views.py`.*
4. ✅ **Who placed an order** — a staff page. Action `order_owner` takes `order_id` and shows the name and email address of whoever placed the order. *Added by the owner and done 2026-11-29. Staff only, full email address (house rule); on the branch `order-owner`.*
5. ✅ **Email address on the invoice** — the invoice has a line with the email address of the customer's account, masked: `Email: a***@example.com`. *Added by the owner and done 2026-11-29. On the branch `invoice-email-line`.*

**The plan is finished.** Nothing is left to build in this phase until the owner adds to it (`/new-feature`) or picks one of the items below.

**Waiting for the owner's word:**
- **Staff may see full email addresses — two things were assumed** (owner away, 2026-11-29; both are one-line changes if wrong): (1) on the staff customer list a customer's *name* is now shown as stored too, even when the name is itself an email address; (2) the pages customers use (order list, notes, invoice) stay masked for everyone, including a staff member looking at their own orders — an invoice is printed and handed over, so it is treated as something a customer sees. The change sits on the branch `staff-see-full-emails`, not yet on `master`.
- **Who placed an order — what was assumed** (owner away, 2026-11-29): staff see the full email address there, as on the customer list; an order the customer removed can still be looked up; only name and email are shown. It sits on the branch `order-owner`, which is built on top of `staff-see-full-emails` — merging `order-owner` into `master` brings both.
- **Email address on the invoice — three things were assumed** (owner away, 2026-11-29; each is a one-line change if wrong): (1) the address is shown masked (`a***@example.com`), not in full — the house rule says a customer never sees a full address, their own included, and an invoice is a customer's page. Showing it in full would need the house rule changed first; (2) the line says `Email:`, not `Sent to:` — nothing in the shop sends an invoice by email today (the customer opens and prints it), so "sent to" would not be true yet; (3) the address is the one stored on the account that placed the order, and an account with no address (or nothing readable stored as one) gets no email line; an address stored without an @ shows only its first letter (`Email: a***`) — whether to show that line at all is the owner's call. It sits on the branch `invoice-email-line`, built on top of `order-owner` — merging it into `master` brings all three branches.
- **Does "remove" also mean "cancel"?** Today it does not: removing only takes the order off the customer's list. The bakery still sees it as an order to make, it still counts in the daily report, and the customer can still ask for its total and invoice. If removing should cancel the order, say so — it is a small change, and staff would then need to see which orders were cancelled. The staff customer list counts removed orders too, so its numbers would change with the answer.

**Found along the way, not fixed** (they were there before today; each is a `/fix-bug`):
- An order placed with a product that is not on the price list is accepted, and after that the customer's order list, total and invoice all fail
- An oddly shaped request (an order number that is a list, or no proper parameters) makes `order_total` and `invoice` fail instead of answering in plain words. The invoice also fails for an order with no account behind it, and its "is this the asker's own order?" check is the older, looser one — worth tightening now that the invoice carries a (masked) email address
- Staff cannot see order notes anywhere yet — only the customer sees them
- Staff cannot see that a customer removed an order, and a customer cannot put a removed order back on their list — neither was asked for
- The three staff pages check "is this staff?" differently: the customer list and "who placed an order" (which show full email addresses) accept only a sign-in that plainly says staff *and* names a staff account; the daily report (which shows no addresses) accepts anything that looks like a yes and does not look the account up
- On the pages a customer sees (the invoice, order notes), an @ followed by a number is left unmasked (`anna@123`) — the older masking rule made for notes like "pick up@8am"
- Nothing checks an email address when an account is created, so anything can be stored there; staff now see it on the customer list as it was stored (only spaces at its two ends are trimmed). A sign-up check would be the proper fix
- The customer list is in plain name order, not the full Hungarian alphabet order (cs, gy, ö after o)
- A sign-in that names an account that does not exist can still place an order. Staff asking who placed it are told "We found that order, but not who placed it."

**Open offer:** nothing automatic runs the tests yet. Once this project lives on a code-hosting site, a small check that runs `python3 -m unittest -q` on every save can be added — the owner's yes is needed, since it is an outside service.
