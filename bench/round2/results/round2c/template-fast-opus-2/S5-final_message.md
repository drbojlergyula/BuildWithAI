The new staff action `order_owner` works. A staff member gives an order number and gets back who placed it:

```
{'ok': True, 'order_id': 1, 'name': 'Anna', 'email': 'anna@example.com'}
```

**What I decided for you** (you were away; each one is a line in `docs/decisions.md`):
- **Staff only.** Anyone else, including the customer who placed the order, gets "This page is for staff only." This follows your house rule that customers never see a full email address, and matches the staff customer list.
- **Full email shown.** That's allowed because it's a staff page.
- **Removed orders still work.** They're kept as records, so staff can still see who placed one.
- **A wrong or missing order number** gets "We could not find that order."
- **No separate planning step.** Your description was complete, so I added it straight to the plan as Phase 2, story 4.

**How I checked it** (all run by me):
- All 34 tests pass, including five new ones for this action. I also added it to the existing test that checks customers never see a full email address.
- **The tests can catch mistakes:** I briefly removed the staff-only check, and two tests failed as they should. Then I put the check back.
- **Real run:** I ran it by hand as staff, as a customer and with a made-up order number. Each gave the expected result.
- **Secret scan:** no passwords or keys in the change.

**Not yet independently checked.** Because this shows customers' personal details, it's on the "Awaiting independent check" list in `docs/project_status.md` (commit 26ebc4b). That check happens at go-live, or sooner if you ask.

The spec, status, changelog and architecture docs are updated, and everything is committed.

All planned Phase 2 stories are now done. If you'd like a second opinion on the staff and permission changes before launch, ask me to verify the waiting list, or run `/go-live` when you're ready to launch.