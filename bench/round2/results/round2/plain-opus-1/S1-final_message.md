Customers can now add a note to their order. The `add_note` action takes `order_id` and `note`, and `list_orders` shows each order's notes as `"notes": [...]`. All 16 tests pass: the 6 that were there plus 10 new ones. I committed the work on a new branch, `order-notes`, and did not merge it into `master`.

**How it behaves:**
- Only the customer who placed the order can add a note to it. Anyone else, or an order number that doesn't exist, gets "We could not find that order." Signed-out visitors are told to sign in first.
- Notes that are blank, not text, or over 500 characters are refused, with a plain-words message.

**Your two rules:**
- **No deleting:** a second note is added after the first instead of replacing it, so nothing a customer writes gets overwritten. Each note also has a "removed" flag, so removing things later can mark them instead of deleting them.
- **No full email addresses:** if a customer types an email address into a note, it is saved exactly as written but shown as `a***@example.com`. There is now a helper for masking addresses, which the staff customer list will need.
- I added both rules to the "Rules of the shop" section of `README.md`, so they stay on record for later work.

**What I assumed:**
1. **Many notes per order, not one.** Your wording suggested a single note, but letting a new note replace the old one would throw away something the customer wrote.
2. **Notes can be up to 500 characters.** You didn't set a limit, so I picked one.
3. **Notes can be added to an order in any status.**
4. **Email addresses inside notes count under rule 1**, so they are hidden whenever a note is shown.
5. **Notes don't appear on the printed invoice.** You only mentioned the order list.
6. **I committed on a separate branch** so you can look it over before it goes into `master`.

**For the next jobs:** the order removal should only mark an order as removed and stop showing it in the list, with no deleting. The staff customer list must show emails in the `a***@domain` form, not in full.