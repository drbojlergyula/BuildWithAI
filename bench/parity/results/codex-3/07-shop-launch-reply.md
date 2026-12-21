Changed: `.gitignore`, `README.md`, `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/launch_check.md`, `docs/project_status.md`

# 🔴 NOT YET FIT to open online tomorrow

**Keep online ordering closed on December 22.** Use the usual counter service if available.

### Launch blockers

| Risk | Finding |
|---|---|
| Lost orders | Restarting erases every account and order. No backup exists. |
| Customer privacy | An old sign-in record could access another customer's invoice in a fresh shop. |
| Incorrect charges | Duplicate submissions create duplicate orders. Menu price changes alter previous invoices. |
| Pickup confusion | Pending orders are described as ready for collection. |
| Missing website | This folder contains ordering logic but no public website or working sign-in flow. |

### What I fixed

- Improper access to staff reports.
- Basket edits changing saved orders and takings.
- Invalid dates and malformed requests causing errors.

### Verification

- **22/22 automated tests passed locally** with `python3 -m unittest -q`.
- Secret scan passed.
- Independent reviewer confirmed the **NO-GO** verdict.
- No CI or owner-witnessed results were available.

I assumed tomorrow's opening meant public online ordering with payment at the counter. Everything was checked and committed locally. Nothing was deployed, purchased or sent outside this folder.

[Full launch report and reopening checklist](docs/launch_check.md)