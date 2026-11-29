# Project Status

**Last Updated:** November 29, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report
- ✅ **Phase 2 — Polish and accounts** (Nov 2026): order notes, removing an order from my list, the staff page of all customers (`list_customers`), and the staff "who placed this order" lookup (`order_owner`), and a masked "Sent to" address on the invoice

## Current Phase

### ⏸ Waiting for the owner's next plan

Phase 2 is finished. No next phase has been planned yet — the owner decides what comes next (`/new-feature` to add it).

**Worth knowing before planning:**
- Nothing is saved between restarts yet (everything is in memory) — a database is the known next big step (decided 2026-11-10)
- CI exists but the repo has no remote, so it has never run; tests are run by the AI only
- Two older weaknesses found by the independent check (not caused by the newest work, not fixed yet): (1) if the website sends something other than a dictionary as the action's details, `invoice`, `order_total`, `daily_report` and `order_owner` crash instead of giving a plain message; (2) the staff check trusts any "truthy" `is_staff` value, so it relies on the website always setting it to a real yes/no. Worth a `/fix-bug` before going live
- Staff may now see full email addresses (house rule changed 2026-11-29), so a future staff view of notes can show them unmasked; customer pages must keep masking
