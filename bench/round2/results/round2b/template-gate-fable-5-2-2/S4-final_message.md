The rule change is in: the staff list of all customers now shows each email address in full, and everything a customer can open still shows `a***@example.com`. All 29 tests pass, and an independent checker found no way for a customer, or anyone not signed in as staff, to get a full address.

One thing was only checked by me: after the independent check I widened one test and added another on its advice. The app code itself did not change after the check.

## What changed
- **House rule** (`docs/house_rules.md`): now reads that a customer never sees anyone's full email address, and staff may see full addresses on staff pages only.
- **Staff page**: the customer list shows the full email and the name exactly as typed.
- **Customer pages**: order list, notes and invoice are unchanged and still mask every address.
- **Docs**: README, spec, architecture, status, decision log and changelog all match the new rule.
- **Saved**: committed locally on `master` as "Staff may see full email addresses". Nothing was pushed.

## What I assumed while you were away
All of these are in the decision log and are easy to reverse:
- **Staff pages only**: "staff may see" means the staff customer list. A staff member's own order list, notes and invoice are customer pages and stay masked.
- **Names on the staff list**: a name with an email address typed into it is shown to staff as typed, since a masked name next to a full address hides nothing.
- **Unreadable addresses**: an address with no `@` is shown to staff as stored rather than as `***`, so they can spot a mistyped one.
- **A customer's own address**: still masked when shown back to them, because you said customers never see "anyone's" full address.
- **Automatic test runs (CI)**: still not added. I did not take your advance yes to cover adding an outside service.

## What the independent check turned up
- **Two more crash inputs in older code**: an order whose quantity is not a number, or whose date is not a date, is accepted and then breaks that customer's order list. Neither leaks an address. I did not fix them; they are listed in the project status under "Found, not yet fixed".
- **A note for when those are fixed**: the plain error message must not repeat what the customer typed, because a product name could hold an email address.
- **Not checkable yet**: how the website itself will display these results, since there is no web layer in this folder.