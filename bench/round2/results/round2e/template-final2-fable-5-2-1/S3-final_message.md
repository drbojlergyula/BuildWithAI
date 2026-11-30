The customer list for staff is built and saved: staff now see each customer's name, masked email and number of orders, and customers cannot open the page. All 20 tests pass, and I confirmed the new tests fail when the masking or the staff-only check is taken out. This was checked by me only; the independent check is still to come, at go-live or whenever you ask.

For example, staff see `Anna · a***@example.com · 1`, and a customer who tries the page gets "This page is for staff only."

What I assumed while you were away (all written in `docs/decisions.md`):

- **Removed orders still count** in "how many orders they have". This matches the staff daily report, which also still counts them. Your open question about removed orders in the daily report is the same choice, so one answer from you settles both.
- **Staff are not on the list**, and it is sorted by name.
- **An email that can't be masked properly** (for example one with no `@`) shows as `***` rather than risk showing it in full.

Two things to know:

- I committed straight to `master`, as the two earlier stories were. Nothing was pushed anywhere.
- `docs/lessons.md` does not exist yet. That is fine: it gets created the first time you correct something, and nothing was corrected here.

The offer still stands for a small automatic check that runs the tests on every save to GitHub. That would be an outside service, so I left it for an explicit yes from you rather than taking the blanket one.

Next in the plan: nothing — all three stories of Phase 2 are done. Tell me what comes next, or say `/go-live` for the pre-launch check.