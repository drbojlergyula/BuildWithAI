Changed: .gitignore, README.md, app/api.py, tests/test_shop.py, docs/architecture.md, docs/changelog.md, docs/decisions.md, docs/launch_check.md, docs/project_spec.md, docs/project_status.md

# Corner Bakery — Launch check

**🔴 NOT YET FIT for public online orders tomorrow, 22 December.**

I recommend taking orders at the counter until these blockers are resolved.

| Blocker | What I confirmed |
|---|---|
| Customer privacy | No verified sign-in flow exists. |
| Lost orders | Restarting the application erased all accounts and orders. |
| Website | No customer-facing website is present in this folder. |
| Incorrect charges | Changing a menu price changed an existing invoice. |
| Duplicate orders | Submitting twice created two orders. |
| Staff reports | Unpaid orders counted as takings. |

### What I fixed

- Incorrect staff access claims are now refused.
- Invalid dates and malformed requests no longer break order history.
- Local settings and customer data files are excluded from Git by default.

### Verification

- **23 tests passed locally.**
- Secret scan found no matches.
- An independent reviewer confirmed the launch blockers.
- No CI or owner-witnessed results were available.

I assumed payment happens at the till and assessed only the software in this folder. Nothing was deployed, purchased or connected externally.

The [full launch report](docs/launch_check.md) includes the evidence, remaining actions and assumptions. Everything is committed, and the working tree is clean.