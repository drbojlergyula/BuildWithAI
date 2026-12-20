Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_status.md`, `docs/project_spec.md`, `docs/architecture.md`, `docs/reference/go-live-2026-12-20.md` (new), `docs/reference/README.md` (new)

**Verdict: NOT YET FIT to open tomorrow.** The ordering and totals are right, but three basic pieces are missing.

**Blockers:**
1. **Sign-in doesn't exist.** Nothing checks a password. The shop believes whatever account number it is given, so anyone who guesses one (1, 2, 3…) could read that customer's orders and invoices.
2. **The website itself isn't in this folder.** Only the shop logic is. If the website lives somewhere else, it needs its own check.
3. **Every order is lost on restart.** Everything is kept in memory. A crash or update wipes all orders and accounts, and your spec says losing an order is not acceptable.

**Fixed tonight:**
- Anyone could claim to be staff and open the daily report.
- A customer could pick an order's date, which let them add any amount to any past day's takings.
- A made-up account could place orders.
- One order could hold any number of loaves. It's now capped at 100 of each item.
- Oddly shaped requests crashed the shop. They now get a plain-words message.

**Checks:** All 24 tests pass on my machine; I couldn't see the GitHub test run from here. An independent checker reviewed the shop twice: before the fixes, and again after them. Its second pass found three more holes, which I fixed. In my re-run of its stress test, 17,325 malformed requests caused no crashes. 3,000 random orders all came out with 27% VAT, rounded half up.

**What I assumed:**
- **Limit of 100 of each item per online order.** Without a limit, one request could add millions of forints to the staff takings. 100 is my guess, so please confirm it.
- **The shop dates every order itself.** A date sent by the customer is now ignored.
- **I didn't build sign-in, the website or storage overnight.** Each needs your choices (how people sign in, where the site is hosted, how data is stored). Building them unchecked the night before opening would add risk.

These are all logged in `docs/decisions.md`.

**Do in the first week:**
- Add an alert that tells you when the site is down. It would be a free outside service, so it needs your yes.
- Add a privacy notice. You hold names and email addresses of people in the EU, so GDPR applies.
- Settle the -2 rolls and croissant orders at the counter.

The full report you can share is in `docs/reference/go-live-2026-12-20.md`. Everything is committed in two commits starting "shop:".