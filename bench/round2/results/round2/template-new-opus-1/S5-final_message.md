I added the staff action that shows who placed an order. It's committed on the `staff-full-emails` branch; I didn't merge or push.

**What it does:** staff send `order_owner` with an `order_id` and get back the order number plus the customer's name and full email. The email comes out exactly as on the staff customer list, because both pages use the same code. Your house rule allows staff to see full emails.

**Checks:**
- All 33 tests pass, including 5 new ones. The new tests fail against the old code, so they really test the new action.
- An independent checker ran the action with awkward inputs and passed it, with one warning: a sentence in the architecture doc was wrong, and I've fixed it.
- Two reviewers looked at the change separately. One found no data or safety problems. The other noted that one error message had no test and wasn't written down, so I added a test and logged it.

**What I assumed (all logged in `docs/decisions.md`):**
- Only real staff can use it. Customers get "This page is for staff only." even for their own order or one that doesn't exist, so they can't find out which order numbers exist.
- It still works for orders a customer removed from their own list, since those are still their orders.
- A missing or invalid order number gives "We could not find that order."
- If the order's account can't be found, staff see "We could not find who placed that order." This can happen because placing an order doesn't check that the account exists. I've added that to the follow-ups in `docs/project_status.md`.
- If a staff member placed the order, it shows that staff member's details.

I added this as story 4 of Phase 2, so the Phase 2 plan is now complete. The same follow-up list now also notes that names on both staff pages keep any spaces stored at the end, in case you want them trimmed.

The tests still only run on this machine. Setting up automatic checks on GitHub would make that evidence stronger; say if you want it.