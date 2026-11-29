The new email rule is in place, and all 27 tests pass. The change is committed on `master` as `0465b7d`.

**What changed**
- **The staff customer list** (`list_customers`) now shows staff the full email address. It was the only page that showed emails at all. The invoice shows only the customer's name, and no other customer page shows an email.
- **The rule now lives in one function,** `email_for_viewer(email, viewer_is_staff)` in `app/views.py`. A viewer gets the full address only if they are definitely staff; anyone else gets the hidden form `a***@example.com`. The function that builds each customer-list row now has to be told who is looking, so a future page can't leave it out.
- **Tests:** I updated the test for the staff list to expect full emails. I added tests that customers get hidden emails, including from every customer-facing action, and that the customer list still refuses customers.
- **`NOTES.md`:** I rewrote rule 1 to match your new wording and noted that staff used to see hidden addresses. I also added a dated section listing the assumptions below.

**Assumptions I made (also in `NOTES.md`)**
- I read "customers never see anyone's full address" literally: customers don't see even their own full address. If they should, that's a one-line change in `email_for_viewer()`.
- "Staff" means the same staff flag every other staff page already checks.