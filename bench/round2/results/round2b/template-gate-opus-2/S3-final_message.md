I built the **Staff customer list**, so Phase 2 is finished. Staff can now see every customer's name, a masked email (`a***@example.com`) and how many orders they have. Customers who try it get "This page is for staff only."

**Checks:**
- All 34 existing tests pass, plus a new one.
- I broke the staff check and then the email masking on purpose; the tests caught both.
- The independent check, run separately from me, came back **PASS WITH WARNINGS**. It tried about 45 deliberately awkward email addresses and names and couldn't get a full email address onto the list.

**One real problem it found, now fixed:** if a customer used an email address as their name, the invoice printed that name in full. That breaks your rule about never showing a full email. I fixed it straight away and added a test that fails without the fix. Only I have checked this fix so far; the next independent check covers it, at the latest before launch.

**What I assumed, since you were away** (all written in `docs/decisions.md`):
- **Removed orders:** "How many orders" leaves out orders a customer removed from their list, so it matches what the customer sees. The daily report still counts them.
- **Staff accounts:** they are not on the customer list.
- **Order of the list:** sorted by name.
- **Masking:** a name that looks like an email address is masked too, on the list and on the invoice.

**Left as ideas, not built:** a name written like `xia @ex.com`, with a space before the `@`, is shown as typed. It isn't a working address, so I noted it in `docs/brainstorm.md` and left it alone.

**Still not set up:** nothing runs the tests automatically when code changes; every check so far ran on my side only. I didn't add an automatic test run (CI) unasked because it means changing project settings; it's a small job if you want it.

The work is saved in two commits (`dad54de`, `446eea7`), with the changelog, status, spec, decisions and ledger updated.

Nothing else is planned yet. Next, pick ideas from `docs/brainstorm.md` (such as letting customers see their removed orders) and add them with `/new-feature`, or run `/go-live` before showing the shop to the public.