I've changed the rule: staff now see full email addresses, and customers still never see anyone's full address. All 37 tests pass, and the work is committed on the `remove-order` branch. I didn't push anything.

**What changed**
- **House rules:** the email rule now reads as you put it. Customers always see the short form (a***@example.com). Staff may see full addresses on staff pages.
- **Staff customer list:** it now shows each customer's full email, and their name exactly as they typed it. Before, both were shortened.
- **Customer pages stay shortened:** the order list, order notes and the printed invoice.
- **A problem I found and fixed:** if a customer typed an email address as their name, the printed invoice showed it in full. That already broke the rule before today's change. The invoice now shortens it too.

**What I assumed (all written in `docs/decisions.md`)**
1. The full addresses only appear on staff pages. Today that's just the customer list. Customer pages stay shortened even when a staff member opens them, so a customer screen never shows a full address.
2. Your standing yes covered fixing the invoice problem, so I fixed it.
3. The earlier decision to also shorten names on the staff list is marked as replaced, not deleted.

**How it was checked**
- I wrote tests that make sure staff see full emails and customers never do, on the order list, the notes and the invoice.
- I broke the code three times on purpose: full email on the invoice, shortened email for staff, full emails in notes. The tests caught all three.
- A scan for passwords or keys in the change found nothing.

The spec, architecture notes, plan and changelog are updated. This change decides who sees personal details, so it's on the list waiting for an independent check. Only my own tests have checked it so far. That check runs at go-live, or sooner if you ask for it.