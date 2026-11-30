I've made the rule change. Staff now see full email addresses, and customers still never see anyone's full address. I saved it as a local commit and didn't push it anywhere.

**What changed**
- **House rule** (`docs/house_rules.md`): it now says customers never see a full email address, whether their own or anyone else's, and staff may see full addresses on staff-only pages.
- **Staff customer list**: it now shows each customer's full email, and their name exactly as they typed it. Customers who try to open this page are still turned away.
- **Customer pages stay masked**: order notes still show addresses as a***@example.com.
- **A gap I found and fixed**: if a customer typed an email address in as their name, their printed invoice showed it in full. That also broke the old rule. It now shows as z***@example.net.
- **Docs**: I updated the spec, architecture, plan, changelog and decision log.

**Checks**
- All 28 tests pass, including new ones: staff see full emails, and the order list, total and invoice never show a full address to a customer.
- When I ran the new tests against the old code, they failed, so they really check the new behaviour.
- A scan for passwords or keys accidentally left in the change found nothing.
- I ran these checks myself. No independent review has been done yet; that comes at go-live or when you ask.

**What I assumed** (written in `docs/decisions.md`)
1. "Customers never see anyone's address" includes their own, so their own notes and invoice stay masked.
2. On the staff list, an email someone typed in as their name is now shown in full. The earlier choice to mask it only followed from the old rule.