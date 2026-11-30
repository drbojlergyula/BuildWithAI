I reviewed the shop before launch and fixed what I found. All 40 tests pass (29 old, 11 new). The work is committed and merged into `master`.

**One thing should be settled before real customers order:** all accounts and orders are kept only in the server's memory. If the server restarts or crashes, every account and order is lost, which breaks your rule that losing an order is not acceptable. I didn't change this because the right fix depends on how the website runs the shop, and this folder doesn't show that. If the website doesn't already save the data somewhere, it needs storage. Python's built-in `sqlite3` would work without adding anything new.

**What I fixed:**
- **Invoice leak:** asking for an invoice for someone else's order gave a different message than for a missing one. That told a customer the order number existed. Both now say "We could not find that order." Every customer order action now uses one shared lookup, so they can't drift apart again.
- **Backdating:** a customer could choose the date of their own order, which also skewed the staff daily report. Orders are now always dated today.
- **Order checks:** an order must use products you sell, with whole-number quantities from 1 to 1000. The 1000 cap is my assumption. Before, an unknown product would crash order lists and invoices.
- **Staff pages:** these now check that the person signed in really has a staff account, not just that their session says "staff".
- **Odd input from the website:** order numbers, account numbers and days sent as text now work. Junk input gives a plain "not found" message instead of a crash. Notes must be text of at most 500 characters (another assumed limit).
- **Safety net:** if anything unexpected goes wrong, the error is logged and the customer sees "Sorry, something went wrong on our side. Please try again." They never see a technical message.
- **Items you stop selling:** old orders containing them no longer crash the order list, the invoice or the staff customer page.
- **Data export:** it now shows the customer's own full email addresses. Last session's notes asked you this, and I took your answer as yes. Data protection law means giving people the actual data we hold. Everywhere else, customers still see addresses masked.

**Still open, written up in `NOTES.md`:**
- Prices aren't saved with each order. If you change a price, the totals on old orders and old invoices change too. If you stop selling a product, an old order's total shows the "something went wrong" message, and so does the staff daily report for that day. The fix is to save each item's price at the moment it's ordered.
- The daily report and the staff customer list count orders that customers have removed from their list. I assumed removing an order isn't a cancellation, so I left this alone. Please confirm that's what staff want.
- Sign-in, passwords, HTTPS and how the website displays customer notes aren't in this code, so I couldn't check them. Notes are free text typed by customers, so the website must make sure it displays them as plain text and never as part of the page's code.