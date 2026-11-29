The rule change turned out to affect only wording: no staff page shows an email address today, so nothing staff see has changed. The 15 tests pass, and nothing is committed.

What I changed:
- **`README.md`**: the rule now says customers never see a full address (their own or anyone else's), and staff may see full addresses on staff-only pages.
- **`app/views.py`**: the notes on `mask_email` and `mask_emails_in` now say the masking is for customers, not for everyone.

What I assumed:
- **Staff on customer pages stay masked.** The only place an email can appear is a note in the customer order list, and it is still masked for everyone, including a staff member looking at their own orders there. The new rule allows staff to see full addresses but does not require it, so I left that page alone.
- **"Staff-only pages" is my wording.** I added "only on staff-only pages (ones that check `session.is_staff`)" to the rule so that a full address never ends up on a page a customer can open. Drop that clause if you meant something broader.
- **No new staff feature.** The daily report shows only counts and takings, and I did not add emails to it or build a new staff page.

The folder already had uncommitted work in it (order notes, removing orders, the masking itself). I left that as it was and my edits sit on top of it.