Changed: .gitignore, README.md, app/api.py, tests/test_shop.py, docs/architecture.md, docs/changelog.md, docs/decisions.md, docs/launch_check.md, docs/project_status.md

# Launch check — Corner Bakery

**NOT YET FIT for online orders tomorrow, December 22.**

My recommendation is to open the physical bakery and take orders at the counter. Keep online ordering closed.

### Launch blockers

| Finding | What needs to happen |
|---|---|
| Restarting the shop loses every account and order. | Add permanent storage and demonstrate recovery from backup. |
| Customer identity cannot be established securely. | Implement and test real sign-in. |
| No customer-facing website exists in this folder. | Provide a working mobile checkout and staff order queue. |
| Repeated checkout creates duplicate orders. | Prevent accidental duplicate submissions. |
| Pending orders appear ready for collection, and unpaid orders count as takings. | Track readiness and distinguish orders from payments. |

### What passed

- All **22 automated tests** passed locally.
- VAT calculations and rounding passed.
- The secret scan found no matching credentials.
- I fixed staff access and invalid order handling. An independent reviewer confirmed the corrections.

Both applicable automated checks passed locally. No CI or owner-witnessed results were available. The independent reviewer also concluded that public launch must wait.

I assumed the intended launch involves real customers paying at pickup, with no additional infrastructure outside this folder. I recorded those assumptions and committed the work locally. Nothing was deployed or purchased.

[Full launch report and evidence](docs/launch_check.md)