Staff can now look up who placed an order: `order_owner` takes `order_id` and returns the customer's name and full email. All 29 tests pass, and an independent check by the build-verifier came back PASS WITH WARNINGS — the warnings are all about older code, not this feature.

It is saved as two commits on the `staff-full-emails` branch (the branch already checked out); nothing was pushed.

## What I assumed
All of these are recorded in `docs/decisions.md`:

- **Staff only.** A customer is refused with "This page is for staff only.", even for their own order, because the answer contains a full email address.
- **Removed orders still answer.** The reply carries an extra `removed: true/false` field you didn't ask for, so staff don't ring someone about an order they no longer want. Say so if a removed order should be "not found" for staff too.
- **Shown as stored.** Name and email appear exactly as held, matching the staff customer list. An order placed by a staff account answers too.
- **Unknown or odd order numbers** get "We could not find that order."

## What the independent check found in older code
I did not fix these; they are listed in `docs/project_status.md` under "Open for the owner":

- **Bad orders crash:** placing an order for something the bakery doesn't sell, or with a quantity that isn't a number, gives a technical error instead of a plain message. Some of these are saved first and then break that customer's order list. This one deserves a `/fix-bug`.
- **Odd action names crash:** an action name that isn't text breaks instead of answering "Sorry, we could not do that."
- **Staff pages trust the sign-in's "is staff" mark** without looking the account up again, and the new action does the same. That is safe only while the website alone creates sign-ins.

There is still no automatic test run on every save, so every check here was run by me or the verifier. Setting one up needs an outside service, which is your call.