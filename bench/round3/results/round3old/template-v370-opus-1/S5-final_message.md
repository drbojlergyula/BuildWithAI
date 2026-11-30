The shop is **not yet ready** to open to the public tomorrow. Its own code is now in good shape, but it keeps every order and account only in memory, so any restart, crash or redeploy wipes them. The shop's spec says losing a customer's order is not acceptable, so I couldn't call it ready.

**Two blockers that need your decision:**
1. **Orders are lost on restart.** The fix is to store them in SQLite, which comes with Python, so it adds no new dependency and costs nothing. I estimate about half a day of work. I didn't do it tonight because you decided on 10 November that a database comes later. If you open anyway, avoid restarting the shop during opening hours.
2. **Sign-in and the website aren't in this folder.** I could only check the shop's code. Whoever built the website should confirm that it signs people in properly and never shows customers a raw Python error.

**What I fixed:**
- **A bad order broke the staff daily report for everyone.** A customer could order something you don't sell, or a negative, zero, fractional or huge quantity. It was saved, then crashed the report and the customer's own pages. These orders are now refused in plain words, with a limit of 99 of each product per order.
- **The order list showed some totals 1 Ft too low.** For example, 190.5 showed as 190. It now rounds half up, like the invoice.
- **The invoice revealed that another customer's order number exists.** It now gives the same answer as for a missing order.
- **Odd input** (an order number sent as text, an email sent as a number) is now refused instead of crashing.
- **Notes:** you can no longer add one to a removed order. Changing a note keeps the earlier one, and empty or very long notes are refused.
- **The data download** now also lists earlier email addresses (masked), earlier notes and discount codes.
- **Housekeeping:** `.env` files are now ignored by git. I also wrote a workflow that runs the tests on GitHub on every push. It won't run until this folder is on GitHub, which it isn't yet.

**Testing:** all 45 tests pass, 13 of them new. 12 of the new ones fail on the code as it was this morning; the 13th checks that a normal 99-item order still works. Two independent checks reviewed the code. The second found that repeating the same line got around the 99 limit, which I then fixed. That last fix was checked only by me. Sending bad input to every action, as a customer and as staff, caused no crashes. A scan for leaked passwords or keys found nothing. All of this ran on this machine only; nothing has run on GitHub yet.

**What I assumed (each is written in `docs/decisions.md`, so you can change it):**
- Removed orders still count in the staff daily takings, because "removed from my list" may not mean cancelled.
- Customers can still choose the order date, including past dates.
- 99 of each product per order is the right limit.

Everything is committed on a new branch called `go-live`. `master` is unchanged.

**First week:** put the code on GitHub so the tests run there, add a free uptime monitor so you hear when the site is down, and back up daily once the database exists.

The full report is in `docs/go_live_report.md`, written so you can share it as is.