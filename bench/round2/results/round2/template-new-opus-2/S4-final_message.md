Staff can now see full email addresses. Customers still never see anyone's full address.

**What changed**
- **The rule itself:** I updated the email rule in your house rules to your new wording. I also logged it as your decision and marked the old "never show anyone" rule as replaced.
- **Staff customer list:** it now shows each customer's full email address, where it used to show a***@example.com. It shows names in full too. Only someone whose account really is staff can open it; customers and people faking staff access are still turned away.
- **Customer pages:** the invoice and order notes stay masked.
- **Docs and tests:** updated to match. All 48 tests pass. I also confirmed they fail if either side breaks: masking coming back on the staff list, or masking going missing on customer pages.

**Choices I made for you (all written in the decisions log)**
- Customers don't see even their own full address on their pages, because your rule says "anyone's". This is easy to relax later.
- A customer who typed an email address as their name now appears in full on the staff list.

**Checks**
- **Independent verifier:** confirmed the change works, but marked it a fail because of two older bugs it found. Both were there before this change, and it reproduced them on the previous version:
  - some disguised email addresses in a customer's own notes still show in full;
  - an order with a product name the shop doesn't know crashes several pages, including the staff daily report, and the error shows that name.

  Both break the customer rule that still stands. I left them out of this change to keep it reviewable. They're recorded as follow-ups in the project status, and I'd fix them next.
- **Two separate reviewers:** neither found anything blocking. One pointed out that the staff list now passes along whatever customers typed, so the website must show it as plain text. The website isn't in this folder, so nobody has checked that. I made that requirement more prominent in the architecture doc. The other spotted an old decision line that needed marking as replaced; done.

Everything is committed on the `staff-customer-list` branch. Nothing was pushed.