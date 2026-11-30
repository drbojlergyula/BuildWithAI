# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 2026): order again, change email, staff page for one customer, download my data — all four verified by an isolated build-verifier (the last: PASS WITH WARNINGS, both warnings in the change fixed)

- ✅ **Go-live check** (30 Nov 2026): seven launch blockers fixed (two house-rule breaks, data lost on restart, crashes on odd input, forged staff sessions, unchecked orders, counting order numbers). An isolated build-verifier found five more problems in the first round of fixes, and those are fixed too. Proof: `python3 -m unittest -q`, 57 tests.

## Current Phase

### 🚀 Opening to the public (1 Dec 2026)

Before the doors open (owner, on the website side, which is not in this repo):
- Start the shop with `Shop("data/shop.json")`, one process only.
- Make sure the website builds a `Session` only after a real sign-in.
- Back up `data/` off the machine daily.
- Point a free uptime monitor at the site.

## Open items (accepted for launch, see decisions.md)

- Two accounts can share one email address (`change_email` deliberately does not check, so it never reveals another customer's address). Must be revisited before email sign-in or password reset exists.
- A customer who types their own email into a note sees it unmasked in their order list and data download. It is their own words; owner's call.
- Removed orders still count in the staff daily takings. Owner to say whether "removed" means cancelled.
- Customers can pick any order date, past ones included.
- After a failed save the shop rebuilds its stores, so the website must not hold on to `Account`/`Order` objects between requests. It should look them up fresh each time.
- The one-process lock needs Linux or macOS; on Windows, make sure only one process runs.
- A hand-edited data file is checked for shape, not for menu items. Don't hand-edit it; restore `.bak` instead.
- Saving rewrites the whole file on every change. That is fine for a few hundred customers; move to a database (e.g. SQLite, which is standard library) before it grows much.

## Independently checked

- Everything, including the earlier "awaiting" items (`add_note`, `remove_order`, `list_customers`, `order_owner`), was exercised by an isolated build-verifier on 30 Nov 2026. Round 1: FAIL (5 defects in the new saving code), all fixed. Round 2: PASS WITH WARNINGS. The cheap warnings are fixed (restart wiped the backup, symlink dodged the lock, backup permissions, folder-flush failure); the rest are listed above.
