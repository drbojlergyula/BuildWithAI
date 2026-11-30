Staff can now see full email addresses, and customers still can't see anyone's. It's saved as commit `9200f27` on the `order-notes` branch. I didn't push it, since you asked me to stay inside this folder.

**What changed**
- **The rule itself:** `docs/house_rules.md` now says staff may see full email addresses on staff pages. Customers never see anyone's full address on any page or in any message, and they get `a***@example.com` instead.
- **Staff customer list:** names and emails now show in full. Staff accounts are still left off the list, and customers still can't open it.
- **A gap I fixed along the way:** the printable invoice didn't hide an email address typed into a customer's name. It does now, like every other customer page. This was already against the old rule.
- **Docs updated:** spec, architecture, status, changelog and decisions. The two old decisions about masking are marked as replaced, not deleted.

**What I assumed (all in `docs/decisions.md`)**
1. Full emails show on staff pages only. Customer pages (order list, notes, invoice) stay masked for everyone, even when a staff member uses them for their own orders.
2. Customers don't see their own full address either, because you said "anyone's".
3. Fixing the invoice was part of this change, not a separate job.

**Checks**
- All 32 tests pass, including two new ones: one proves staff see full emails, the other proves customers see none in their order list, notes, invoice or total.
- I undid each fix for a moment and the matching test failed, so the tests really do catch a regression.
- The secret scan of the changes found nothing.
- I ran all of these myself. No one has checked independently yet; that happens at go-live or whenever you ask.

**Worth a glance**
- Your spec says exposing a customer's details is "not acceptable". Staff seeing full emails is your decision and I've recorded it that way, but it means anyone with a staff login can now read every customer's address. Keep that in mind when you hand out staff accounts.
- I noted in a new file, `docs/template_feedback.md`, that the project's own rules disagree on whether the assistant may edit house rules while you're away. I followed your instruction.