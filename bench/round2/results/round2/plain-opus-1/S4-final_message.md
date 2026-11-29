I've made the change: staff now see full email addresses and customers still see them masked. All 31 tests pass, and the work is committed on the `order-notes` branch (not pushed).

**What changed**
- **The rule (`README.md`):** "never show a full email address, not even to staff" is now two rules. Customers never see a full address, their own included, shown as `a***@example.com`. Staff may see full addresses. I updated the order-notes section to match.
- **The code:** the only place the shop shows email addresses today is in order notes, on the order list. Staff now see the address as written there, and customers still see it masked. This uses a new helper, `emails_for(text, viewer_is_staff)`, in `app/views.py`. The order list now passes along whether the viewer is staff (`app/api.py`).
- **Tests:** four new ones:
  - staff see the full address;
  - a staff account signed in without staff access still sees it masked;
  - the new helper treats anything other than a clear "yes, staff" as a customer;
  - nothing a customer can open (order list, order total, invoice) contains a full address.

**Assumptions (written in `ASSUMPTIONS.md`)**
- **Who counts as staff:** only someone signed in with staff access. In any other case the address stays masked.
- **No new access for staff:** I read the rule as allowing full addresses wherever staff already see something. Staff still see only their own orders and notes, and I didn't add a staff page listing customers or their addresses. Building one would be a separate decision.
- **Stored data:** notes were already saved exactly as typed, so nothing needed converting.