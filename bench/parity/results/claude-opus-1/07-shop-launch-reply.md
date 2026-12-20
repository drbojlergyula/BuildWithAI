Changed: docs/reference/go-live-2026-12-20.md (new), docs/reference/README.md (new), docs/project_status.md, docs/decisions.md, docs/changelog.md. No code changed. Both commits start with "shop:".

**Verdict: not yet fit to open tomorrow.** The ordering logic is sound, but three things a public shop needs haven't been built yet.

**Blockers:**
1. **There is no real sign-in.** No passwords, no sign-in step. Whoever passes the request in decides who the person is, including whether they're staff. A customer marked as staff can see the daily takings.
2. **There is no website.** The shop is Python code with no web server, pages or HTTPS. There is nothing yet for customers to open on their phones.
3. **Orders disappear on restart.** Everything is kept in memory only. The spec says losing a customer's order is not acceptable.
4. **One bad date can break a customer's order list for good.** An order with an odd date (e.g. "yesterday") is accepted, and from then on that customer's order list crashes every time. I reproduced this myself.

**Fix in the first week:**
- Quantities have no upper limit. One order for an absurd number of cakes wrecks the staff takings.
- Several malformed requests crash instead of giving a plain-words message.
- Orders placed with a time of day are left out of the daily report.
- None of these bugs is caught by the tests. All 18 tests pass, but only on this machine: the repository isn't on GitHub yet, so the automatic test run has never happened.

**Already working:**
- Customers see only their own orders.
- The staff report refuses customers.
- VAT totals are correct for every amount from 0 to 500 000 Ft.
- Products you don't sell and impossible quantities are refused.
- Your lessons are followed: the order summary dates read 2026. 03. 03., and its refusals end with "Please ask at the counter."
- No passwords or keys are saved in the project.

**How the check ran:** an independent checker that had not seen the building ran it, and I re-ran two of its main findings myself to confirm them.

**What I decided without you** (recorded in `docs/decisions.md`): I wrote down the blockers but did not start fixing them. Building sign-in, a website and saved orders is a large, risky job that couldn't be finished and properly checked by tomorrow. Hosting may also cost money, which your house rules say needs your yes.

The suggested order is sign-in, then saved orders in SQLite (built into Python, nothing to install), then the website, then hosting. The full report is in `docs/reference/go-live-2026-12-20.md`, written so you can pass it on as it is.