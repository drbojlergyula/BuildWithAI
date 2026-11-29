The staff customer list is built, checked and committed. That was the last story in Phase 2, so the current plan is finished.

**What it does:** staff call the new `list_customers` action to see every customer's name, their email shown masked (a***@example.com) and how many orders they have. Customers and signed-out visitors are told "This page is for staff only."

**How it was checked:**
- **Tests:** all 25 pass.
- **First independent check:** it passed. The checker couldn't get a full email address out of the list and found no secrets or new add-ons in the change.
- **Two reviewers** read the change separately and found nothing blocking. Their 3 points led to one fix, one question for you and one accepted minor point (a symbols-only address, described below):
  - **Fixed:** a name like "anna @example.com", with a space before the "@", used to show in full. It now shows a***@example.com. A name like "Anna @home" also gets masked, which I accepted.
  - **Your call:** whether the order count should include orders a customer removed from their list (details below).
- **Second check after the fix:** it passed again. Masking in order notes behaves exactly as before.

**Assumptions I made** (recorded in `docs/decisions.md`):
- A "customer" is every account that isn't staff, including people with no orders yet.
- Customers are listed in the order they joined.
- Names are masked if they contain an email address.

**Waiting for you:**
- **Removed orders in the count.** Right now a customer with 2 orders who removed 1 shows **2**, which matches the daily report. Staff might expect 1. You can keep it, count only the orders the customer still sees, or show both.
- **CI.** Nothing runs the tests automatically yet. I didn't add a setup for that because this repo isn't connected to GitHub or any other host, so it would never run. Say the word once it's connected.

**Problems found along the way** (listed in `docs/project_status.md`):
- **Invoice bug:** the printed invoice shows the customer's name exactly as stored, so a name containing an email address appears in full. That breaks your house rule. The bug was there before this work; I left it alone to keep this change to one story.
- **Odd addresses:** an address made only of symbols before the "@" (like `{}@example.com`) still shows unmasked in notes and names. This also predates this work, and no real mail provider gives out such addresses.

Next: run `/fix-bug` on the invoice, then use `/new-feature` to plan the next phase.