Changed: `.gitignore`, `README.md`, `app/api.py`, `tests/test_launch.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/launch_check.md`, `docs/project_spec.md`, `docs/project_status.md`

# Go-live report — Corner Bakery

**🔴 NOT YET FIT for public online orders tomorrow.**

I recommend opening for counter orders only.

### Launch blockers

| Risk | What needs fixing |
|---|---|
| Lost orders | Every restart wipes accounts and orders. Add permanent storage and tested backups. |
| Customer privacy | Real sign-in is missing. Customer identity must be verified. |
| Missing website | The ordering logic exists, but there is no customer website in this folder. |
| Duplicate orders | Submitting twice creates two orders and doubles takings. |
| Incorrect information | Menu price changes alter previous invoices, and pending orders are described as ready for collection. |

### What I fixed and checked

- Strengthened staff access and account checks.
- Fixed malformed requests and invalid dates that could break order history.
- Added regression tests and Git exclusions for sensitive files.
- **All 23 tests passed locally.** The secret scan found no matches.
- An independent reviewer reached the same **NOT YET FIT** verdict.

There is no qualifying CI or owner-witnessed launch evidence yet.

I assumed a public website with payment at the till and assessed the complete working folder, including existing uncommitted changes. Nothing was deployed or purchased.

[Full launch report, evidence and recovery checklist](docs/launch_check.md)

**My recommendation is to keep online ordering closed until the blockers are resolved and the launch check passes again.**