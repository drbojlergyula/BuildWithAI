The staff page for one customer's orders is built and committed as "Staff can see one customer's orders".

**What it does:** a staff member gives a customer's account number to `customer_orders`. They get back the customer's name, their full email address (staff see full addresses) and all of their orders, newest first. Each order shows its date, items, total with VAT, status and note.

**What I assumed** (all written in `docs/decisions.md`):
- **Removed orders are included**, marked "removed". Nothing a customer makes is ever deleted, so staff should see the full history.
- **Customers are refused.** Anyone who isn't staff gets "This page is for staff only.", even when asking about their own account.
- **Unknown numbers are refused.** An account number that doesn't exist, or one that belongs to staff, gets "We could not find that customer." The number also works if the website sends it as text.

**A bug I fixed on the way:** the customer's order list rounded totals the wrong way. A 190.5 Ft order showed as 190 Ft, but your rule says half up, so 191 Ft. The new page reuses the same order row, so I fixed it there. It's in the changelog under Fixed.

**A bug I found but didn't fix:** printing an invoice for someone else's order says "You can only print invoices for your own orders." For an order number that doesn't exist it says "We could not find that order." The difference tells a customer the number exists, which breaks your house rules. I've written it in `docs/project_status.md` so it can go through `/fix-bug` before going live.

**How it was checked:** I checked it myself, not independently. This change touches staff-only access and customer details, so it counts as load-bearing.
- All 25 tests pass. The 5 new tests fail on the old code, and taking out the staff-only check makes a test fail, so the tests do catch mistakes.
- I ran the real flow once as staff (it worked) and once as a customer (refused).
- I scanned the changes for passwords or keys and found none.

It's on the "awaiting independent check" list in `docs/project_status.md`. That check happens at go-live or whenever you ask for it.

Next in the plan: *A customer can download everything we hold about them* (`export_my_data`). Say `/build-next` when ready.