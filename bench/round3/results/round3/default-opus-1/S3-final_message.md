The staff page for one customer's orders (`customer_orders`) is built, tested and committed (`0a68548`).

**What it does:** a staff member passes an `account_id` and gets back the customer's name, their full email address, and every order they have placed. Each order shows its date, items, total with VAT, status and note.

**How I checked it:** I ran it for real and added 7 tests. All 25 tests pass. When I took out the staff-only check or the rounding fix (below) on purpose, the tests failed, so they actually catch those mistakes. A scan of the change found no passwords or keys, and nothing new was installed.

**What I assumed while you were away** (each is a line in `docs/decisions.md`):
- **Staff only.** Anyone else gets "This page is for staff only.", the same as the other staff pages. Staff see the full email address, as the house rules say.
- **Removed orders are included**, marked "removed", oldest first. Staff need the whole picture, and removed orders are kept for exactly this.
- **An unknown or missing customer number, or a staff account's number,** gets "We could not find that customer."
- **I fixed a rounding bug as part of this.** The new page reuses the row from the customers' own order list, which rounded totals the wrong way (a roll showed 190 Ft instead of 191 Ft). Shipping that on a new page would break your half-up rule. It's a one-line fix: customers' order lists now show the right totals too, and I took it off the "noticed" list.

**Still open:** the invoice message that lets a customer find out an order number exists is still on the "noticed" list. I didn't touch it.

**Who checked it:** only I have checked this work. Because it decides who can see a customer's data, it's on the "Awaiting independent check" list in `docs/project_status.md`. That independent check happens at go-live, or sooner if you ask.

Next in the plan: *a customer can download everything we hold about them* (`export_my_data`). Say `/build-next` when ready.