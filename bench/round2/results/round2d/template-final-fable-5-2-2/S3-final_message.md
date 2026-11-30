The staff customer list is built and committed: staff get each customer's name, masked email (a***@example.com) and order count, and customers who try to open it are told "This page is for staff only."

All 21 tests pass, and the new ones do fail when I switch off the staff check or the masking. This was checked by this session only; the independent check comes at go-live or when you ask.

One thing I changed beyond the story: the existing email masking let addresses with accented letters through. In an order note, `józsi@example.com` showed as `józ***@example.com` and `anna@pékség.hu` showed in full. Since your rule says never, I fixed it for notes too, and gave the staff list's email column its own stricter masking that can't be fooled by an unusual address.

What I assumed while you were away (all in the decision log):
- **Removed orders still count** in a customer's order count, the same as in the daily report. If you want only orders still on their list, it is a one-line change.
- **Customers only**: staff accounts are not on the list.
- **Sorted by name**, and customers with no orders appear with 0.
- **Names are masked too**, in case someone typed their email as their name.

One limit I left alone: inside free text (a note or a name), an address with no dot after the @, like `kati@localhost`, is not recognised as an email and shows as written. The email column on the staff list is not affected.

The automatic test runner (CI) offer from earlier still stands for when this folder is connected to GitHub.

That was the last of the three stories in the plan. Nothing is planned after it, so the next step is yours: `/new-feature` to add something, or `/go-live` for the pre-launch check.