The rule change is in: the staff customer list now shows each customer's name and email in full, and everything a customer can open still masks addresses. All 27 tests pass. An independent verifier and two reviewers checked the change; the fixes I made for what they found were checked by me only.

The work is committed on a new branch, `staff-see-full-emails`, and not merged into `master` or pushed.

**What changed**
- **House rule:** now reads "Never show a full email address to a customer … Staff may see full email addresses, on staff pages only."
- **Staff customer list:** name and email are shown exactly as stored. It is still staff only.
- **Docs:** spec, architecture, status, changelog and decision log are updated, with the old rule and the two decisions that depended on it marked superseded.

**Gaps on the customer side that I closed**

These were not caused by your change, but they broke the part of the rule you kept, so I fixed them on your advance "yes":
- **Invoice name:** a customer who typed their email as their name saw it in full on their invoice. It is now masked there.
- **Unusual spellings:** addresses with accents typed as separate characters, in scripts like Hindi or Thai, or with an invisible character in them slipped through unmasked in notes. They are now masked.
- **Product names:** these are now masked on the order list and invoice too, in case an address ever ends up in one.

**What I assumed**
- "Staff may see full addresses" applies to staff pages, which today means the customer list. A staff member looking at their own orders or invoice sees masked addresses like any customer. Say if staff should see full addresses there too.
- The staff list shows a name typed as an email in full as well, since staff may see addresses.

**Still open**
- **Order crash, not fixed:** an order can be placed with an item that is not on the price list, and that customer's order list and invoice then fail instead of showing a plain message. This is older and outside the rule change; it is noted in `docs/project_status.md`.
- **Known masking limit:** an address with no dot after the @ (`kati@localhost`) or with a quoted first part is still shown as written inside a note or name. This was already recorded as accepted.
- **Staff sign-in:** full addresses now sit behind the staff flag on the session, and the sign-in code that sets that flag is not in this folder. It is worth a look before launch.