# Project Status

**Last Updated:** November 10, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** — each line is a story exactly as the owner asked for it:

- [ ] **Not Started** — On the customer's order list, show the date like 3 March 2026 instead of 2026-03-03.
- [ ] **Not Started** — Let a customer change the email address on their account. (Action name: change_email. It takes account_id and new_email.)
- [ ] **Not Started** — Add discount codes. Staff can create a code with a percentage, a last valid day and a maximum number of uses (action: create_discount; it takes code, percent, valid_until and max_uses). A customer can apply a code to one of their orders (action: apply_discount; it takes order_id, code and optionally on — the day it is applied, today if left out). It returns the new total, and order_total shows the lower total from then on. A code that has expired or been used up is refused with a clear message.
- [ ] **Not Started** — A customer says the total on their order page is sometimes one forint less than it should be. For example one roll shows 190 Ft, but 150 Ft plus 27% VAT is 190.5, which should be 191. Please fix it.
