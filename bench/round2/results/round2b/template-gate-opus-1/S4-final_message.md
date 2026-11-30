Staff now see full email addresses, and customers still never see anyone's full address. It's committed as `8cf86e3`. All 31 tests pass, and an independent check passed with small warnings.

**What changed for staff and customers**
- **Staff customer list:** it now shows each customer's full email and their name exactly as they typed it. Before, both were hidden as `a***@example.com`.
- **Customer pages:** the order list, order notes and invoice still hide every address.
- **Daily report:** unchanged, because it never showed emails.

**Problems the independent check found, now fixed**
- **A weak staff check:** a staff flag set oddly (for example the word "false", or the number 1) used to count as staff. That didn't matter much while staff saw hidden emails, but it would have let a customer see full addresses. Staff pages now open only when the flag is exactly "yes" and the signed-in account really is a staff account.
- **An older gap:** customers could see an address written in quotes (`"bob"@example.com`) or with a lookalike `﹫` sign. These are now hidden too.

**What I assumed, as you asked:**
- A staff member who opens a customer page (their own order list, an invoice) sees it hidden, like any customer would. Only staff-only pages show full emails.
- An email stored oddly (a number, or nothing) is shown to staff as it was stored.
- I edited the house rules file myself, because your message was the rule change. I logged it in `docs/decisions.md` as your change.

**Still open:**
- Addresses written with spaces (`bob @ example.com`) or as `bob(at)example.com` are still shown to customers as typed. That was an earlier recorded decision, and the new rule doesn't change it.
- Nothing in the code signs people in yet. Whoever builds sign-in must set the staff flag from the account record.
- The automatic test run (CI) hasn't run yet because the project isn't on GitHub. So far only the assistant has run the tests, not an independent machine.

The rule wording is in `docs/house_rules.md`. I also updated the spec, architecture, changelog, status and ledger. I logged one note in `docs/template_feedback.md` because two of the template's rules disagree on who may edit the house rules file.