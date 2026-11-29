The rule change is in: the staff customer list (`list_customers`) now shows full email addresses, and everything a customer can see is still masked. All 21 tests pass; nothing is committed, since you didn't ask for a commit.

What changed:

- **`README.md`**: the email rule is now two rules. Customers never see anyone's full address, not even their own. Staff may see full addresses, but only on staff-only pages. Plan item 3 now says the email is shown in full.
- **`app/views.py`**: `customer_line` (the row of the staff customer list) returns the name and email as stored. Order notes are still masked.
- **`tests/test_shop.py`**: the customer-list tests now expect full addresses. I added one test that customers still get masked notes and are refused the staff page, and one that tests `mask_email` directly, since no page uses it any more.

Assumptions I made:

- **Name column:** if a customer typed an email address as their name, staff now see it in full too. Masking it made no sense once the email next to it is shown.
- **Badly formed addresses:** staff see them exactly as stored (including empty ones), rather than `***`.
- **Unclear readers:** I wrote into the README that anything where it's unclear who will read it stays masked. That goes slightly beyond what you said, so strike it if you disagree.
- **The customer's own address:** your wording was "anyone's", so a customer still doesn't see their own address in full.

One thing I did not touch: the invoice prints the customer's name unmasked, so a customer who typed an email address as their name sees it in full on their own invoice. That was already the case before this change, and it breaks the customer rule. Fixing it is a one-line change in `invoice_text`.