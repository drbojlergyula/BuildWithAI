The rule change is in: the staff customer list (`list_customers`) now shows full email addresses, and nothing a customer sees has changed. Tests pass, and the work is committed on a new branch, `staff-see-full-emails`, not merged.

That list was the only place affected — it is the only staff page that shows an email address. Rule 1 in `NOTES.md` is rewritten to the new wording, with a note of what it used to say.

What I assumed while you were away (all recorded in `NOTES.md`):

- **Names on the staff list:** a customer who typed an email address as their name now appears to staff as typed. It was masked only because of the old rule.
- **Customers' own addresses:** I read "anyone's" as including their own, so an email address a customer types in an order note is still masked when they view their orders.
- **Staff addresses:** staff accounts are still left out of the customer list, so staff addresses appear nowhere.

Two things for you to look at:

- **Staff check:** the customer list decides who is staff from the sign-in session's staff flag alone. That flag is now the only thing between a customer and every customer's full address. I left it alone because it changes how sign-in is trusted; a second check against the account itself would be a small addition if you want it.
- **Invoice:** it still prints the customer's name as stored, so someone who signed up with an email address as their name sees it in full on their own invoice. This was already noted as an open item and the new rule still covers it; I did not change it.