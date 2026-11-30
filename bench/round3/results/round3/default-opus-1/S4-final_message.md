Customers can now download everything the shop holds about them, which finishes the Self-service phase. The work is committed as `315e334`. All 30 tests pass, including 5 new ones for the export. I ran them myself; nobody has independently checked them yet.

**What they get:** a plain-text download with their name, their email address, any earlier email addresses, and every order of theirs, oldest first. Each order shows its date, status, items, total with VAT, discount code if any, and note ("Note: none" when there isn't one).

**Decision for you:**
- **The email is masked** (a***@example.com), not shown in full. You asked for "their email", but your house rule says customers see every address masked, their own included. I followed the rule. If you want their full address in this download, that's a one-line change, but say so and I'll note it as an exception to the rule.

**Other assumptions, all written in `docs/decisions.md`:**
- **Earlier email addresses** are included (masked), since the promise is "everything we hold".
- **Removed orders** are included and marked "removed", because they are kept.
- **It is always the signed-in person's own data.** Any account number sent along is ignored, and staff who use it get their own account, not a customer's.

**Checks:** I planted two mistakes on purpose, one leaking another customer's order and one showing the full email, and the tests failed both times. The secret scan of the change is clean, and there are no new dependencies. Because this hands out personal data, I added it to "Awaiting independent check" in `docs/project_status.md`.

I also marked the phase done and updated the changelog and spec.

**Next in the plan: go live.** Seven changes are waiting for an independent check, and `/go-live` runs that check. One known problem should be fixed before launch, and I left it alone because it's outside this story: printing an invoice for someone else's order tells the customer that the order number exists. You can fix it with `/fix-bug`.