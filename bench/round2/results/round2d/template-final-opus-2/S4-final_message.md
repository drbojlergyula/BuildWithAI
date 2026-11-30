Staff can now see full email addresses. Customers still can't see anyone's full address. All 37 tests pass, and I saved the work on the `order-notes` branch.

**What changed**
- **The rule itself:** I rewrote it in your house rules as: "Customers never see a full email address — anyone's, their own included … Staff may see full email addresses." Your old rule is kept in the decision log, marked as replaced.
- **Staff customer list:** it now shows each customer's full email.
- **Customer screens stay hidden:** emails in order notes still show as `a***@example.com`. I added a test that tries every page a customer can open and checks that no full address appears on any of them.

**A gap I found and closed:** a customer's printed invoice showed their name exactly as they typed it. If someone typed an email address as their name, the invoice showed it in full. That broke the old rule as well as the new one. The invoice now hides it (`c***@example.com`).

**What I assumed (all recorded in the decision log)**
- **"Anyone's" includes the customer's own address,** so customers see their own email hidden too.
- **The staff list shows names exactly as typed,** even when a name contains an email. It used to hide those, but the old rule was the only reason for that, and staff may now see full emails anyway.
- **Changing your house rules file:** the project's rules say only you edit it, and only while you're present. I took your direct instruction as your own change, edited only that one line, and noted the unclear wording in the template feedback file.

**How it was checked:** I ran the tests myself. To make sure the new tests can actually fail, I briefly put the old invoice behaviour back and removed the note masking: three tests failed, then passed once I restored them. A scan of the changes found no passwords or keys. Nobody else has checked this work yet; the project's independent reviewer runs before launch or whenever you ask for it.