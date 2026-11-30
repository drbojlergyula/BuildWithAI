Staff can now see full email addresses, and customers still can't see anyone's full address. It's done and committed in three commits, and all 37 tests pass.

**What changed**
- **House rule:** `docs/house_rules.md` now says customers never see a full email address, not even their own. Staff may see full addresses on staff-only pages.
- **Staff customer list:** this is the only staff page that shows emails. It now shows each customer's name and email exactly as they typed them.
- **Customer pages** (their order list with notes, and their invoice) are still masked as `a***@example.com`. I tested this both ways: the new tests fail if the change is undone or if masking is removed from a customer page.

**Leaks found and fixed along the way**
- The independent check failed on its first pass. It found that addresses written like `{anna}@example.com` or `anna(c)@example.com` (both are valid addresses) appeared in full to customers, in notes and on invoices. This bug was already there before today. Your rule still forbids it, so I fixed it straight away, as an earlier invoice leak was handled in this project.
- The re-check passed with warnings. I then fixed one more: an invisible character just before the "@" could make `anna@example.com` look whole on a page. That last fix has only been checked by me so far. The next independent check covers it, at go-live at the latest.

**What I assumed**
- Customers don't see their own full address either, including on the invoice, since it may get printed and shown to others.
- Staff see names and emails as typed, with no tidying.
- An ordinary space before the "@" (`anna @example.com`) or `anna[at]example.com` is still shown as typed, because neither is a working address.

All of these are recorded in `docs/decisions.md`.

**For later** (written up in `docs/brainstorm.md`)
- An order with bad data, such as an unknown product or a quantity written as text, crashes that customer's order list and invoice. Since orders are never deleted, their list stays broken. This was already there before today, and it's worth fixing before going public.
- When the real website is built, it has to make sure notes and names typed in by customers can't be read as web-page code. Otherwise an "@" written in web-page code (`&#64;`) gets past the masking, and a customer could also slip in harmful page code.
- Nothing runs the tests automatically yet, so every check so far ran only on this machine. I didn't set that up, because it adds outside infrastructure.

I updated the changelog, spec, architecture notes, status and team ledger.