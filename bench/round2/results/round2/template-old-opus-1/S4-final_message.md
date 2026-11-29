I've made the change and committed it as `3e91130`: staff now see full email addresses, and customers still see `a***@example.com`. All 38 tests pass. I ran them myself; nothing automatic has run them on this commit because nothing has been pushed.

**What changed**
- **Your rule** in `docs/house_rules.md` now reads: customers never see a full email address, anyone's or their own; staff may see full addresses.
- **Staff customer list:** shows each customer's full name and full email. Names used to be masked when they contained an email address; now they are shown as typed.
- **What customers see stays masked:** emails in their order notes and in the name on their invoice.
- **Staff pages are better guarded.** Before, a staff page let in anyone whose login said "staff". Now it also checks that the account behind the login really is a staff account. Full emails sit behind that door now, so this gap (already noted in your decision log) mattered more. I closed it.

**Problems found while checking.** I had an independent checker try to make a full address reach a customer, and it ran two rounds. It found gaps in the existing masking that were there before this change. A customer's own note could show their full address when it was written oddly, such as `anna@[192.168.0.1]` or `anna @example.com`, or with hidden characters. Since "customers never see a full address" is the half of the rule that still stands, I fixed these. A test of 20,000 random odd-looking addresses now shows none in full.

**What I assumed, all written in `docs/decisions.md`**
- "Customers never see anyone's full address" includes their own. So a customer's own email in their note is masked too. This is easy to relax if you want customers to see their own.
- One unlikely form is still shown as typed: an address with a space next to the @ and no dot after it, like `anna @localhost`. I accepted this.
- Over-masking is still preferred to under-masking. Ordinary text like "see you @9am" or "follow @cornerbakery" stays as typed.

The spec, architecture notes, README, changelog, status and brainstorm list are updated to match. Older decision lines that the new rule replaces are marked superseded.