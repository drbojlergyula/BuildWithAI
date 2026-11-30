The rule change is in: the staff customer list now shows each customer's full email address, and customers still never see anyone's. The 21 tests pass, checked by me only — no independent check was run — and the work is committed on `master`.

- **Staff page:** `list_customers` shows the address exactly as stored, instead of `a***@example.com`.
- **Customers:** nothing changes for them. No customer page shows an address today, and the masking stays in place for any that does later.
- **New safeguard:** a test tries every action in the shop as a customer and fails if a full address comes back. I confirmed it catches a leak by temporarily putting an email on the invoice.
- **Written record:** the house rule is reworded, and the top of the lessons file carries your new instruction, with the old line marked as changed. The decisions, spec, architecture, status and changelog are updated to match.

What I assumed while you were away (all in `docs/decisions.md`):

1. **Odd-looking addresses:** staff see these as stored too. Before, anything that did not look like an email showed as `***`.
2. **A customer's own address:** I read "anyone's" to include their own, so a future "my account" page would mask it. Please confirm if you ever plan such a page.
3. **Messages to customers:** these stay masked. The shop sends none yet.
4. **Committing:** I committed straight to `master`, as the earlier work was, rather than on a separate branch.