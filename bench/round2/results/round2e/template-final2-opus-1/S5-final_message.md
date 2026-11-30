I added the staff action and committed it as `a6d3408`.

**What it does:** a staff member calls `order_owner` with an `order_id` and gets back the customer's name and full email address, e.g. `{"name": "Anna", "email": "anna@example.com"}`. It's in `app/api.py`, with the display part in `app/views.py`.

**Decisions I made while you were away** (also written in `docs/decisions.md`):
- **Staff only.** A customer who tries it gets "This page is for staff only." and never sees an email address. Signed-out visitors are refused.
- **Full email is shown,** because your house rule allows full email addresses on staff-only pages. The name appears exactly as the customer typed it, the same as on the staff customer list.
- **Removed orders still work.** Removed orders are kept, so staff can still look up who placed one.
- **Unknown or missing order number:** staff see "We could not find that order."

**How I checked it:** I classed this as a load-bearing change because it controls who can see customers' personal details, so I ran the extra checks myself:
- The project's tests pass: 33 in total, 5 of them new.
- I removed the staff-only guard on purpose, and the new test failed as it should. Then I put the guard back.
- I scanned the change for secrets and found none.

No one else has independently checked this yet. That second check is due at `/go-live`, or sooner if you ask for one.

**Docs updated:** the spec, architecture, status (listed as an extra item you asked for directly), decisions and changelog.

Nothing else is in the plan yet. When you're back, you could run `/go-live` (which brings the independent check) or plan the next phase.